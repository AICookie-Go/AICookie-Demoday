"""Regression tests that do not require an IDF, browser, network or device."""
import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("creator", ROOT / "tools/creator.py")
creator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(creator)


class CreatorTests(unittest.TestCase):
    def test_local_basics(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp, patch.object(creator, "IDEAS", Path(tmp)):
            info = creator.create("drawing", "ink")
            path = ROOT / info["path"]
            self.assertEqual(path.read_bytes(), (creator.EXAMPLES / "ink.c").read_bytes())
            path.write_bytes(b"preserved")
            with self.assertRaises(FileExistsError):
                creator.create("drawing", None)
            self.assertEqual(path.read_bytes(), b"preserved")
            for name in ("../x", "a/b", "con", "", "x.c"):
                with self.assertRaises(ValueError):
                    creator.create(name, None)

    def test_connected_handoff_and_limits(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp, patch.object(creator, "IDEAS", Path(tmp)):
            info = creator.create("my-weather", "connected")
            path = ROOT / info["path"]
            note = creator.handoff(path)
            self.assertIn(info["sha256"], note)
            self.assertIn("/status", note)
            self.assertIn("AICOOKIE_NET_HOSTS", note)
            self.assertIn(hashlib.sha256(creator.SERVICE_API.read_bytes()).hexdigest(), note)
            self.assertNotIn(str(ROOT), note)
            self.assertEqual(creator.capabilities()["bundled_m1"]["services_build"], "HOST_ONLY")

    def test_handoff_only_identifies_author_file_and_api(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "ideas"
            with patch.object(creator, "ROOT", Path(tmp)), patch.object(creator, "IDEAS", folder):
                info = creator.create("my-star", "falling_star")
                source = Path(tmp) / info["path"]
                prompt = creator.handoff(source)
                self.assertIn("ideas/my-star.c", prompt)
                self.assertIn(info["sha256"], prompt)
                self.assertIn(hashlib.sha256(creator.API.read_bytes()).hexdigest(), prompt)
                self.assertNotIn(str(folder), prompt)
                source.write_text("PRIVATE_SOURCE_MARKER")
                updated = creator.handoff(source)
                self.assertNotIn("PRIVATE_SOURCE_MARKER", updated)
                self.assertNotIn(info["sha256"], updated)
                self.assertEqual(source.read_text(), "PRIVATE_SOURCE_MARKER")
                self.assertEqual(list(folder.iterdir()), [source])
                bad = folder / "unsuitable name.c"
                bad.write_text("preserved")
                with self.assertRaises(ValueError):
                    creator.handoff(bad)

    @unittest.skipUnless(creator.compiler(), "No host compiler")
    def test_examples_and_blank(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp, patch.object(creator, "IDEAS", Path(tmp)):
            blank = ROOT / creator.create("mine", None)["path"]
            for path in [blank, *sorted(creator.EXAMPLES.glob("*.c"))]:
                with self.subTest(file=path.name):
                    result = creator.check(path)
                    self.assertEqual(result["sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
                    self.assertEqual(result["host_link"], "PASS")
                    self.assertEqual(result["device"], "NOT RUN")
