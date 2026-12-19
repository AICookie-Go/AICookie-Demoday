#!/usr/bin/env python3
"""本机网页试玩。首次运行打开浏览器，后续构建沿用同一页面。"""
import argparse
from contextlib import contextmanager
import hashlib
from http.client import HTTPConnection, HTTPException
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import io
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys
import tempfile
import time
from urllib.request import urlopen
import webbrowser
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".aicookie-preview"
BUNDLE = CACHE / "preview-v1.zip"
PREVIEW_URL = "https://aicookie-play.ethanc2025.chatgpt.site/preview-v1.zip"
PREVIEW_SHA256 = '69f71ddbdb839eeef6451592b0aabbd1c7c84943ef0f7e7cde41d83067aa8610'
HOST = "127.0.0.1"
IDLE_SECONDS = 30 * 60
MAX_BYTES = 16 * 1024 * 1024
TYPES = {"index.html": "text/html; charset=utf-8", "app.js": "text/javascript",
         "sim-worker.js": "text/javascript", "core.wasm": "application/wasm",
         "aicookie.png": "image/png"}


def atomic_write(path, data):
    with tempfile.TemporaryDirectory(dir=CACHE) as tmp:
        staged = Path(tmp) / path.name
        staged.write_bytes(data)
        staged.replace(path)


def assets():
    data = BUNDLE.read_bytes() if BUNDLE.is_file() and BUNDLE.stat().st_size <= MAX_BYTES else b""
    if hashlib.sha256(data).hexdigest() != PREVIEW_SHA256:
        with urlopen(PREVIEW_URL, timeout=30) as response:
            data = response.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES or hashlib.sha256(data).hexdigest() != PREVIEW_SHA256:
            raise ValueError("模拟器资源包校验失败，请检查网络或更新 Starter。")
        atomic_write(BUNDLE, data)
    with ZipFile(io.BytesIO(data)) as archive:
        return {name: archive.read(name) for name in TYPES}


class Handler(BaseHTTPRequestHandler):
    timeout = 5

    def log_message(self, *args):
        pass  # 不记录访问令牌和轮询请求。

    def reply(self, status, data=b"", mime="text/plain", etag=None):
        self.send_response(status)
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.send_header("X-Frame-Options", "DENY")
        if etag:
            self.send_header("ETag", etag)
        if status != 304:
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        if data:
            self.wfile.write(data)

    def do_GET(self):
        server = self.server
        if self.headers.get_all("Host") != [server.host] or not self.path.startswith(server.prefix):
            return self.reply(403)
        name = self.path[len(server.prefix):] or "index.html"
        server.last_visit = time.monotonic()
        if self.command == "POST":
            if name != "stop" or self.headers.get("X-AICookie-Stop") != "1":
                return self.reply(403)
            self.reply(200, b"ok")
            server.stopping = True
            return
        if name == "ready":
            return self.reply(200, b"ok")
        if name in TYPES:
            return self.reply(200, server.files[name], TYPES[name])
        if name != "current.bin":
            return self.reply(404)
        path = server.firmware
        try:
            if not path.is_file() or path.resolve() != path or path.stat().st_size > MAX_BYTES:
                return self.reply(404)
            data = path.read_bytes()
        except OSError:
            return self.reply(404)
        if not data or len(data) > MAX_BYTES:
            return self.reply(404)
        tag = '"' + hashlib.sha256(data).hexdigest() + '"'
        if self.headers.get("If-None-Match") == tag:
            return self.reply(304, etag=tag)
        self.reply(200, data, "application/octet-stream", tag)

    do_POST = do_GET


def serve(state, practice):
    files = assets()
    with ThreadingHTTPServer((HOST, 0), Handler) as server:
        server.host = f"{HOST}:{server.server_port}"
        server.prefix = "/" + secrets.token_urlsafe(24) + "/"
        server.files = files
        server.firmware = (ROOT if practice else ROOT / "my-game") / "preview/s3-sim-merged.bin"
        server.timeout = 0.5
        server.stopping = False
        server.last_visit = time.monotonic()
        url = ("http://" + server.host + server.prefix).encode("ascii")
        atomic_write(state, url)
        try:
            while not server.stopping and time.monotonic() - server.last_visit < IDLE_SECONDS:
                server.handle_request()
        finally:
            if state.exists() and state.read_bytes() == url:
                state.unlink()


def existing(state, stop=False):
    if not state.is_file():
        return None
    try:
        url = state.read_text(encoding="ascii")
        match = re.fullmatch(r"http://127\.0\.0\.1:([0-9]{1,5})(/[\w-]{32}/)", url)
        if not match:
            return None
        conn = HTTPConnection(HOST, int(match[1]), timeout=1)
        try:
            if stop:
                conn.request("POST", match[2] + "stop", headers={"X-AICookie-Stop": "1"})
            else:
                conn.request("GET", match[2] + "ready")
            response = conn.getresponse()
            if response.status == 200 and response.read(3) == b"ok":
                return url
        finally:
            conn.close()
    except (OSError, HTTPException, ValueError, OverflowError):
        return None


@contextmanager
def launching(path):
    # 防止同一副本中两次同时启动。进程退出后锁由操作系统释放。
    with path.open("a+b") as lock:
        if os.name == "nt":
            import msvcrt
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--practice", action="store_true", help="预览会前练习固件")
    parser.add_argument("--stop", action="store_true", help="关闭当前模式的本机预览")
    parser.add_argument("--serve", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    CACHE.mkdir(mode=0o700, exist_ok=True)
    mode = "practice" if args.practice else "game"
    state = CACHE / (mode + ".url")
    log = CACHE / (mode + ".log")
    lock = CACHE / (mode + ".lock")
    if CACHE.resolve() != CACHE or any(p.is_symlink() for p in (state, log, lock, BUNDLE)):
        raise ValueError("预览目录或缓存文件是链接，请检查 .aicookie-preview。")
    if args.serve:
        return serve(state, args.practice)
    with launching(lock):
        url = existing(state, args.stop)
        if args.stop:
            if url:
                for _ in range(30):
                    if not state.exists():
                        break
                    time.sleep(0.05)
                else:
                    raise ValueError("预览尚在关闭中，请稍后重试。")
            print("已关闭本机预览。" if url else "本模式没有运行中的预览。")
            return
        if url:
            print("沿用本机预览", url)
            return
        command = [sys.executable, str(Path(__file__).resolve()), "--serve"]
        if args.practice:
            command.append("--practice")
        opts = ({"creationflags": subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP}
                if os.name == "nt" else {"start_new_session": True})
        print("正在准备本机预览。首次运行需要下载模拟器资源包。", flush=True)
        with log.open("wb") as output:
            child = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=output,
                                     stderr=subprocess.STDOUT, **opts)
        deadline = time.monotonic() + 90
        while child.poll() is None and time.monotonic() < deadline:
            url = existing(state)
            if url:
                break
            time.sleep(0.1)
        else:
            if child.poll() is None:
                child.terminate()
            raise ValueError(f"预览启动失败，请查看 {log}。")
    print("本机预览", url, flush=True)
    if not webbrowser.open(url):
        print("请在本机浏览器中打开上方链接。")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, BadZipFile) as exc:
        sys.exit(f"本机预览未启动。{exc}")
