"""Test the workshop project lifecycle without an ESP-IDF installation."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class WorkshopTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "活动 Windows Mac"
        for name in ("tools/new_play.py", "tools/workshop.py", "templates/minimal-play/play_main.c",
                     "main/CMakeLists.txt", "main/board_port.h", "main/board_pins.h"):
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        self.game = self.root / "my-game/game.c"
        self.entry = self.root / "main/plays/my-game.c"
        self.output = self.root / "my-game/preview/s3-sim-merged.bin"

    def invoke(self, *args, fail=False):
        result = subprocess.run([sys.executable, "-B", "tools/workshop.py", *args],
                                cwd=self.root, capture_output=True)
        self.assertEqual(result.returncode != 0, fail, result.stderr)

    def test_init_and_resume(self):
        old = self.root / "main/plays/cookie-catch.c"
        old.parent.mkdir()
        old.write_bytes(b"original")
        self.invoke("init")
        self.assertIn('#define PLAY_NAME "my-game"', self.game.read_text(encoding="utf-8"))
        self.assertEqual(self.entry.read_text().strip(), '#include "../../my-game/game.c"')
        self.assertIn('AICOOKIE_PLAY_SRC "plays/my-game.c"',
                      (self.root / "main/CMakeLists.txt").read_text(encoding="utf-8"))
        for name in ("assets", "demo"):
            self.assertTrue((self.game.parent / name).is_dir())
        self.assertFalse(self.output.exists())
        self.game.write_bytes(b"new game")
        notes = self.game.parent / "README.md"
        brief = notes.read_text(encoding="utf-8")
        for required in ("specifications.md", "按键映射表.md", "play_main.c",
                         "320×240", "A、B、Y、X", "ESP32-S3", "input_types.h"):
            self.assertIn(required, brief)
        self.assertNotIn("[x]", brief)
        self.assertIn("本机", brief)
        self.assertNotIn("--cloud", brief)
        notes.write_bytes(b"my own rules")
        self.invoke("init")
        self.assertEqual(self.game.read_bytes(), b"new game")
        self.assertEqual(notes.read_bytes(), b"my own rules")
        self.assertEqual(old.read_bytes(), b"original")

    def test_conflicting_files(self):
        self.invoke("build", fail=True)
        self.entry.parent.mkdir()
        self.entry.write_bytes(b"existing")
        self.invoke("init", fail=True)
        self.assertEqual(self.entry.read_bytes(), b"existing")
        self.assertFalse(self.game.exists())
        self.entry.unlink()
        self.game.parent.mkdir()
        self.game.write_bytes(b"keep me")
        self.invoke("init", fail=True)
        self.assertEqual(self.game.read_bytes(), b"keep me")
        self.assertFalse(self.entry.exists())

    def test_linked_directory(self):
        other = self.root / "elsewhere"
        other.mkdir()
        try:
            self.game.parent.symlink_to(other, target_is_directory=True)
        except (NotImplementedError, OSError):
            self.skipTest("No symlink permission on this host")
        self.invoke("init", fail=True)
        self.assertEqual(list(other.iterdir()), [])

    def fake_build(self):
        self.invoke("init")
        (self.root / "build-sim").mkdir()
        (self.root / "sdkconfig.sim").write_text(
            'CONFIG_IDF_TARGET="esp32s3"\nCONFIG_AICOOKIE_SIM_PANEL=y\n'
            'CONFIG_ESPTOOLPY_FLASHSIZE="16MB"\nCONFIG_LV_COLOR_DEPTH=16\n'
            'CONFIG_LV_COLOR_16_SWAP=y\nCONFIG_PARTITION_TABLE_OFFSET=0x10000\n'
            '# CONFIG_AICOOKIE_BLE_PROV is not set\n', encoding="utf-8")
        compiler = self.root / "tools/preview.py"
        compiler.write_text("""
import struct
import sys
from pathlib import Path
assert sys.argv[1:] == ["--build", "--no-open"]
p = Path("preview/s3-sim-merged.bin")
p.parent.mkdir(exist_ok=True)
tmp = p.with_suffix(".tmp")
app = Path("my-game/game.c").read_bytes()
Path("build-sim/aicookie_starter.bin").write_bytes(app)
table = struct.pack("<HBBII20x", 0x50AA, 0, 0, 0x20000, 64)
tmp.write_bytes(bytes(0x10000) + table.ljust(0x10000, b"x") + app)
tmp.replace(p)
""", encoding="utf-8")
        return compiler

    def test_previous_build_is_not_replaced_on_failure_or_stale_result(self):
        compiler = self.fake_build()
        for content in (b"first", b"second"):
            self.game.write_bytes(content)
            self.invoke("build")
            self.assertEqual(self.output.read_bytes()[0x20000:], content)
        for program in ("raise SystemExit(2)", "pass"):
            compiler.write_text(program, encoding="utf-8")
            self.invoke("build", fail=True)
            self.assertEqual(self.output.read_bytes()[0x20000:], b"second")


    def test_local_validation_and_legacy_mapping(self):
        compiler = self.fake_build()
        self.game.write_bytes(b"first")
        self.invoke("build")
        previous = self.output.read_bytes()
        self.game.write_bytes(b"v2")
        config = self.root / "sdkconfig.sim"
        board = self.root / "main/board_pins.h"
        screen = self.root / "main/board_port.h"
        for path, old, new in (
            (config, "esp32s3", "esp32c3"),
            (config, "SIM_PANEL=y", "SIM_PANEL=n"),
            (config, "DEPTH=16", "DEPTH=32"),
            (config, "SWAP=y", "SWAP=n"),
            (config, "16MB", "4MB"),
            (config, "# CONFIG_AICOOKIE_BLE_PROV is not set", "CONFIG_AICOOKIE_BLE_PROV=y"),
            (screen, "320", "240"), (board, "KEY_UP", "KEY_UNKNOWN"),
            (compiler, "0x50AA", "0xFFFF"),
            (compiler, "0x20000, 64", "0x20000, 1"),
            (compiler, "+ app)", "+ b'no')"),
        ):
            with self.subTest(change=new):
                src = path.read_text(encoding="utf-8")
                self.assertIn(old, src)
                path.write_text(src.replace(old, new), encoding="utf-8")
                self.invoke("build", fail=True)
                self.assertEqual(self.output.read_bytes(), previous)
                path.write_text(src, encoding="utf-8")
        legacy = board.read_text(encoding="utf-8")
        legacy = "\n".join(line for line in legacy.splitlines() if "BOARD_KEY_AUX" not in line)
        board.write_text(legacy.replace("KEY_X", "KEY_AUX1").replace("KEY_Y", "KEY_AUX2"),
                         encoding="utf-8")
        self.invoke("build")
        self.assertEqual(self.output.read_bytes()[0x20000:], b"v2")


if __name__ == "__main__":
    unittest.main()
