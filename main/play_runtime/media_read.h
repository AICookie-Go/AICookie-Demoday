#pragma once
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

/* One bounded, idempotent transaction. Adapter checks framing and offset. */
typedef size_t (*play_read_at_fn)(void *, uint32_t, uint8_t *, size_t);
typedef bool (*play_resync_fn)(void *);

/* Destination is scratch space until true. Never retry a write. */
static inline bool play_read_block(void *ctx, play_read_at_fn read_at,
                                   play_resync_fn resync, uint32_t offset,
                                   uint8_t *dst, size_t length)
{
    if (!read_at || !dst || !length || length - 1 > UINT32_MAX - offset) {
        return false;
    }
    for (unsigned attempt = 0; attempt < 3; ++attempt) {
        if (attempt && (!resync || !resync(ctx))) {
            break;
        }
        if (read_at(ctx, offset, dst, length) == length) {
            return true;
        }
    }
    return false;
}
