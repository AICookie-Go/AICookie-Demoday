#include <stdlib.h>
#include "level.h"
#include <stdio.h>

#include "board_pins.h"
#include "driver/i2c_master.h"
#include "driver/gpio.h"
#include "driver/usb_serial_jtag.h"
#include "driver/usb_serial_jtag_vfs.h"
#include "esp_log.h"
#include "esp_timer.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "game_display.h"
#include "game_keys.h"
#include "game_profile.h"
#include "launcher_battery.h"
#include "launcher_boot.h"
#include "launcher_config.h"
#include "launcher_eeprom.h"  // 仅允许用 boot 标记 API（§5.4）；数据存储走 game_profile
#include "launcher_imu.h"
#include "launcher_lcd.h"
#include "launcher_log.h"

#include <stdint.h>
#include <string.h>
bool __wrap_game_profile_commit(void) { return true; }
// USB diagnostic deliberately skips EEPROM initialization and its write probe.
// The game loop does not load or save shared profiles.
void __wrap_launcher_eeprom_init(i2c_master_bus_handle_t bus) { (void)bus; }

static const gpio_num_t test_pins[2] = {BOARD_KEY_F4, BOARD_KEY_F3};
static portMUX_TYPE edge_mux = portMUX_INITIALIZER_UNLOCKED;
static volatile int64_t edge_time[3];
static volatile bool edge_armed[3] = {true, true, true};
static int64_t released_since[3];

static void IRAM_ATTR capture_edge(void *arg)
{
    const int key = (int)(uintptr_t)arg;
    const int64_t timestamp = esp_timer_get_time();
    portENTER_CRITICAL_ISR(&edge_mux);
    if (edge_armed[key] && edge_time[key] == 0) edge_time[key] = timestamp;
    portEXIT_CRITICAL_ISR(&edge_mux);
}

static void capture_edge_init(void)
{
    ESP_ERROR_CHECK(gpio_install_isr_service(0));
    for (int key = 0; key < 2; ++key) {
        ESP_ERROR_CHECK(gpio_set_intr_type(test_pins[key], GPIO_INTR_NEGEDGE));
        ESP_ERROR_CHECK(gpio_isr_handler_add(test_pins[key], capture_edge, (void *)(uintptr_t)key));
    }
}

static void capture_release(int key, bool down, int64_t now)
{
    if (down || gpio_get_level(test_pins[key]) == 0) {
        released_since[key] = 0;
        return;
    }
    if (!released_since[key]) released_since[key] = now;
    if (now - released_since[key] >= 12000) {
        portENTER_CRITICAL(&edge_mux);
        edge_armed[key] = true;
        edge_time[key] = 0;
        portEXIT_CRITICAL(&edge_mux);
    }
}

static int64_t take_edge(int key, int64_t raw)
{
    portENTER_CRITICAL(&edge_mux);
    int64_t timestamp = edge_time[key];
    edge_armed[key] = false;
    edge_time[key] = 0;
    portEXIT_CRITICAL(&edge_mux);
    return timestamp > 0 && timestamp <= raw && raw - timestamp < 100000 ? timestamp : -1;
}

#include "play_runtime/key_policy.h"
#include "play_runtime/media_read.h"
#include "freertos/queue.h"
bool sound_start(i2c_master_bus_handle_t bus);
void sound_report(void);
void note(unsigned hz);
#define BG game_color565(12,19,39)
#define TRACK game_color565(26,40,67)
#define MINT game_color565(69,234,192)
#define GOLD game_color565(255,186,73)
static char chart[17]=PLAY_CHART;
static size_t fetch(void *ctx,uint32_t offset,uint8_t *dst,size_t n) {
    printf("LEVEL?\n"); fflush(stdout);
    int count=usb_serial_jtag_read_bytes(dst,n,pdMS_TO_TICKS(900));
    return count==(int)n && !memcmp(dst,chart,n) ? n : 0;
}
static bool retry(void *ctx) {
    uint8_t tmp[32];
    for(int i=0;i<8;i++) if(usb_serial_jtag_read_bytes(tmp,32,0)<=0) return true;
    return false;
}
typedef struct {int key; int64_t start;} hit;
static QueueHandle_t events;
static void keys(void *ctx) {
    int stable[2]={0};
    for(;;) {
        for(int i=0;i<2;i++){
            int64_t now=esp_timer_get_time();
            bool down=!gpio_get_level(test_pins[i]);
            capture_release(i,down,now);
            if(!down) stable[i]=0;
            else if(stable[i]<3 && ++stable[i]==3){
                hit h={i,take_edge(i,now)};
                if(play_key_admit(false,uxQueueSpacesAvailable(events))) xQueueSend(events,&h,0);
            }
        }
        vTaskDelay(1);
    }
}
static void ship(int lane, int flash) {
    for(int i=0;i<2;i++){
        int y=70+80*i;
        game_display_fill_rect(14,y-14,44,29,BG);
        if(i!=lane) continue;
        for(int j=-10;j<=10;j++){
            int inset=abs(j);
            game_display_hline(24,y+j,29-2*inset,flash?0xffff:MINT);
        }
        game_display_fill_rect(32,y-3,9,7,TRACK);
        game_display_fill_rect(16,y-2,8,5,GOLD);
    }
    game_display_flush_rect(14,56,44,109);
}
static void meteor(int x, int y, int clear) {
    game_display_fill_rect(x,y-11,26,23,BG);
    if (!clear) {
        for (int j=-9;j<=9;j++) {
            int r=10-(j*j)/13;
            game_display_hline(x+10-r,y+j,2*r+1,GOLD);
        }
        game_display_fill_rect(x+5,y-5,5,5,TRACK);
        game_display_fill_rect(x+13,y+2,3,4,TRACK);
    }
    game_display_flush_rect(x,y-11,26,23);
}
static void score(int hits,int turn){
    char label[24];
    snprintf(label,sizeof label,"%02d / %02d",hits,turn);
    game_display_fill_rect(184,10,128,22,BG);
    game_display_text(184,10,label,GOLD,BG);
    game_display_flush_rect(184,10,128,22);
}
void app_main(void) {
    usb_serial_jtag_driver_config_t io={.tx_buffer_size=4096,.rx_buffer_size=256};
    ESP_ERROR_CHECK(usb_serial_jtag_driver_install(&io));
    usb_serial_jtag_vfs_use_driver();
    launcher_lcd_init();
    ESP_ERROR_CHECK(game_display_init());
    game_keys_init();
    capture_edge_init();
    game_display_clear(BG);
    game_display_text(18,10,PLAY_TITLE,MINT,BG);
    game_display_text(32,211,"A UP   B DOWN   DODGE",0xffff,BG);
    for(int i=0;i<36;i++) {
        int x=12+(i*83)%294;
        game_display_fill_rect(x,96+(i*37)%28,2,2,i%5?TRACK:MINT);
    }
    for(int i=0;i<2;i++){
        game_display_hline(12,48+80*i,296,TRACK);
        game_display_hline(12,92+80*i,296,TRACK);
    }
    game_display_fill_rect(68,34,56,5,0xf800);
    game_display_fill_rect(132,34,56,5,0x07e0);
    game_display_fill_rect(196,34,56,5,0x001f);
    game_display_flush();
    launcher_lcd_display_on();
    uint8_t buf[16];
    bool online=play_read_block(NULL,fetch,retry,0,buf,16);
    if(online) memcpy(chart,buf,16);
    bool audio=false;
    if(online){
        i2c_master_bus_handle_t bus;
        i2c_master_bus_config_t cfg={.i2c_port=0,.sda_io_num=BOARD_I2C_SDA,.scl_io_num=BOARD_I2C_SCL,
            .clk_source=I2C_CLK_SRC_DEFAULT,.glitch_ignore_cnt=7,.flags.enable_internal_pullup=true};
        if(i2c_new_master_bus(&cfg,&bus)==ESP_OK) audio=sound_start(bus);
    }
    printf("READY usb=%d audio=%d\n",online,audio);
    events=xQueueCreate(PLAY_KEY_CAPACITY,sizeof(hit));
    configASSERT(events);
    xTaskCreate(keys,"keys",3072,NULL,5,NULL);
    int lane=0,turn=0,hits=0,step=0,frames=0,flash=0;
    int64_t last=esp_timer_get_time(),next=last,previous=last,maxgap=0;
    ship(lane,0);score(0,0);
    for(;;){
        hit h;
        if(xQueueReceive(events,&h,1)){
            lane=h.key;
            flash=5;
            note(lane?880:660);
            ship(lane,1);
            int64_t done=esp_timer_get_time();
            printf("HIT %d %lld\n",h.key,h.start<0?-1LL:(long long)(done-h.start));
        }
        int64_t now=esp_timer_get_time();
        if(now<next) continue;
        next+=16667;
        if(next<now) next=now+16667;
        if(flash && --flash==0) ship(lane,0);
        int hazard=chart[turn]-'0';
        meteor(290-3*step,70+80*hazard,step==78);
        if(++step==79){
            step=0;
            bool safe=lane!=hazard;
            if(safe) hits++;
            note(safe?1047:220);
            score(hits,++turn);
            if(turn==16){turn=0;hits=0;}
        }
        int64_t end=esp_timer_get_time();
        if(end-previous>maxgap)maxgap=end-previous;
        previous=end;
        frames++;
        if(end-last>=1000000){
            printf("FPS %d %lld %lld\n",frames,(long long)(end-last),(long long)maxgap);
            sound_report();fflush(stdout);
            last=end;frames=0;maxgap=0;
        }
    }
}
