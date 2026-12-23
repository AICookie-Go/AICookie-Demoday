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
