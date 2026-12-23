idf_component_register(
    SRCS "game0_main.c" "sound.c"
    INCLUDE_DIRS "."
    PRIV_REQUIRES game_sdk esp_timer esp_psram esp_driver_usb_serial_jtag esp_driver_i2s vfs
)
