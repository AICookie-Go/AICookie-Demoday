/* Start with one visible response. Replace the rules and layout with your own. */
#include "play.h"

static unsigned step;

static void draw(void) {
    const uint16_t paper = RGB(249, 244, 224);
    rect(0, 0, WIDTH, HEIGHT, paper);
    text(22, 20, "MY FIRST PLAY", RGB(32, 46, 58), paper);
    rect(22 + 36 * step, 96, 24, 24, RGB(245, 95, 44));
    text(22, 198, "A MOVE   B RESET", RGB(32, 46, 58), paper);
}

void play_init(void) {
    step = 0;
    draw();
}

void play_tick(uint32_t ms, unsigned held, unsigned pressed) {
    (void)ms;
    (void)held;
    if (pressed & KEY_B) step = 0;
    else if (pressed & KEY_A) step = (step + 1) % 8;
    else return;
    draw();
    present(0, 0, WIDTH, HEIGHT);
}
