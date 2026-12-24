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
    action = "test" if path.with_suffix(".test.json").is_file() else "check"
    api = hashlib.sha256(API.read_bytes()).hexdigest()
    return (
        f"请在当前 AICookie 工程继续修改 {source}，读本地 README.md 入口表和 AGENTS.md，接口有变化才查 play.h。\n"
        f"交接时的源码 SHA-256 为 {info['sha256']}，play.h 的 SHA-256 为 {api}。\n"
        "先比对两份摘要。有差异就说明变更并保留现有文件，核对要改的版本。\n"
        "保留可恢复副本，只改本作品，保留没有要求更改的规则与操作。\n"
        f"审查源码和用例，改后执行 python3 tools/creator.py {action} {source}，再用 python3 workbuddy.py {source} 本机试玩。\n"
        "报告改动、实际按键结果、未验证项与新版本。不要上传、推送或操作设备。\n"
        "这次想改的是……"
    )


# Keep in sync with the bit masks in play.h. Replay only on an explicit "test".
KEYS = {name: 1 << i for i, name in enumerate(("A", "B", "UP", "DOWN", "LEFT", "RIGHT", "MENU", "HOME"))}


def case_input(steps):
    if not isinstance(steps, list) or not 2 <= len(steps) <= 2048:
        raise ValueError("用例需要 2 到 2048 帧，含首屏和至少一次后续验证")
    frames = []
    last_ms, previous, checked = -1, 0, False
    for i, step in enumerate(steps):
        if not isinstance(step, dict) or step.keys() - {"ms", "keys", "text", "rect"}:
            raise ValueError(f"第 {i+1} 帧仅支持 ms、keys、text、rect")
        ms, keys = step.get("ms"), step.get("keys", [])
        if type(ms) is not int or not last_ms < ms <= 0xffffffff or (i == 0 and (ms or keys)):
            raise ValueError(f"第 {i+1} 帧请核对时间，首帧为 0 毫秒、无按键，之后递增")
        if not isinstance(keys, list) or not all(isinstance(k, str) and k in KEYS for k in keys):
            raise ValueError(f"第 {i+1} 帧按键无效，可选 {', '.join(KEYS)}")
        if "text" in step and not (isinstance(step["text"], list) and step["text"] and
                                   all(isinstance(t, str) and t.strip() for t in step["text"])):
            raise ValueError(f"第 {i+1} 帧 text 应为非空字符串列表")
        if "rect" in step and not (isinstance(step["rect"], list) and len(step["rect"]) in (4, 5)
                                   and all(type(x) is int for x in step["rect"])):
            raise ValueError(f"第 {i+1} 帧 rect 需要 x、y、宽、高和可选的颜色值")
        if i and ("text" in step or "rect" in step):
            checked = True
        held = sum(KEYS[k] for k in set(keys))
        frames.append(f"{ms} {held} {held & ~previous} {int(i == 0)}\n")
        previous, last_ms = held, ms
    if not checked:
        raise ValueError("首屏之后至少要验证一处文字或矩形变化")
    return "".join(frames).encode("ascii")


def replay(exe, steps, frames):
    # Read incremental draw commands from the existing host driver, not screenshots.
    with tempfile.TemporaryFile() as output:
        subprocess.run([str(exe)], cwd=exe.parent, input=frames, stdout=output,
                       timeout=5, check=True)
        output.seek(0)
        for step in steps:
            texts, rects, present = [], [], False
            for raw in output:
                line = raw.decode("ascii").rstrip("\r\n")
                if line == ".":
                    break
                if line.startswith("t "):
                    texts.append(line.split(" ", 5)[-1])
                elif line.startswith("r "):
                    rects.append([int(x) for x in line.split()[1:]])
                elif line.startswith("p "):
                    present = True
            else:
                raise ValueError(f"{step['ms']} ms 未收到完整帧")
            missing = [t for t in step.get("text", []) if t not in texts]
            rect = step.get("rect")
            if missing or (rect and not any(r[:len(rect)] == rect for r in rects)) or (
                    (rect or "text" in step) and not present):
                raise ValueError(f"行为验证失败，预期 {step}，实际文字 {texts[:12]}，"
                                 f"矩形 {rects[:4]}，提交画面 {present}")
        if output.read(1):
            raise ValueError("主机返回了多余的帧")


def check(arg, *, behavior=False):
    path = source_path(arg)
    info = describe(path)
    api_digest = hashlib.sha256(API.read_bytes()).hexdigest()
    if behavior:
        case = path.with_suffix(".test.json")
        if case.is_symlink() or not case.is_file():
            raise ValueError(f"缺少同名用例 {case.name}，见 docs/development/behavior-tests.md")
        data = case.read_bytes()
        steps = json.loads(data)
        frames = case_input(steps)
    cc = compiler()
    if not cc:
        raise ValueError("缺少 C 编译器，请查看 WORKBUDDY.md")
    with tempfile.TemporaryDirectory() as tmp:
        # Only the explicit test command executes the linked program.
        target = Path(tmp) / ("play.exe" if os.name == "nt" else "play")
        subprocess.run([cc, "-std=c11", "-O2", "-I", str(API.parent), str(HOST / "host/driver.c"),
                        str(path), "-o", str(target), "-lm"], cwd=tmp, check=True, timeout=90)
        def unchanged():
            if describe(path) != info or hashlib.sha256(API.read_bytes()).hexdigest() != api_digest:
                raise ValueError("源码或接口发生变化，请重新检查")
            if behavior and case.read_bytes() != data:
                raise ValueError("行为用例发生变化，请重新验证")

        unchanged()
        result = dict(info, api_sha256=api_digest, host_link="PASS", gameplay="NOT RUN",
                      browser="NOT RUN", firmware="NOT RUN", device="NOT RUN")
        if behavior:
            replay(target, steps, frames)
            unchanged()
            result.update(host_replay="PASS", frames=len(steps), case_sha256=hashlib.sha256(data).hexdigest(),
                          assertions=[s for s in steps if "text" in s or "rect" in s])
        return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    commands = ap.add_subparsers(dest="action", required=True)
    commands.add_parser("doctor")
    commands.add_parser("list")
    new = commands.add_parser("new")
    new.add_argument("name")
    new.add_argument("--from-example", choices=sorted(f.stem for f in EXAMPLES.glob("*.c")))
    commands.add_parser("check").add_argument("source")
    commands.add_parser("test", help="执行可信的本机作品并回放同名 .test.json").add_argument("source")
    commands.add_parser("handoff", help="只打印交接给 AI 的指令和版本，不含源码").add_argument("source")
    a = ap.parse_args()
    if a.action == "handoff":
        return handoff(a.source)
    if a.action == "new":
        return create(a.name, a.from_example)
    if a.action == "list":
        return {folder.name: [f.name for f in sorted(folder.glob("*.c")) if not f.is_symlink()]
                for folder in (IDEAS, EXAMPLES) if not folder.is_symlink()}
    if a.action in ("check", "test"):
        return check(a.source, behavior=a.action == "test")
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
        sys.exit(f"未完成。{error}")
