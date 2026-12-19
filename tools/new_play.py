#!/usr/bin/env python3
"""创建或选择 Starter 玩法。仅操作当前项目。"""
import argparse
import os
from pathlib import Path
import re
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MAIN = ROOT / "main"
CM = MAIN / "CMakeLists.txt"
PLAYS = MAIN / "plays"
TEMPLATE = ROOT / "templates" / "minimal-play" / "play_main.c"
ENTRY = re.compile(r'^set\(AICOOKIE_PLAY_SRC "([^"\r\n]+)"\)[ \t]*$', re.M)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("name", nargs="?", help="新玩法名，例如 cookie-catch")
    modes.add_argument("--select", metavar="NAME", help="切换到已有玩法")
    modes.add_argument("--reset", action="store_true", help="切回内置示例")
    modes.add_argument("--list", action="store_true", help="查看当前入口和已有玩法")
    opts = parser.parse_args()
    if MAIN.is_symlink() or CM.is_symlink() or PLAYS.is_symlink():
        raise ValueError("请在完整项目内操作，入口和玩法目录不应为符号链接。")
    cm = CM.read_text(encoding="utf-8")
    found = ENTRY.findall(cm)
    if len(found) != 1:
        raise ValueError("无法唯一定位 main/CMakeLists.txt 的 AICOOKIE_PLAY_SRC，未更改。")
    if opts.list:
        print("当前入口  main/" + found[0])
        for p in sorted(PLAYS.glob("*.c")):
            print("  " + p.stem)
        return
    source = "landscape_ui.c"
    if not opts.reset:
        name = opts.select or opts.name
        if not name or not re.fullmatch("[a-z][a-z0-9-]{1,23}", name):
            raise ValueError("名称需为 2 到 24 位小写字母、数字或连字符，以字母开头。")
        if name in {"con","prn","aux","nul"} or re.fullmatch("(com|lpt)[1-9]", name):
            raise ValueError("此名称在 Windows 上保留，请换一个名字。")
        source = "plays/" + name + ".c"
        target = MAIN / source
        if opts.select:
            if target.is_symlink() or not target.is_file():
                raise ValueError("未找到可用的已有玩法。可先运行 --list。")
        else:
            if target.exists() or target.is_symlink():
                raise ValueError(f"保留已有文件。如要继续编辑，运行 python tools/new_play.py --select {name}")
            text = TEMPLATE.read_text(encoding="utf-8")
            tag = '#define PLAY_NAME "minimal"'
            if text.count(tag) != 1:
                raise ValueError("模板未找到唯一的 PLAY_NAME。")
            PLAYS.mkdir(exist_ok=True)
            with target.open("x", encoding="utf-8", newline="\n") as fp:
                fp.write(text.replace(tag, f'#define PLAY_NAME "{name}"'))
    if not (MAIN / source).is_file():
        raise ValueError("入口文件不存在，未切换。")
    if found[0] != source:
        with tempfile.NamedTemporaryFile("w", dir=MAIN, delete=False, encoding="utf-8", newline="\n") as temp:
            temp.write(ENTRY.sub(f'set(AICOOKIE_PLAY_SRC "{source}")', cm))
        path = Path(temp.name)
        try:
            path.chmod(CM.stat().st_mode & 0o777)
            if cm != CM.read_text(encoding="utf-8"):
                raise ValueError("入口同时被其他程序修改，请检查后再用 --select 切换。")
            os.replace(path, CM)
        finally:
            if path.exists():
                path.unlink()
    print("当前入口  main/" + source)
    print("编译预览  python tools/preview.py --build")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
