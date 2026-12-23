"""Create and select LVGL practice entries without rewriting author's sources."""
import argparse
import os
from pathlib import Path
import re
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CMAKE = ROOT / "main/CMakeLists.txt"
PLAYS = ROOT / "main/plays"
DEFAULT = "landscape_ui.c"
PATTERN = re.compile(r'^([ \t]*)set\s*\(\s*AICOOKIE_PLAY_SRC\s+"([^"\r\n]+)"\s*\)[ \t]*(?:#.*)?\r?$', re.M | re.I)


def entry():
    raw = CMAKE.read_bytes().decode("utf-8")
    matches = list(PATTERN.finditer(raw))
    if len(matches) != 1 or len(re.findall(r'^\s*set\s*\(\s*AICOOKIE_PLAY_SRC\b', raw, re.M | re.I)) != 1:
        raise ValueError("需要唯一一条 set(AICOOKIE_PLAY_SRC \"入口.c\")")
    return raw, matches[0]


def checked_file(relative):
    path = ROOT / "main" / relative
    if not path.is_file() or path.resolve() != path or not path.is_relative_to(ROOT / "main"):
        raise ValueError(f"不是有效的练习入口 {relative}")
    return path


def select(source):
    checked_file(source)
    original, match = entry()
    if CMAKE.is_symlink():
        raise ValueError("拒绝通过符号链接改写 CMakeLists.txt")
    if match[2] != source:
        updated = original[:match.start(2)] + source + original[match.end(2):]
        with tempfile.NamedTemporaryFile(dir=CMAKE.parent, delete=False) as temp:
            temp.write(updated.encode("utf-8"))
            candidate = Path(temp.name)
        try:
            if original != CMAKE.read_bytes().decode("utf-8"):
                raise ValueError("构建入口已被修改，请重新选择")
            os.chmod(candidate, CMAKE.stat().st_mode & 0o777)
            os.replace(candidate, CMAKE)
        finally:
            candidate.unlink(missing_ok=True)
    if entry()[1][2] != source:
        raise ValueError("入口切换未生效")
    print(f"当前练习入口 main/{source}")


def choose(name, create=False):
    if (not re.fullmatch(r"[a-z][a-z0-9-]{1,23}", name)
            or re.fullmatch(r"con|prn|aux|nul|com[1-9]|lpt[1-9]", name)):
        raise ValueError("请用 2–24 位小写字母、数字或连字符，以字母开头，避开系统保留名")
    if PLAYS.resolve() != PLAYS:
        raise ValueError("请使用普通的 main/plays 目录")
    entry()
    dest = PLAYS / f"{name}.c"
    if create:
        template = (ROOT / "templates/minimal-play/play_main.c").read_text(encoding="utf-8")
        marker = '#define PLAY_NAME "minimal"'
        if template.count(marker) != 1:
            raise ValueError("模板的 PLAY_NAME 定义不唯一")
        PLAYS.mkdir(exist_ok=True)
        try:
            with dest.open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(template.replace(marker, f'#define PLAY_NAME "{name}"'))
        except FileExistsError:
            raise ValueError(f"文件已存在，保留原作。继续编辑用 python3 tools/aicookie.py select {name}") from None
    select(f"plays/{name}.c")
    print("修改后运行 python3 tools/aicookie.py build。根工程仅供练习，不可安装到 M1。")


def show():
    print("默认入口", DEFAULT)
    print("当前入口", entry()[1][2])
    for path in sorted(PLAYS.glob("*.c")):
        print(path.stem)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", nargs="?")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--select", metavar="NAME")
    group.add_argument("--reset", action="store_true")
    group.add_argument("--list", action="store_true")
    args = parser.parse_args()
    if args.name and (args.select or args.list or args.reset):
        parser.error("请选择一种操作")
    try:
        if args.list:
            show()
        elif args.reset:
            select(DEFAULT)
        elif args.name or args.select:
            choose(args.select or args.name, create=args.name is not None)
        else:
            parser.print_help()
    except (OSError, ValueError) as exc:
        parser.exit(1, f"操作失败 {exc}\n")
