"""Exercise the shell fixture in a temporary directory, with no real USB access."""
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ADAPTER = Path(__file__).resolve().with_name("temporary-m1.sh")


class Recovery(unittest.TestCase):
    def test_failed_serial_capture_triggers_restore(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            image = root / "game0/build/flight.bin"
            image.parent.mkdir(parents=True)
            image.write_bytes(b"test image")
            table = bytearray(4096)
            for i, kind, sub, addr, size in [(0, 1, 0, 0xf000, 8192),
                                             (32, 0, 19, 0xcf0000, 0x2f0000)]:
                table[i:i+12] = (bytes([170, 80, kind, sub]) +
                                 addr.to_bytes(4, "little") + size.to_bytes(4, "little"))
            (root / "partition-table.bin").write_bytes(table)
            (root / "temporary-otadata.bin").write_bytes(b"\4\0\0\0"+b"\xff"*8188)
            (root / "otadata.bin").write_bytes(b"boot")
            (root / "game_3-backup.bin").write_bytes(b"original")
            mock = root / "esptool"
            mock.write_text("""#!/bin/bash
set -eu
echo "$*" >>events
if [[ "$9" = read-flash ]]; then
  case "${10}" in
    0x8000) cp partition-table.bin "${12}";;
    0xf000) cp otadata.bin "${12}";;
    0xcf0000) cp game_3-backup.bin "${12}";;
  esac
fi
""")
            mock.chmod(0o700)
            env = dict(os.environ, PATH=str(root)+":"+os.environ["PATH"],
                       M1_PORT="/dev/null", M1_FIXTURE=str(root))
            args = ["bash", str(ADAPTER), str(image), hashlib.sha256(image.read_bytes()).hexdigest()]
            run = subprocess.run(args, env=env, cwd=root, capture_output=True, text=True)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn("RESTORED_VERIFIED", run.stdout, run.stderr)
            self.assertIn("write-flash 0xf000 private/ota.orig 0xcf0000 private/slot.orig",
                          (root / "events").read_text())
