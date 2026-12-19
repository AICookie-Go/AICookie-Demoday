"""隔离启动真实的本机服务。浏览器及模拟器压缩包均使用测试替身。"""
import hashlib
from http.client import HTTPConnection
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
import unittest
from urllib.parse import urlsplit
from zipfile import ZipFile

SCRIPT = Path(__file__).resolve().parents[1] / "tools/live_preview.py"


class LivePreviewTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "本机 副本"
        tools = self.root / "tools"
        tools.mkdir(parents=True)
        self.cache = self.root / ".aicookie-preview"
        bundle = self.root / "mock.zip"
        with ZipFile(bundle, "w") as archive:
            for name in ("index.html", "app.js", "core.wasm", "sim-worker.js", "aicookie.png", "secret"):
                archive.writestr(name, name.encode())
        src = SCRIPT.read_text(encoding="utf-8")
        digest = hashlib.sha256(bundle.read_bytes()).hexdigest()
        src = re.sub(r"^PREVIEW_SHA256 = .+$", f"PREVIEW_SHA256 = '{digest}'", src, flags=re.M)
        src = re.sub(r"^PREVIEW_URL = .+$", f"PREVIEW_URL = {bundle.as_uri()!r}", src, flags=re.M)
        (tools / SCRIPT.name).write_text(src, encoding="utf-8")
        self.app = self.root / "my-game/preview/s3-sim-merged.bin"
        self.practice = self.root / "preview/s3-sim-merged.bin"
        for path in (self.app, self.practice):
            path.parent.mkdir(parents=True)
        self.addCleanup(self.stop_all)

    def invoke(self, *args, fail=False):
        code = ("import live_preview as lp; "
                "lp.webbrowser.open=lambda url:print('OPEN',url) or True; lp.main()")
        result = subprocess.run([sys.executable, "-B", "-c", code, *args],
                                cwd=self.root / "tools", capture_output=True, timeout=10)
        self.assertEqual(result.returncode != 0, fail, result.stderr)
        return result.stdout

    def stop_all(self):
        for mode in ("game", "practice"):
            if (self.cache / (mode + ".url")).exists():
                self.invoke("--stop", *(["--practice"] if mode == "practice" else []))
        for _ in range(20):
            if not list(self.cache.glob("*.url")):
                return
            time.sleep(0.1)
        self.fail("预览未关闭")

    def start(self, *args):
        output = self.invoke(*args)
        mode = "practice" if args else "game"
        url = (self.cache / (mode + ".url")).read_text()
        self.assertIn(b"OPEN " + url.encode(), output)
        return urlsplit(url)

    def fetch(self, url, name="", headers=None):
        conn = HTTPConnection(url.hostname, url.port, timeout=3)
        try:
            conn.request("GET", name if name.startswith("/") else url.path + name, headers=headers or {})
            response = conn.getresponse()
            return response.status, response.read(), response.headers
        finally:
            conn.close()

    def test_firmware_and_reuse(self):
        url = self.start()
        (self.root / "mock.zip").unlink()  # 后续运行必须使用已校验的缓存
        self.assertEqual(self.fetch(url, "current.bin")[0], 404)
        self.app.write_bytes(b"first")
        status, body, headers = self.fetch(url, "current.bin")
        self.assertEqual((status, body), (200, b"first"))
        self.assertEqual(headers["Cache-Control"], "no-store")
        tag = {"If-None-Match": headers["ETag"]}
        self.assertEqual(self.fetch(url, "current.bin", tag)[:2], (304, b""))
        self.app.write_bytes(b"other")
        self.assertEqual(self.fetch(url, "current.bin", tag)[:2], (200, b"other"))
        again = self.invoke()
        self.assertNotIn(b"OPEN ", again)
        self.assertIn(url.geturl().encode(), again)
        practice = self.start("--practice")
        self.practice.write_bytes(b"practice")
        self.assertEqual(self.fetch(practice, "current.bin")[1], b"practice")
        self.invoke("--stop", "--practice")
        self.assertFalse((self.cache / "practice.url").exists())
        self.assertEqual(self.fetch(url, "current.bin")[1], b"other")

    def test_whitelist(self):
        url = self.start()
        status, data, headers = self.fetch(url)
        self.assertEqual((status, data), (200, b"index.html"))
        self.assertIsNone(headers["Access-Control-Allow-Origin"])
        self.assertEqual(self.fetch(url, "core.wasm")[2]["Content-Type"], "application/wasm")
        for name in ("secret", "../secret", "%2e%2e/secret", "app.js?token", "stop", "/app.js", "/"):
            self.assertIn(self.fetch(url, name)[0], (403, 404))
        self.assertEqual(self.fetch(url, "app.js", {"Host": "example.org"})[0], 403)
        self.assertFalse((self.cache / "app.js").exists())

    def test_reject_bad_zip(self):
        (self.root / "mock.zip").write_bytes(b"bad")
        self.invoke(fail=True)
        self.assertFalse((self.cache / "preview-v1.zip").exists())


if __name__ == "__main__":
    unittest.main()
