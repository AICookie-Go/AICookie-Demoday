"""Native bootstrap and a fixed C11 probe. Never build or run a user's work."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from test_creator import creator


class HostSetupTests(unittest.TestCase):
    def doctor(self, **environment):
        proc = subprocess.run([sys.executable, "-X", "utf8", creator.ROOT / "tools/creator.py", "doctor"],
                              env={**os.environ, **environment}, capture_output=True, timeout=60)
        self.assertEqual(proc.returncode, 2, proc.stderr)
        report = json.loads(proc.stdout)
        self.assertFalse(report["local_requirements_found"])
        return report

    @unittest.skipUnless(creator.compiler(), "No host compiler")
    def test_real_probe_in_unicode_temp_dir(self):
        with tempfile.TemporaryDirectory(prefix="AICookie 测试 ") as tmp, patch.object(tempfile, "tempdir", tmp):
            result = creator.probe_compiler(creator.compiler())
            self.assertEqual(result, dict(compile="PASS", link="PASS", run="PASS"))
            self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_missing_override_does_not_silently_use_another_compiler(self):
        result = self.doctor(CC="aicookie-missing-compiler-12")
        self.assertIsNone(result["cc"])
        self.assertIn("CC", result["probe"]["detail"])

    @unittest.skipUnless(shutil.which("false") and shutil.which("true"), "POSIX exit-code tools")
    def test_failing_or_no_output_compiler(self):
        for name in ("false", "true"):
            with self.subTest(command=name):
                probe = self.doctor(CC=shutil.which(name))["probe"]
                self.assertEqual(probe["compile"], "FAIL")
                self.assertEqual(probe["link"], "NOT RUN")
                self.assertEqual(probe["run"], "NOT RUN")

    def test_link_error_and_wrong_runtime_output(self):
        def run(args, **kwargs):
            if "-o" in args:
                args[args.index("-o") + 1].write_bytes(b"test")
            if "-lm" in args and failed_stage == "link":
                return subprocess.CompletedProcess(args, 1, b"", b"link failed")
            return subprocess.CompletedProcess(args, 0, b"wrong", b"")

        for failed_stage in ("link", "run"):
            with self.subTest(stage=failed_stage), patch.object(subprocess, "run", side_effect=run):
                result = creator.probe_compiler("compiler")
                self.assertEqual(result["compile"], "PASS")
                self.assertEqual(result[failed_stage], "FAIL")
                if failed_stage == "link":
                    self.assertEqual(result["run"], "NOT RUN")

    @unittest.skipUnless(os.name == "posix" and shutil.which("bash"), "Bash bootstrap")
    def test_no_working_python(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("dirname", "uname", "false"):
                (Path(tmp) / name).symlink_to(shutil.which(name))
            (Path(tmp) / "python3").symlink_to("false")
            proc = subprocess.run([shutil.which("bash"), creator.ROOT / "tools/setup-host.sh"],
                                  cwd=tmp, env={"PATH": tmp}, capture_output=True, timeout=10)
            self.assertEqual(proc.returncode, 2, proc.stderr)
            self.assertIn(b"Python 3.9+", proc.stderr)
            self.assertIn(b"environment-setup.md", proc.stderr)

    @unittest.skipUnless(os.name == "posix" and shutil.which("bash"), "Bash bootstrap")
    def test_bootstrap_runs_doctor_and_propagates_its_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = subprocess.run([shutil.which("bash"), creator.ROOT / "tools/setup-host.sh"],
                                  cwd=tmp, env={**os.environ, "CC": "aicookie-missing-compiler-12"},
                                  capture_output=True, timeout=30)
            self.assertEqual(proc.returncode, 2, proc.stderr)
            result = json.loads(proc.stdout)
            self.assertFalse(result["local_requirements_found"])
            for field in ("browser", "firmware", "device"):
                self.assertEqual(result[field], "NOT RUN")
