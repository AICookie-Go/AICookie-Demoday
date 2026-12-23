#pragma once
#include <stdint.h>
#include <stddef.h>

/* Native RGB565 in memory. Convert exactly once at the JD9853 SPI boundary.
 * LVGL with LV_COLOR_16_SWAP already set must not call this function. */
static inline void play_pack_rgb565_be(uint8_t *out, const uint16_t *pixels, size_t n)
{
    for (size_t i = 0; i < n; ++i) {
        out[2*i] = (uint8_t)(pixels[i] >> 8);
        out[2*i+1] = (uint8_t)pixels[i];
    }
}
