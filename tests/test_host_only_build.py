"""Computer-only services must stop before M1 setup or project generation."""
from pathlib import Path
import sys
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools/m1_play"))
import flow

SDK = ROOT / "sdk/m1"
CONNECTED = ROOT / "examples/original/connected.c"


class HostOnlyBuild(unittest.TestCase):
    def test_cli_stops_before_hardware_and_idf_checks(self):
        with patch.object(flow, "preflight") as preflight, patch.object(flow, "build") as build:
            for flags in ([], ["--hardware", "m1-121-ips", "--preview"]):
                with self.subTest(flags=flags), self.assertRaisesRegex(
                        ValueError, r"play_services\.h.*电脑试玩.*M1 BIN"):
                    flow.main(["build", "--source", str(CONNECTED), *flags])
            preflight.assert_not_called()
            build.assert_not_called()

    def test_isolated_python_reports_services_without_import_errors(self):
        cmd = [sys.executable, "-I", str(ROOT / "tools/m1_play/flow.py"), "build",
               "--source", str(CONNECTED)]
        result = subprocess.run(cmd, capture_output=True, timeout=10)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b"play_services.h", result.stderr)
        self.assertNotIn(b"Traceback", result.stderr)

    def test_direct_generation_rejects_services_without_creating_output(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "play.c"
            source.write_bytes(b'# include /* optional */ <play_services.h>\r\n')
            out = root / "project"
            for hardware in ("m1-121-ips", "m1-110-tn"):
                with self.subTest(hardware=hardware), self.assertRaisesRegex(ValueError, "电脑试玩"):
                    flow.generate(SDK, out, play_source=source, hardware=hardware)
                self.assertFalse(out.exists())

    def test_comments_leave_ordinary_plays_and_hardware_checks_intact(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "play.c"
            source.write_bytes(b'/*\n#include "play_services.h"\n*/\n' +
                               (ROOT / "examples/original/stopwatch.c").read_bytes())
            out = root / "project"
            with self.assertRaisesRegex(ValueError, "--hardware"):
                flow.generate(SDK, out, play_source=source)
            flow.generate(SDK, out, play_source=source, hardware="m1-121-ips")
            self.assertEqual((out / "game0/main/play.c").read_bytes(), source.read_bytes())
            self.assertEqual((out / "partitions.csv").read_bytes(), (SDK / "partitions.csv").read_bytes())

    def test_path_diagnostic_keeps_ordinary_errors(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "测试"
            flow.generate(SDK, out, play_source=ROOT / "examples/original/stopwatch.c",
                          hardware="m1-121-ips")
            for error, message in [(b"cannot read spec file '.../picolibc.specs'", "--out"),
                                   (b"syntax error", "构建退出码")]:
                def fail(*args, **kwargs):
                    kwargs["stdout"].write(error)
                    return flow.subprocess.CompletedProcess(args, 2)
                with patch.object(flow.subprocess, "run", side_effect=fail):
                    with self.assertRaisesRegex(ValueError, message):
                        flow.build(out, (["idf.py"], {}))
