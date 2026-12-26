"""Check the release index in both Git checkouts and source ZIPs."""
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
HISTORY = ROOT / "iterations"


class ToolkitVersionTests(unittest.TestCase):
    def test_maintenance_can_resume_from_either_entry(self):
        for name in ("README.md", "AGENTS.md"):
            self.assertIn("](iterations/README.md#当前接力)", (ROOT / name).read_text(encoding="utf-8"))
        index = (HISTORY / "README.md").read_text(encoding="utf-8")
        for name in ("GOAL.md", "PLAN.md", "WORKLOG.md"):
            self.assertIn(f"]({name})", index)
        current = index.split("## 当前接力\n", 1)[1].split("\n## ", 1)[0]
        for field in ("目前做到哪里", "唯一在推进的目标", "下一步", "怎么算通过", "阻塞与可继续项"):
            self.assertRegex(current, rf"(?m)^\| {field} \| \S.+ \|$")
        self.assertIn("](PLAN.md#", current)
        version = (HISTORY / "VERSION").read_text(encoding="ascii").strip()
        self.assertIn(f"v{version}", current)
        self.assertIn(f"](v{version}.md)", (HISTORY / "PLAN.md").read_text(encoding="utf-8"))
        log = (HISTORY / "WORKLOG.md").read_text(encoding="utf-8")
        self.assertIn(f"v{version}", log)
        self.assertIn("下一步", log.rsplit("\n## ", 1)[-1])

    def test_offline_version_matches_readme_changelog_and_record(self):
        version = (HISTORY / "VERSION").read_text(encoding="ascii").strip()
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        raw = subprocess.check_output([sys.executable, str(ROOT / "tools/creator.py"), "version"],
                                      cwd=HISTORY, timeout=10)
        info = json.loads(raw)
        self.assertEqual(info["toolkit_version"], version)
        stage = "candidate" if (HISTORY / "CANDIDATE").is_file() else "release"
        self.assertEqual(info["toolkit_stage"], stage)
        lock = json.loads((ROOT / "sdk/m1.lock.json").read_text(encoding="utf-8"))
        self.assertEqual(info["game_sdk_version"], lock["game_sdk"])
        caps = json.loads(subprocess.check_output(
            [sys.executable, "-I", str(ROOT / "tools/creator.py"), "capabilities"],
            cwd=HISTORY, timeout=10))
        for key in ("toolkit_version", "toolkit_stage"):
            self.assertEqual(caps[key], info[key])
        tag = f"v{version}"
        for path in [ROOT / "README.md", ROOT / "docs/CHANGELOG.md", HISTORY / "README.md"]:
            with self.subTest(path=path):
                self.assertIn(f"{tag}.md)", path.read_text(encoding="utf-8"))
        self.assertTrue((HISTORY / f"{tag}.md").read_text(encoding="utf-8").startswith(f"# {tag} "))

    def test_history_keeps_each_release_reachable(self):
        index = (HISTORY / "README.md").read_text(encoding="utf-8")
        marker = HISTORY / "CANDIDATE"
        draft = None
        if marker.exists():
            draft = "v" + marker.read_text(encoding="ascii").strip()
            self.assertEqual(draft, "v" + (HISTORY / "VERSION").read_text(encoding="ascii").strip())
            self.assertIn(f"[{draft}]({draft}.md) · 本地候选", index)
            self.assertNotIn(f"/tree/{draft})", index)
        for record in HISTORY.glob("v*.md"):
            self.assertIn(f"]({record.name})", index)
            if record.stem != draft:
                self.assertIn(f"/tree/{record.stem})", index)

    def test_plan_preserves_existing_issue_ids(self):
        plan = (HISTORY / "PLAN.md").read_text(encoding="utf-8")
        items = re.findall(r"^\| \[([RS]\d+)\s", plan, re.M)
        self.assertEqual(len(items), len(set(items)))
        for prefix, count in (("R", 17), ("S", 8)):
            for number in range(1, count + 1):
                self.assertIn(f"{prefix}{number:02d}", items)

    def test_example_index_pairs_sources_and_behavior_cases(self):
        examples = ROOT / "examples"
        index = (examples / "README.md").read_text(encoding="utf-8")
        for source in (examples / "original").glob("*.c"):
            for item in (source, source.with_suffix(".test.json")):
                self.assertTrue(item.is_file(), item)
                self.assertIn(f"]({item.relative_to(examples).as_posix()})", index)
