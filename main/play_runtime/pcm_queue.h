#pragma once
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <string.h>

/* Single owner. Capacity and transfers count mono S16 samples. */
typedef struct {
    int16_t *samples;
    size_t capacity, head, used;
    uint32_t underruns, rejected;
} play_pcm_queue;

static inline bool play_pcm_init(play_pcm_queue *q, int16_t *storage, size_t capacity)
{
    if (!q || !storage || !capacity || capacity > SIZE_MAX / sizeof(int16_t)) {
        return false;
    }
    *q = (play_pcm_queue){ .samples = storage, .capacity = capacity };
    return true;
}

/* Reject a whole block on overflow so the producer can retry it later. */
static inline bool play_pcm_push(play_pcm_queue *q, const int16_t *src, size_t n)
{
    if (n > q->capacity - q->used) {
        ++q->rejected;
        return false;
    }
    size_t tail = (q->head + q->used) % q->capacity;
    size_t first = q->capacity - tail;
    if (first > n) first = n;
    memcpy(q->samples + tail, src, first * sizeof(*src));
    memcpy(q->samples, src + first, (n - first) * sizeof(*src));
    q->used += n;
    return true;
}

/* Return actual samples and silence any remainder instead of replaying stale data. */
static inline size_t play_pcm_pop(play_pcm_queue *q, int16_t *dst, size_t n)
{
    size_t count = n < q->used ? n : q->used;
    size_t first = q->capacity - q->head;
    if (first > count) first = count;
    memcpy(dst, q->samples + q->head, first * sizeof(*dst));
    memcpy(dst + first, q->samples, (count - first) * sizeof(*dst));
    if (count < n) {
        ++q->underruns;
        memset(dst + count, 0, (n - count) * sizeof(*dst));
    }
    q->head = (q->head + count) % q->capacity;
    q->used -= count;
    return count;
}
