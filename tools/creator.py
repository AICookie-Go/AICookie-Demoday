#!/usr/bin/env python3
"""Local authoring utilities for the single-file play.h API. No network or flash access."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
IDEAS = ROOT / "ideas"
EXAMPLES = ROOT / "examples/original"
HOST = ROOT / "tools/m1_play"
API = HOST / "open/play.h"


def compiler():
    return (shutil.which(os.environ.get("CC", "cc")) or
            shutil.which("clang") or shutil.which("gcc"))


def describe(path):
    if path.suffix != ".c" or path.is_symlink() or not path.is_file():
        raise ValueError("请选择普通的 .c 源文件")
    data = path.read_bytes()
    if not data.strip():
        raise ValueError("源码为空")
    return {"path": path.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(data).hexdigest()}


def create(name, example):
    if not re.fullmatch(r"[a-z][a-z0-9_-]{0,39}", name) or re.fullmatch(
            r"con|prn|aux|nul|com[0-9]|lpt[0-9]", name):
        raise ValueError("名称用小写字母开头，最多 40 个英文小写字母、数字、下划线或连字符")
    if IDEAS.is_symlink():
        raise ValueError("ideas 必须是本项目下的普通目录")
    IDEAS.mkdir(exist_ok=True)
    source = EXAMPLES / (example + ".c") if example else ROOT / "templates/original/play.c"
    path = IDEAS / (name + ".c")
    data = source.read_bytes()
    with path.open("xb") as handle:
        handle.write(data)
    return dict(describe(path), next=f"python3 workbuddy.py ideas/{path.name}")


def source_path(arg):
    path = Path(arg).absolute()
    if path.parent not in (IDEAS, EXAMPLES) or path.parent.is_symlink():
        raise ValueError("请选择本仓库 ideas/ 或 examples/original/ 下的单个作品")
    return path


def handoff(arg):
    path = source_path(arg)
    info = describe(path)
    if path.parent != IDEAS or not re.fullmatch(r"[a-z][a-z0-9_-]{0,39}\.c", path.name):
        raise ValueError("交接时请选择 ideas/ 中用 new 创建的作品，示例请先另存为自己的作品")
    source = info["path"]
    api = hashlib.sha256(API.read_bytes()).hexdigest()
    return (
        f"请在当前 AICookie 工程继续修改 {source}，先读 AGENTS.md 和 tools/m1_play/open/play.h。\n"
        f"交接时的源码 SHA-256 为 {info['sha256']}，play.h 的 SHA-256 为 {api}。\n"
        "先比对两份摘要。有差异就说明变更并保留现有文件，核对要改的版本。\n"
        "保留可恢复副本，只改本作品，保留没有要求更改的规则与操作。\n"
        f"改后执行 python3 tools/creator.py check {source}，再用 python3 workbuddy.py {source} 本机试玩。\n"
        "报告改动、实际按键结果、未验证项与新版本。不要上传、推送或操作设备。\n"
        "这次想改的是……"
    )


def check(arg):
    path = source_path(arg)
    info = describe(path)
    cc = compiler()
    if not cc:
        raise ValueError("缺少 C 编译器，请查看 WORKBUDDY.md")
    with tempfile.TemporaryDirectory() as tmp:
        # Match workbuddy.py's include and link options. Never execute the resulting program.
        target = Path(tmp) / ("play.exe" if os.name == "nt" else "play")
        subprocess.run([cc, "-std=c11", "-O2", "-I", str(API.parent), str(HOST / "host/driver.c"),
                        str(path), "-o", str(target), "-lm"], cwd=tmp, check=True, timeout=90)
        if describe(path) != info:
            raise ValueError("编译期间源码发生变化，请重新检查")
    return dict(info, api_sha256=hashlib.sha256(API.read_bytes()).hexdigest(),
                host_link="PASS", gameplay="NOT RUN", firmware="NOT RUN", device="NOT RUN")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    commands = ap.add_subparsers(dest="action", required=True)
    commands.add_parser("doctor")
    commands.add_parser("list")
    new = commands.add_parser("new")
    new.add_argument("name")
    new.add_argument("--from-example", choices=sorted(f.stem for f in EXAMPLES.glob("*.c")))
    commands.add_parser("check").add_argument("source")
    commands.add_parser("handoff", help="只打印交接给 AI 的指令和版本，不含源码").add_argument("source")
    a = ap.parse_args()
    if a.action == "handoff":
        return handoff(a.source)
    if a.action == "new":
        return create(a.name, a.from_example)
    if a.action == "list":
        return {folder.name: [f.name for f in sorted(folder.glob("*.c")) if not f.is_symlink()]
                for folder in (IDEAS, EXAMPLES) if not folder.is_symlink()}
    if a.action == "check":
        return check(a.source)
    required = [API, ROOT / "workbuddy.py", ROOT / "templates/original/play.c",
                *[HOST / "host" / x for x in ("driver.c", "preview.js", "index.html", "m1-front.png")]]
    missing = [f.relative_to(ROOT).as_posix() for f in required if not f.is_file()]
    return dict(python=sys.version.split()[0], cc=compiler(), missing=missing,
                local_requirements_found=bool(sys.version_info >= (3, 9) and compiler() and not missing),
                browser="NOT RUN", firmware="NOT RUN", device="NOT RUN")


if __name__ == "__main__":
    try:
        result = main()
        print(result if isinstance(result, str) else json.dumps(result, ensure_ascii=False, indent=2))
        if isinstance(result, dict) and result.get("local_requirements_found") is False:
            sys.exit(2)
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f"未完成，已有作品已保留。{error}")
