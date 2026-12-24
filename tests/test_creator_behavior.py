"""Repository contracts and per-example host cases. No network, IDF or device."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from test_creator import creator


class BehaviorTests(unittest.TestCase):
    def test_case_input_and_release(self):
        frames = [{"ms": 0}, {"ms": 10, "keys": ["A"]}, {"ms": 20, "keys": ["A"]},
                  {"ms": 30}, {"ms": 40, "keys": ["A"], "text": ["02"]}]
        self.assertEqual(creator.case_input(frames),
                         b"0 0 0 1\n10 1 1 0\n20 1 0 0\n30 0 0 0\n40 1 1 0\n")
        for bad in ([], [{"ms": 0}, {"ms": 1}], [{"ms": 0}, {"ms": 1, "text": []}],
                    [{"ms": 0}, {"ms": 1, "keys": ["Z"], "text": ["foo"]}],
                    [{"ms": 0}, {"ms": 0, "rect": [1, 1, 1, 1]}]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                creator.case_input(bad)

    def test_reference_cases(self):
        index = (creator.ROOT / "examples/README.md").read_text(encoding="utf-8")
        for src in sorted(creator.EXAMPLES.glob("*.c")):
            with self.subTest(name=src.name):
                self.assertIn(f"(original/{src.name})", index)
                case = src.with_suffix(".test.json")
                self.assertIn(f"(original/{case.name})", index)
                creator.case_input(json.loads(case.read_bytes()))

    @unittest.skipUnless(creator.compiler(), "No host compiler")
    def test_host_replay(self):
        for src in sorted(creator.EXAMPLES.glob("*.c")):
            with self.subTest(name=src.name):
                result = creator.check(src, behavior=True)
                self.assertEqual(result["host_replay"], "PASS")
                for key in ("browser", "firmware", "device"):
                    self.assertEqual(result[key], "NOT RUN")

    @unittest.skipUnless(creator.compiler(), "No host compiler")
    def test_empty_program_cannot_pass_as_interactive(self):
        with tempfile.TemporaryDirectory(dir=creator.ROOT) as tmp, patch.object(creator, "IDEAS", Path(tmp)):
            src = Path(tmp) / "empty.c"
            src.write_text('#include "play.h"\nvoid play_init(void){}\n'
                           'void play_tick(uint32_t ms,unsigned h,unsigned p){}\n')
            with self.assertRaisesRegex(ValueError, "缺少同名用例"):
                creator.check(src, behavior=True)
            src.with_suffix(".test.json").write_text('[{"ms":0},{"ms":10,"keys":["A"],"text":["OK"]}]')
            with self.assertRaisesRegex(ValueError, "行为验证失败"):
                creator.check(src, behavior=True)
