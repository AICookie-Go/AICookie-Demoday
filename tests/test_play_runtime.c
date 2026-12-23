#include <assert.h>
#include "play_runtime/rgb565.h"
#include "play_runtime/key_policy.h"
#include "play_runtime/media_read.h"
#include "play_runtime/pcm_queue.h"

typedef struct {
    unsigned calls, resets, failures;
    bool disconnected;
} link_state;

static size_t read_block(void *ctx, uint32_t offset, uint8_t *out, size_t n)
{
    link_state *link = ctx;
    assert(offset == 7 && n == 4);
    if (link->calls++ < link->failures) {
        out[0] = 99;
        return 1;
    }
    memset(out, 42, n);
    return n;
}

static bool reset_link(void *ctx)
{
    link_state *link = ctx;
    ++link->resets;
    return !link->disconnected;
}

static void test_read(void)
{
    uint8_t data[4];
    link_state link = { .failures = 2 };
    assert(play_read_block(&link, read_block, reset_link, 7, data, 4));
    assert(link.calls == 3 && link.resets == 2 && data[0] == 42 && data[3] == 42);
    link = (link_state){ .failures = 5 };
    assert(!play_read_block(&link, read_block, reset_link, 7, data, 4));
    assert(link.calls == 3 && link.resets == 2);
    link.disconnected = true;
    assert(!play_read_block(&link, read_block, reset_link, 7, data, 4));
    assert(link.calls == 4 && link.resets == 3);
    assert(!play_read_block(&link, read_block, reset_link, UINT32_MAX, data, 4));
    assert(link.calls == 4);
}

static void test_audio(void)
{
    int16_t storage[5], out[6], block[] = {1, -2, 3, -4};
    play_pcm_queue q;
    assert(!play_pcm_init(&q, storage, 0));
    assert(play_pcm_init(&q, storage, 5));
    assert(play_pcm_push(&q, block, 4));
    assert(!play_pcm_push(&q, block, 2));
    assert(q.rejected == 1 && q.used == 4);
    assert(play_pcm_pop(&q, out, 3) == 3);
    assert(!memcmp(out, block, 3 * sizeof(*out)));
    assert(play_pcm_push(&q, block, 4));
    out[5] = 88;
    assert(play_pcm_pop(&q, out, 6) == 5);
    assert(out[0] == -4 && !memcmp(out + 1, block, sizeof(block)) && !out[5]);
    assert(q.underruns == 1 && !q.used);
}

int main(void)
{
    for (unsigned i = 0; i <= PLAY_KEY_CAPACITY; ++i) {
        assert(play_key_admit(true, i) == (i > 8));
        assert(play_key_admit(false, i) == (i != 0));
    }
    const uint16_t rgb[] = {0xf800, 0x07e0, 0x001f};
    const uint8_t wire[] = {0xf8, 0, 7, 0xe0, 0, 0x1f};
    uint8_t packed[6];
    play_pack_rgb565_be(packed, rgb, 3);
    assert(!memcmp(wire, packed, 6));
    play_pack_rgb565_be(packed, rgb + 1, 1);
    assert(!memcmp(wire + 2, packed, 2));
    test_read();
    test_audio();
    return 0;
}
