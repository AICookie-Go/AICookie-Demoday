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
                     "main/CMakeLists.txt"):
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

    def test_previous_build_is_not_replaced_on_failure_or_stale_result(self):
        self.invoke("init")
        compiler = self.root / "tools/preview.py"
        compiler.write_text(
            'import sys\nfrom pathlib import Path\n'
            'assert sys.argv[1:] == ["--build", "--no-open"]\n'
            'p = Path("preview/s3-sim-merged.bin")\n'
            'p.parent.mkdir(exist_ok=True)\n'
            'tmp = p.with_suffix(".tmp")\n'
            'tmp.write_bytes(Path("my-game/game.c").read_bytes())\n'
            'tmp.replace(p)\n', encoding="utf-8")
        for content in (b"first", b"second"):
            self.game.write_bytes(content)
            self.invoke("build")
            self.assertEqual(self.output.read_bytes(), content)
        for program in ("raise SystemExit(2)", "pass"):
            compiler.write_text(program, encoding="utf-8")
            self.invoke("build", fail=True)
            self.assertEqual(self.output.read_bytes(), b"second")


if __name__ == "__main__":
    unittest.main()
