import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from verify_firmware import verify, verify_app


def image(project=b"aicookie_starter"):
    header = bytearray(24)
    header[0], header[1], header[23] = 0xE9, 1, 1
    struct.pack_into("<H", header, 12, 9)
    payload = bytearray(200)
    struct.pack_into("<I", payload, 0, 0xABCD5432)
    payload[48:48 + len(project)] = project
    data = header + struct.pack("<II", 0x3C000020, len(payload)) + payload
    checksum = 0xEF
    for byte in payload:
        checksum ^= byte
    data += bytes(15 - len(data) % 16) + bytes([checksum])
    return bytes(data) + hashlib.sha256(data).digest()


class FirmwareTests(unittest.TestCase):
    def test_valid_and_invalid(self):
        valid = image()
        self.assertEqual(verify_app(valid), hashlib.sha256(valid).hexdigest())
        wrong_chip = bytearray(valid)
        wrong_chip[12] = 0
        self.assertEqual(verify_app(valid, len(valid)), hashlib.sha256(valid).hexdigest())
        with self.assertRaises(ValueError):
            verify_app(valid, len(valid) - 1)
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            app = target / "aicookie_starter.bin"
            app.write_bytes(image(b"other_project"))
            with self.assertRaises(ValueError):
                verify(target)
            app.write_bytes(valid)
            self.assertIs(verify(target)["m1_installable"], False)
            (target / "s3-merged.bin").write_bytes(b"")
            with self.assertRaises(ValueError):
                verify(target)
        for bad in (b"", b"\xe9", bytes(2621440), valid[:-1], bytes(wrong_chip), valid[:-1] + bytes([valid[-1] ^ 1])):
            with self.subTest(length=len(bad)):
                with self.assertRaises(ValueError):
                    verify_app(bad)


class PlayTests(unittest.TestCase):
    def test_no_idf_is_reported(self):
        env = os.environ.copy()
        env.pop("IDF_PATH", None)
        status = json.loads(subprocess.check_output(
            [sys.executable, ROOT / "tools/aicookie.py", "doctor"], env=env, text=True))
        self.assertEqual(status["practice_build"], "NOT RUN")
        self.assertIs(status["m1_installable"], False)

    def test_create_select_preserve_and_indent(self):
        with tempfile.TemporaryDirectory(prefix="aicookie 测试 ") as temp:
            target = Path(temp)
            for name in ("tools", "main", "templates"):
                (target / name).mkdir()
            shutil.copy(ROOT / "tools/new_play.py", target / "tools/new_play.py")
            shutil.copytree(ROOT / "templates/minimal-play", target / "templates/minimal-play")
            (target / "main/landscape_ui.c").write_text("")
            cmake = target / "main/CMakeLists.txt"
            original = b'  set(AICOOKIE_PLAY_SRC "landscape_ui.c")  # selected\r\n'
            cmake.write_bytes(original)
            cmd = [sys.executable, target / "tools/new_play.py"]
            subprocess.run(cmd + ["first-game"], check=True, capture_output=True)
            first = target / "main/plays/first-game.c"
            first.write_text("original author content")
            self.assertNotEqual(subprocess.run(cmd + ["first-game"], capture_output=True).returncode, 0)
            self.assertEqual(first.read_text(), "original author content")
            subprocess.run(cmd + ["second-game"], check=True, capture_output=True)
            subprocess.run(cmd + ["--select", "first-game"], check=True, capture_output=True)
            self.assertIn('"plays/first-game.c"', cmake.read_text())
            subprocess.run(cmd + ["--reset"], check=True, capture_output=True)
            self.assertEqual(cmake.read_bytes(), original)
            cmake.write_bytes(original * 2)
            self.assertNotEqual(subprocess.run(cmd + ["third-game"], capture_output=True).returncode, 0)
            self.assertEqual(cmake.read_bytes(), original * 2)
            self.assertFalse((target / "main/plays/third-game.c").exists())


if __name__ == "__main__":
    unittest.main()
