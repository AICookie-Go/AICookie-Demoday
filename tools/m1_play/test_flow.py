import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import flow
from performance import analyze


def sample():
    return ("READY usb=1 audio=1\n" +
            "HIT 0 20000\nHIT 1 3000\n" * 5 +
            "".join(f"FPS 60 1000000 19000\nPCM blocks={500*i} err=0 gaps8=0\n"
                    for i in range(1, 31)))


class TestFlight(unittest.TestCase):
    def test_gate(self):
        self.assertTrue(analyze(sample())["passed"])
        for before, after in [("20000", "20001"), ("19000", "20001"), ("FPS 60", "FPS 54")]:
            self.assertFalse(analyze(sample().replace(before, after))["passed"])

    def test_invalid_samples(self):
        for a, b in [("HIT 1", "HIT 0"), ("err=0", "err=1"), ("gaps8=0", "gaps8=2"),
                     ("usb=1", "usb=0"), ("3000\n", "-1\n"), ("FPS", "MISSING")]:
            with self.assertRaises(ValueError):
                analyze(sample().replace(a, b))
        with self.assertRaises(ValueError):
            analyze(sample() + sample())

    def test_level(self):
        self.assertIn("SKY", flow.level("SKY", "01"*8))
        for title, chart in [('X"', "01"*8), ("X", "1"*16), ("X", "01")]:
            with self.assertRaises(ValueError):
                flow.level(title, chart)

    def test_reapproval(self):
        with tempfile.TemporaryDirectory() as d, patch("flow.build") as build, \
                patch("flow.subprocess.run") as write:
            root = Path(d)
            image = root / "game0/build/flight.bin"
            image.parent.mkdir(parents=True)
            image.write_bytes(b"first")
            approved = flow.digest(image)
            (root / "preview.sha256").write_text(approved)
            with self.assertRaises(ValueError):
                flow.confirm(root, "wrong", root)
            build.assert_not_called()
            new = root / "different"
            new.write_bytes(b"changed")
            build.return_value = new
            with self.assertRaises(ValueError):
                flow.confirm(root, approved, root)
            write.assert_not_called()

    def test_pinned_preview_calls_adapter_only_after_rebuild(self):
        with tempfile.TemporaryDirectory() as d, patch("flow.build") as build, \
                patch("flow.subprocess.run") as write:
            root = Path(d)
            image = root / "game0/build/flight.bin"
            image.parent.mkdir(parents=True)
            image.write_bytes(b"preview")
            approved = flow.digest(image)
            (root / "preview.sha256").write_text(approved)
            build.return_value = image
            adapter = root / "fixture"
            flow.confirm(root, approved, adapter)
            build.assert_called_once_with(root)
            write.assert_called_once_with(["bash", str(adapter.resolve()), str(image), approved],
                                          cwd=root, check=True)


class TestOriginalPlay(unittest.TestCase):
    def test_independent_sources(self):
        import hashlib
        import json
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            kit = root / "kit"
            (kit / "game_sdk").mkdir(parents=True)
            (kit / "partitions.csv").touch()
            (kit / "game_sdk/game_display.c").write_text(
                "memcpy(staging, cursor, chunk);\nvoid game_display_flush_rect("
                "memcpy(staging + i * row_bytes, src, row_bytes);")
            for name in ("draw", "puzzle"):
                src = root / (name + ".c")
                src.write_text(f"void play_init(void) {{ {name}(); }}")
                out = root / name
                flow.generate(kit, out, play_source=src)
                main = out / "game0/main"
                self.assertEqual((main / "play.c").read_bytes(), src.read_bytes())
                self.assertFalse((main / "level.h").exists())
                self.assertEqual(json.loads((out / "level.json").read_text()),
                                 dict(kind="source", source_sha256=hashlib.sha256(src.read_bytes()).hexdigest()))
            flow.generate(kit, root / "old", "SKY", "01"*8)
            self.assertTrue((root / "old/game0/main/level.h").exists())

    def test_invalid_source(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            src = root / "empty.c"
            src.touch()
            for args in [(None, None, src), ("SKY", "01"*8, src), (None, None, root/"bad.bin")]:
                with self.assertRaises(ValueError):
                    flow.generate(root/"kit", root/"out", *args)
