"""ESP-IDF discovery and process isolation. No network, serial port or real build."""
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import idf_env as idf


class EnvironmentTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="aicookie idf ")
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.sdk = self.home / "esp" / ("esp-idf-v" + idf.VERSION)
        self.tools = self.home / (".espressif-v" + idf.VERSION)
        self.python = self.tools / f"python_env/idf{idf.SERIES}_py3.11_env" / idf.PYTHON
        for mock in (patch.object(Path, "home", return_value=self.home),
                     patch.dict(os.environ, {"PATH": "host-tools"}, clear=True)):
            mock.start()
            self.addCleanup(mock.stop)

    def install(self, version=idf.VERSION):
        (self.sdk / "tools/cmake").mkdir(parents=True)
        (self.sdk / "tools/idf.py").touch()
        spec = "".join(f"set(IDF_VERSION_{name} {n})\n"
                       for name, n in zip(("MAJOR", "MINOR", "PATCH"), version.split(".")))
        (self.sdk / "tools/cmake/version.cmake").write_text(spec)
        self.python.parent.mkdir(parents=True)
        self.python.touch()

    def test_inactive_detected_without_execution(self):
        self.install()
        with patch.object(idf, "_run") as run, self.assertRaisesRegex(ValueError, "未激活"):
            idf.resolve_idf(activate=False)
        run.assert_not_called()

    def test_incompatible_and_missing(self):
        with patch.object(idf, "_installations", return_value=[]) as scan:
            with self.assertRaisesRegex(ValueError, "未找到"):
                idf.resolve_idf()
            scan.assert_called_once()
        self.install("5.5.3")
        with patch.object(idf, "_installations", return_value=[(self.sdk, self.tools, self.python)]):
            with self.assertRaisesRegex(ValueError, "版本不符"):
                idf.resolve_idf()

    def test_activate_child_only(self):
        self.install()
        env = os.environ.copy()
        results = ["PATH=xtensa" + os.pathsep + "$PATH\nIDF_DEACTIVATE_FILE_PATH=unused",
                   f"ESP-IDF v{idf.VERSION}", "xtensa 15.2", "cmake version 3.30", "1.12"]
        with patch.object(idf, "_run", side_effect=results), patch("shutil.which", return_value="tool"):
            cmd, child = idf.resolve_idf()
        self.assertEqual(cmd, [str(self.python), str(self.sdk / "tools/idf.py")])
        self.assertEqual(child["IDF_TOOLS_PATH"], str(self.tools))
        self.assertTrue(child["PATH"].startswith("xtensa" + os.pathsep))
        self.assertIn("host-tools", child["PATH"])
        self.assertNotIn("IDF_DEACTIVATE_FILE_PATH", child)
        self.assertEqual(os.environ, env)

    def test_eim_manifest_with_custom_path(self):
        self.sdk = self.home / "custom/esp-idf"
        self.install()
        record = {"idfInstalled": [{"path": str(self.sdk), "idfToolsPath": str(self.tools),
                                    "python": str(self.python), "status": "finished"}]}
        manifest = self.home / ".espressif/tools/eim_idf.json"
        manifest.parent.mkdir(parents=True)
        manifest.write_text(json.dumps(record))
        self.assertIn((self.sdk, self.tools, self.python), list(idf._installations()))

    def test_active_reused_without_search(self):
        self.install()
        os.environ["IDF_PATH"] = str(self.sdk)
        outputs = [f"ESP-IDF v{idf.VERSION}", "15.2", "cmake version 3.30", "1.12"]
        with patch.object(idf, "_run", side_effect=outputs), patch("shutil.which", return_value="tool"):
            with patch.object(idf, "_installations") as scan:
                _, env = idf.resolve_idf()
                self.assertEqual(env["IDF_PATH"], str(self.sdk))
                scan.assert_not_called()

    def test_invalid_active_tool(self):
        self.install()
        os.environ["IDF_PATH"] = str(self.sdk)
        with patch.object(idf, "_run", side_effect=[f"ESP-IDF v{idf.VERSION}", ""]), \
                patch("shutil.which", return_value="tool"):
            with self.assertRaisesRegex(ValueError, "xtensa"):
                idf.resolve_idf(activate=False)

    def test_reject_project_executable(self):
        with patch("subprocess.check_output") as run, self.assertRaisesRegex(ValueError, "仓库外"):
            idf._run([str(idf.ROOT / "fake"), "--version"], {})
        run.assert_not_called()
