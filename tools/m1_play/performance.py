"""Check complete M1 serial windows. No microphone or optical measurements."""
import json
import math
import re
import statistics
import sys
from pathlib import Path


def analyze(log):
    if log.count("READY ") != 1 or "READY usb=1 audio=1" not in log:
        raise ValueError("Expected one online boot")
    if re.search(r"panic|abort\(|Guru Meditation|Stack overflow", log, re.I):
        raise ValueError("Unstable firmware")
    events = []
    windows = []
    samples = []
    pending = False
    for line in log.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "HIT":
            _, key, delay = parts
            if key not in ("0", "1") or int(delay) <= 0:
                raise ValueError("Invalid GPIO sample")
            events.append((key, int(delay)))
        elif parts[0] == "FPS":
            _, count, duration, gap = parts
            if pending or min(int(count), int(duration), int(gap)) <= 0:
                raise ValueError("Invalid frame window")
            windows.append((int(count), int(duration), int(gap)))
            pending = True
        elif parts[0] == "PCM":
            match = re.fullmatch(r"PCM blocks=(\d+) err=(\d+) gaps8=(\d+)", line)
            if not pending or not match:
                raise ValueError("Invalid audio window")
            blocks, errors, gaps = map(int, match.groups())
            if blocks <= (samples[-1] if samples else 0) or errors or gaps:
                raise ValueError("PCM stalled, late or failed")
            samples.append(blocks)
            pending = False
    if pending or len(windows) < 30 or min(sum(k == key for k, _ in events) for key in "01") < 5:
        raise ValueError("Need 30 paired windows and five real presses per key")
    delays = sorted(d for _, d in events)
    seconds = sum(w[1] for w in windows) / 1e6
    fps = sum(w[0] for w in windows) / seconds
    gap = max(w[2] for w in windows)
    passed = (58 <= fps <= 62 and gap <= 20000 and max(delays) <= 20000
              and 490 <= samples[-1] / seconds <= 510)
    return dict(passed=passed, seconds=seconds, fps=round(fps, 3), max_gap_us=gap,
                presses=len(events), median_us=statistics.median(delays),
                p95_us=delays[math.ceil(.95*len(delays))-1], max_us=max(delays),
                pcm_blocks=samples[-1])


if __name__ == "__main__":
    result = analyze(Path(sys.argv[1]).read_text())
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["passed"] else 1)
