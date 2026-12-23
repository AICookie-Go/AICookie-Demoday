"""Serve only the generated 16-byte chart and capture a bounded serial run."""
import json
from pathlib import Path
import re
import sys
import time
import serial

meta = json.loads(Path("level.json").read_text())
chart = None if meta.get("kind") == "source" else meta["chart"]
if chart is not None and not re.fullmatch("[01]{16}", chart):
    raise ValueError("Invalid chart")
port = serial.Serial(port=None, baudrate=115200, timeout=.2)
port.dtr = False
port.rts = False
port.port = sys.argv[1]
port.open()
deadline = time.monotonic() + 160
with port:
    while time.monotonic() < deadline and not Path("private/stop").exists():
        line = port.read_until(size=512)
        if chart and b"LEVEL?" in line:
            port.write(chart.encode("ascii"))
        if line:
            print(line.decode(errors="replace").strip(), flush=True)
