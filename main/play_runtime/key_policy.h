#pragma once
#include <stdbool.h>

enum { PLAY_KEY_CAPACITY = 32, PLAY_EDGE_RESERVE = 8 };

/* Leave room for new presses and releases during a repeat burst. */
static inline bool play_key_admit(bool repeat, unsigned free_slots)
{
    return free_slots > (repeat ? PLAY_EDGE_RESERVE : 0);
}
