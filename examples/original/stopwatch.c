#include "play.h"

/* A toggles the clock. B resets a paused clock. The dial repeats at 100 min. */
typedef enum { READY, RUNNING, PAUSED } Mode;
typedef struct {
    Mode mode;
    uint32_t elapsed_ms, previous_ms;
} Stopwatch;

static Stopwatch watch;

static void advance(Stopwatch *s, uint32_t now, unsigned pressed) {
    const uint32_t cycle = 100u * 60u * 1000u;
    /* Unsigned subtraction also works across a uint32_t clock wrap.
       Count the time leading up to a pause, never the gap before a resume. */
    uint32_t delta = now - s->previous_ms;
    s->previous_ms = now;
    if (s->mode == RUNNING)
        s->elapsed_ms = (s->elapsed_ms + delta % cycle) % cycle;

    if (pressed & KEY_A) {
        s->mode = s->mode == RUNNING ? PAUSED : RUNNING;
    } else if ((pressed & KEY_B) && s->mode == PAUSED) {
        s->elapsed_ms = 0;
        s->mode = READY;
    }
}

static void two_digits(char *out, unsigned n) {
    out[0] = '0' + n / 10;
    out[1] = '0' + n % 10;
}

#define BG    RGB(12, 21, 35)
#define INK   RGB(241, 246, 249)
#define DIM   RGB(80, 104, 128)
#define MINT  RGB(80, 239, 193)
#define GOLD  RGB(255, 194, 86)

static void draw_time(uint32_t ms) {
    char value[] = "00:00.00";
    two_digits(value, ms / 60000);
    two_digits(value + 3, ms / 1000 % 60);
    two_digits(value + 6, ms / 10 % 100);
    text(112, 105, value, INK, BG);
}

/* Coordinates for one quarter of the 60-tick ring, radius 72 pixels. */
static void draw_dial(unsigned second) {
    static const int arc[] = {0,8,15,22,29,36,42,48,54,58,62,66,68,70,72,72};
    for (unsigned i = 0; i < 60; i++) {
        int x = arc[i % 15], y = -arc[15 - i % 15];
        for (unsigned q = 0; q < i / 15; q++) {
            int old_x = x;
            x = -y;
            y = old_x;
        }
        int r = i == second ? 3 : (i % 5 == 0 ? 2 : 1);
        rect(160 + x - r, 113 + y - r, 2*r + 1, 2*r + 1,
             i == second ? GOLD : (i < second ? MINT : DIM));
    }
}

static void draw_controls(Mode mode) {
    const char *state[] = {"READY", "RUNNING", "PAUSED"};
    const char *action[] = {"START", "PAUSE", "RESUME"};
    uint16_t accent = mode == PAUSED ? GOLD : MINT;
    rect(208, 10, 96, 16, BG);
    rect(208, 15, 6, 6, accent);
    text(220, 10, state[mode], accent, BG);
    rect(16, 199, 136, 32, accent);
    text(26, 207, "A", BG, accent);
    text(54, 207, action[mode], BG, accent);
    uint16_t reset = mode == PAUSED ? INK : DIM;
    rect(168, 199, 136, 32, reset);
    rect(170, 201, 132, 28, BG);
    text(182, 207, "B RESET", reset, BG);
}

void play_init(void) {
    watch = (Stopwatch){0};
    rect(0, 0, WIDTH, HEIGHT, BG);
    text(16, 10, "STOPWATCH", INK, BG);
    draw_controls(READY);
    draw_dial(0);
    draw_time(0);  /* The host presents the complete initial frame. */
}

void play_tick(uint32_t ms, unsigned held, unsigned pressed) {
    (void)held;
    Stopwatch before = watch;
    advance(&watch, ms, pressed);
    if (before.mode != watch.mode) {
        draw_controls(watch.mode);
        present(208, 10, 96, 16);
        present(16, 199, 288, 32);
    }
    if (before.elapsed_ms / 10 == watch.elapsed_ms / 10) return;
    if (before.elapsed_ms / 1000 != watch.elapsed_ms / 1000) {
        rect(84, 37, 152, 152, BG);
        draw_dial(watch.elapsed_ms / 1000 % 60);
        draw_time(watch.elapsed_ms);
        present(84, 37, 152, 152);
    } else {
        draw_time(watch.elapsed_ms);
        present(112, 105, 96, 16);
    }
}
