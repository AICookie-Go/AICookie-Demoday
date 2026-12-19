#!/usr/bin/env python3
"""打开 AICookie 在线模拟器。只有传入 --build 才会运行本地编译。"""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
from urllib.parse import urlsplit
import webbrowser


ROOT = Path(__file__).resolve().parents[1]
SIMULATOR_URL = "https://aicookie-play.ethanc2025.chatgpt.site/"
IMAGE = ROOT / "preview" / "s3-sim-merged.bin"
BUILD = ROOT / "build-sim"
SDKCONFIG = ROOT / "sdkconfig.sim"
SIM_DEFAULTS = (
    "# 仿真配置，由 tools/build_sim.sh 生成\n"
    "CONFIG_AICOOKIE_SIM_PANEL=y\n"
    "CONFIG_AICOOKIE_BLE_PROV=n\n"
)


def sim_config_ready():
    if not SDKCONFIG.is_file():
        return False
    lines = SDKCONFIG.read_text(encoding="utf-8").splitlines()
    return ('CONFIG_IDF_TARGET="esp32s3"' in lines
            and "CONFIG_AICOOKIE_SIM_PANEL=y" in lines
            and "CONFIG_AICOOKIE_BLE_PROV=y" not in lines)


def check_merged(path):
    if not 0x20020 < path.stat().st_size <= 16 * 1024 * 1024:
        raise ValueError("合并镜像尺寸异常。")
    with path.open("rb") as stream:
        for offset in (0, 0x20000):
            stream.seek(offset)
            header = stream.read(24)
            if header[:1] != b"\xe9" or header[12:14] != b"\x09\x00":
                raise ValueError(f"未在 {offset:#x} 读到 ESP32-S3 镜像头。")


def replace_file(source, destination):
    # Windows 上浏览器短暂占用 .bin 时可稍后重试。不要先删除可用的上一版。
    for wait in (0.05, 0.1, 0.2, 0.4, 0.8, None):
        try:
            source.replace(destination)
            return
        except PermissionError as exc:
            if wait is None:
                raise OSError(f"无法替换 {destination}。请检查写权限并关闭占用文件的程序。") from exc
            time.sleep(wait)


def build_native():
    """使用已激活的 ESP-IDF 终端，无需 Bash、file 或其他 Unix 命令。"""
    idf = os.getenv("IDF_PATH") or os.getenv("AICOOKIE_IDF_PATH")
    if not idf or not (Path(idf) / "tools" / "idf.py").is_file():
        raise ValueError("找不到 IDF_PATH/tools/idf.py。请在 ESP-IDF 6.0.1 终端运行 python tools/preview.py --build。")
    if not shutil.which("xtensa-esp32s3-elf-gcc"):
        raise ValueError("缺少 ESP32-S3 编译器，请激活 ESP-IDF 6.0.1 工具链。")
    defaults = ROOT / "sdkconfig.sim.defaults"
    if not defaults.is_file() or defaults.read_text(encoding="utf-8") != SIM_DEFAULTS:
        defaults.write_bytes(SIM_DEFAULTS.encode("utf-8"))
    env = os.environ.copy()
    for key in ("PYTHONPATH", "PYTHONHOME"):
        env.pop(key, None)
    env.update(IDF_PATH=idf, IDF_TARGET="esp32s3",
               SDKCONFIG_DEFAULTS=(ROOT / "sdkconfig.defaults").as_posix() + ";" + defaults.as_posix())

    def run_idf(*args):
        command = [sys.executable, str(Path(idf) / "tools" / "idf.py"),
                   "-B", "build-sim", "-D", "SDKCONFIG=" + SDKCONFIG.as_posix(), *args]
        subprocess.run(command, cwd=ROOT, env=env, check=True)

    cache = BUILD / "CMakeCache.txt"
    if (sim_config_ready() and cache.is_file()
            and re.search(r"^IDF_TARGET:[^=\n]+=esp32s3$", cache.read_text(encoding="utf-8"), re.M)):
        print("[sim-build] ESP32-S3 增量构建", flush=True)
        run_idf("build")
    else:
        print("[sim-build] 初始化 ESP32-S3 仿真构建", flush=True)
        run_idf("set-target", "esp32s3", "build")
    if not sim_config_ready():
        raise ValueError("ESP32-S3 仿真配置未生效。")
    with (BUILD / "aicookie_starter.elf").open("rb") as stream:
        header = stream.read(20)
    # ELF32, little endian, e_machine = EM_XTENSA (94).
    if header[:6] != b"\x7fELF\x01\x01" or header[18:20] != b"\x5e\x00":
        raise ValueError("ELF 架构不是 Xtensa，请检查目标。")

    IMAGE.parent.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=BUILD, prefix=".merge-") as merged_dir, \
            TemporaryDirectory(dir=IMAGE.parent, prefix=".stage-") as stage_dir:
        merged = Path(merged_dir) / IMAGE.name
        staged = Path(stage_dir) / IMAGE.name
        run_idf("merge-bin", "-o", str(merged))
        check_merged(merged)
        shutil.copyfile(merged, staged)
        replace_file(merged, BUILD / IMAGE.name)
        replace_file(staged, IMAGE)


def build_bash():
    script = ROOT / "tools" / "build_sim.sh"
    if not script.is_file():
        raise ValueError("缺少 tools/build_sim.sh，请使用完整的创作者仓库。")
    bash = shutil.which("bash")
    if not bash:
        raise ValueError("未找到 Bash。请先准备 Bash 和 ESP-IDF 6.0.1 环境。仅试玩可去掉 --build。")
    subprocess.run([bash, "tools/build_sim.sh"], cwd=ROOT, check=True)


def build():
    try:
        if sys.platform == "win32":
            build_native()
        else:
            build_bash()
        if not IMAGE.is_file() or not IMAGE.stat().st_size:
            raise ValueError(f"未找到有效的预览文件 {IMAGE}。请检查构建脚本的复制步骤。")
    except subprocess.CalledProcessError as error:
        print("编译失败，未打开新预览。请检查上方首条错误和 ESP-IDF 环境。"
              "已有的 .bin 可能仍是旧版。", file=sys.stderr)
        return error.returncode if error.returncode > 0 else 1
    except (OSError, ValueError) as error:
        print(f"新预览未就绪。{error}", file=sys.stderr)
        return 1
    print(f"编译成功，预览文件为 {IMAGE}")
    return 0


def open_page():
    url = urlsplit(SIMULATOR_URL)
    if url.scheme != "https" or not url.hostname or url.hostname.endswith(".invalid"):
        print("在线模拟器地址尚未配置。请维护者填写有效的 HTTPS 地址。", file=sys.stderr)
        return 1
    if sys.platform.startswith("linux") and not (os.getenv("DISPLAY") or os.getenv("WAYLAND_DISPLAY")):
        print("当前会话没有图形桌面。请在自己的电脑上打开上方网址。", file=sys.stderr)
        return 1
    try:
        if webbrowser.open(SIMULATOR_URL, new=2):
            print("已请求默认浏览器打开。若本机未弹出页面，请手动打开上方网址。")
            return 0
    except (webbrowser.Error, OSError) as error:
        print(error, file=sys.stderr)
    print("未能调用浏览器。请在自己的电脑上打开上方网址。", file=sys.stderr)
    return 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="本机编译，成功后再打开模拟器")
    parser.add_argument("--no-open", action="store_true", help="不调用浏览器，适合已在监听的页面")
    parser.add_argument("--play", action="store_true", help="会前练习成功后自动打开本地试玩并监听更新")
    args = parser.parse_args(argv)
    if args.play and (not args.build or args.no_open):
        parser.error("请在本机运行 python tools/preview.py --build --play")
    if args.build:
        status = build()
        if status:
            return status
    if args.play:
        return subprocess.run([sys.executable, "tools/live_preview.py", "--practice"], cwd=ROOT).returncode
    if os.getenv("AICOOKIE_WORKSHOP") == "1":
        return 0
    if args.build:
        print("会前自动试玩请运行 python tools/preview.py --build --play。")
    print(f"公开示例  {SIMULATOR_URL}")
    return 0 if args.no_open else open_page()


if __name__ == "__main__":
    sys.exit(main())
