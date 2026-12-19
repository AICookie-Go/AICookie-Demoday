#!/usr/bin/env python3
"""Read-only inventory for the workshop. No subprocess, network, install or build."""
import os
from pathlib import Path
import platform
import re
import shutil
import sys


def unique(paths):
    return list(dict.fromkeys(Path(p).expanduser() for p in paths if p))


def version(sdk):
    try:
        text = (sdk / "tools/cmake/version.cmake").read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return "未知版本"
    parts = dict(re.findall(r"set\(\s*IDF_VERSION_(MAJOR|MINOR|PATCH)\s+(\d+)", text))
    return ".".join(parts.get(k, "?") for k in ("MAJOR", "MINOR", "PATCH"))


def main():
    home = Path.home()
    env = os.environ.get
    folders = [home / "esp", home / ".espressif" / "frameworks", Path("/opt/esp")]
    if os.name == "nt":
        folders.extend([Path("C:/Espressif/frameworks"), Path("C:/Espressif")])
    candidates = [env("IDF_PATH"), env("AICOOKIE_IDF_PATH")]
    cmd = shutil.which("idf.py")
    if cmd:
        candidates.append(Path(cmd).resolve().parent.parent)
    for folder in folders:
        candidates.extend(sorted(folder.glob("esp-idf*")))
        candidates.extend([folder / "idf", *sorted((folder / "v6.0.1").glob("esp-idf*"))])
    sdk = [p for p in unique(candidates) if (p / "tools/idf.py").is_file()]
    roots = unique([env("IDF_TOOLS_PATH"), home / ".espressif-v6.0.1",
                    home / ".espressif", "C:/Espressif" if os.name == "nt" else None])
    print("只读检查 |", platform.system(), platform.machine(), "| Python", platform.python_version())
    if sys.version_info < (3, 10):
        print("当前 Python 可用于检查。构建请找已有的 Python 3.10+ 或 IDF 专用环境。")
    if not sdk:
        print("在常用目录未发现 SDK。请核对自定义目录或已激活的 IDF 终端。")
    for p in sdk:
        v = version(p)
        print("SDK", v, p, "（候选，需激活核验）" if v == "6.0.1" else "（请保留原环境）")
    py = Path("Scripts/python.exe" if os.name == "nt" else "bin/python")
    venvs = [env("IDF_PYTHON_ENV_PATH"), env("AICOOKIE_PY_ENV")]
    for root in roots:
        venvs.extend(sorted(root.glob("python_env/idf6.0*")))
    for p in unique(venvs):
        if (p / py).is_file():
            print("IDF Python 候选", p / py)
    for name, package in [("xtensa-esp32s3-elf-gcc", "xtensa-esp-elf"),
                          ("cmake", "cmake"), ("ninja", "ninja")]:
        active = shutil.which(name)
        print(name, "当前可见 " + active if active else "当前 PATH 未找到")
        file = name + (".exe" if os.name == "nt" else "")
        if name == "cmake":
            rel = ["*/bin/", "*/CMake.app/Contents/bin/", "*/CMake*/CMake.app/Contents/bin/"]
        elif name == "ninja":
            rel = ["*/", "*/bin/"]
        else:
            rel = ["*/xtensa-esp-elf/bin/"]
        for root in roots:
            base = root / "tools" / package
            for pattern in rel:
                for path in sorted(base.glob(pattern + file)):
                    if path.is_file() and os.access(path, os.X_OK) and str(path) != active:
                        print("  待核版本", path)
    print("仅列出候选。请先核对版本并在同一终端试编译。本机缺项先说明安装位置和预计下载量，经本人确认再补装。")


if __name__ == "__main__":
    main()
