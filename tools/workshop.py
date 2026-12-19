#!/usr/bin/env python3
"""现场创作。init 建立或继续我的游戏，build 编译并保存试玩固件。"""
import argparse
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "my-game"
GAME = PROJECT / "game.c"
NOTES = PROJECT / "README.md"
BRIDGE = ROOT / "main/plays/my-game.c"
INCLUDE = '#include "../../my-game/game.c"\n'
SOURCE = ROOT / "preview/s3-sim-merged.bin"
OUTPUT = PROJECT / "preview" / SOURCE.name

README = """# 我的圣诞游戏

AICookie-Demoday 原仓库仅供查阅和获取 Starter。在自己的电脑上使用独立副本开发和编译，不向原仓库推送作品。

游戏名　待填写

一句话玩法　玩家要做什么？圣诞元素怎样参与游戏？

## 本局规则

- 目标和挑战　待填写
- 操作与反馈　方向键、A、B、Y、X 按需使用，键盘同名。仅通过模板输入事件响应，不直接控制 GPIO。
- 结束与重开　待填写

## 掌机限制与本作的设计

动手前阅读 [仓库规则](../AGENTS.md)、[开发指南](../docs/development/ai-guide.md)、
[硬件规格](../docs/hardware-design/specifications.md) 和 [按键映射](../docs/hardware-design/按键映射表.md)。
对照 [原始模板](../templates/minimal-play/play_main.c)、[屏幕接口](../main/board_port.h) 和
[输入定义](../components/input_abstraction/include/input_types.h)，把下面三项改成自己游戏的具体设计。

- 画面　320×240 横屏，无触摸，使用 LVGL 和模板的 RGB565 字节序，不自行交换颜色。主画面、分数和提示分别放哪里？待填写
- 输入　上下左右和从右到左的 A、B、Y、X 可用。每个用到的键做什么？待填写
- 资源　按 ESP32-S3 的当前配置和分区控制素材用量。默认使用内置 ASCII 字体。核心玩法不依赖联网、配网、音频或传感器。还需要哪些资源？待填写

## 开发与试玩

- [ ] 核对当前仓库接口，写出自己的画面布局、键位和资源取舍。
- [ ] 写下创意，确定主要操作和一局如何结束。
- [ ] 在 game.c 实现可以玩完的一局。
- [ ] 编译成功，载入最新固件。
- [ ] 亲手验证开始、操作反馈、结算和重开。
- [ ] 请另一人试玩，记录反馈并改进一处。

## 版本记录

最近一次编译　待编译

试玩结果　待验证

玩家反馈与下一处改动　待记录

## 文件

编辑 game.c，素材放 assets/，演示录屏放 demo/。保留整个活动工程，便于继续开发。
在本机活动工程根目录运行 `python tools/workshop.py build --play`。
首次成功编译后会自动打开本机试玩页。下次修改后运行同一条命令，保持网页打开即可看到新版本。
失败时可能留有上次成功的固件。仿真镜像仅供网页试玩，切勿烧录。
配置和镜像校验通过后，仍要在网页确认字形、颜色、边界、按键和游戏流程。真机表现需另行验证。
"""


def check_paths():
    for p in (ROOT / "main", ROOT / "main/CMakeLists.txt", BRIDGE.parent, BRIDGE,
              PROJECT, GAME, NOTES, PROJECT / "assets", PROJECT / "demo",
              SOURCE.parent, SOURCE, OUTPUT.parent, OUTPUT):
        if p.is_symlink() or (p.exists() and p.resolve() != p):
            raise ValueError(f"路径是链接，已停止操作。请检查 {p.relative_to(ROOT)}。")
    for p in (SOURCE, OUTPUT):
        if p.exists() and not p.is_file():
            raise ValueError(f"固件路径被占用，请检查 {p.relative_to(ROOT)}。")


def prepare(create):
    check_paths()
    if PROJECT.exists() or BRIDGE.exists():
        if not (BRIDGE.is_file() and BRIDGE.read_text(encoding="utf-8") == INCLUDE
                and GAME.is_file() and NOTES.is_file()):
            raise ValueError("my-game 或入口文件已存在但内容不匹配。请先保留并核对原文件。")
        if any(p.exists() and not p.is_dir() for p in (PROJECT / "assets", PROJECT / "demo")):
            raise ValueError("assets 或 demo 路径已被文件占用。")
        print("继续已有作品，保留源码和记录。")
    elif create:
        src = (ROOT / "templates/minimal-play/play_main.c").read_text(encoding="utf-8")
        tag = '#define PLAY_NAME "minimal"'
        if src.count(tag) != 1:
            raise ValueError("找不到唯一的模板名称，请使用完整的活动工程。")
        BRIDGE.parent.mkdir(exist_ok=True)
        PROJECT.mkdir()
        for path, content in ((GAME, src.replace(tag, '#define PLAY_NAME "my-game"')),
                              (NOTES, README), (BRIDGE, INCLUDE)):
            with path.open("x", encoding="utf-8", newline="\n") as f:
                f.write(content)
    else:
        raise ValueError("请先在活动仓库根目录运行 python tools/workshop.py init。")
    for name in ("assets", "demo"):
        (PROJECT / name).mkdir(exist_ok=True)
    subprocess.run([sys.executable, "tools/new_play.py", "--select", "my-game"],
                   cwd=ROOT, check=True, stdout=subprocess.PIPE)


def check_starter(image):
    """核对本次编译的配置、Starter 网页接口及合并镜像，不能代替实际试玩。"""
    cfg = dict(line.split("=", 1) for line in (ROOT / "sdkconfig.sim").read_text(
        encoding="utf-8").splitlines() if line.startswith("CONFIG_") and "=" in line)
    expected = {"CONFIG_IDF_TARGET": '"esp32s3"', "CONFIG_AICOOKIE_SIM_PANEL": "y",
                "CONFIG_LV_COLOR_DEPTH": "16", "CONFIG_LV_COLOR_16_SWAP": "y",
                "CONFIG_ESPTOOLPY_FLASHSIZE": '"16MB"'}
    for key, value in expected.items():
        if cfg.get(key) != value:
            raise ValueError(f"sdkconfig.sim 应为 {key}={value}，请核对 Starter 配置。")
    if cfg.get("CONFIG_AICOOKIE_BLE_PROV", "n") != "n":
        raise ValueError("仿真配置不应启用 BLE 配网。")

    def header(name):
        text = (ROOT / "main" / name).read_text(encoding="utf-8")
        return re.sub(r"/\*.*?\*/|//[^\n]*", "", text, flags=re.S)

    screen = header("board_port.h")
    if not all(re.search(rf"\bSCREEN_{key}\s*=\s*{size}\b", screen)
               for key, size in (("WIDTH", 320), ("HEIGHT", 240))):
        raise ValueError("Starter 屏幕应为 320×240 横屏，请检查 main/board_port.h。")
    pins = dict(re.findall(r"^\s*#define\s+BOARD_(\w+)\s+(\w+)", header("board_pins.h"), re.M))
    # Starter 网页输入协议，仅作对照。应用程序仍通过模板获取按键。
    keys = ("UP", "DOWN", "LEFT", "RIGHT", "A", "B", "X", "Y")
    pins.setdefault("KEY_X", pins.get("KEY_AUX1", pins.get("KEY_AUX")))
    pins.setdefault("KEY_Y", pins.get("KEY_AUX2"))
    if (pins.get("PINS_READY") != "1" or
            [pins.get("KEY_" + k) for k in keys] != "21 38 39 40 41 42 2 18".split()):
        raise ValueError("Starter 八键映射与网页不一致，请检查 main/board_pins.h。")

    # 从合并镜像中的 ESP-IDF 分区表读取 factory 类型、偏移和容量。
    offset = int(cfg.get("CONFIG_PARTITION_TABLE_OFFSET", "-1"), 0)
    entry = struct.Struct("<HBBII20x")
    if offset <= 0 or image.stat().st_size > 16 * 1024 * 1024:
        raise ValueError("分区表偏移或合并镜像尺寸无效。")
    app = ROOT / "build-sim/aicookie_starter.bin"
    size = app.stat().st_size
    with image.open("rb") as stream:
        stream.seek(offset)
        for _ in range(0x1000 // entry.size):
            data = stream.read(entry.size)
            if len(data) != entry.size:
                break
            magic, kind, subtype, start, limit = entry.unpack(data)
            if magic != 0x50AA:
                break
            if (kind, subtype) == (0, 0):  # app / factory
                if not 0 < size <= limit or start + limit > 16 * 1024 * 1024:
                    raise ValueError(f"应用或 factory 分区大小异常。应用 {size} 字节，分区 {limit} 字节。")
                stream.seek(start)
                if stream.read(size) != app.read_bytes():
                    raise ValueError("合并镜像中的应用与本次编译的应用不一致。")
                print(f"Starter 配置和镜像校验通过。应用 {size} / {limit} 字节。")
                return
    raise ValueError("在合并镜像的分区表中未找到 factory 应用。")


def build():
    previous = SOURCE.stat() if SOURCE.is_file() else None
    cmd = [sys.executable, "tools/preview.py", "--build", "--no-open"]
    subprocess.run(cmd, cwd=ROOT, check=True, env=dict(os.environ, AICOOKIE_WORKSHOP="1"))
    check_paths()
    if not SOURCE.is_file() or not SOURCE.stat().st_size:
        raise ValueError("未生成有效固件。")
    if previous is not None and os.path.samestat(previous, SOURCE.stat()):
        raise ValueError("未确认本次生成了新固件，已保留原试玩版本。")
    OUTPUT.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=OUTPUT.parent, prefix=".stage-") as tmp:
        staged = Path(tmp) / OUTPUT.name
        shutil.copyfile(SOURCE, staged)
        check_starter(staged)
        os.replace(staged, OUTPUT)
    print("本次作品固件", OUTPUT)
    print("作品已在本机编译，仅供仿真。", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init", help="创建或继续 my-game 作品")
    builder = commands.add_parser("build", help="编译并核验当前作品")
    builder.add_argument("--play", action="store_true", help="自动打开本机预览，改动后自动更新")
    args = parser.parse_args()
    prepare(args.command == "init")
    if args.command == "build":
        build()
        if args.play:
            try:
                subprocess.run([sys.executable, "tools/live_preview.py"], cwd=ROOT, check=True)
            except (OSError, subprocess.CalledProcessError):
                sys.exit("编译和校验已通过，本机预览还未就绪。检查 .aicookie-preview/game.log 后运行 python tools/live_preview.py。")
    else:
        print("作品目录", PROJECT)
        print("按 my-game/README.md 核对掌机限制，记录设计和按键，再编辑 my-game/game.c。")
        print("完成修改后运行 python tools/workshop.py build --play。")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(f"操作未完成。{exc} 如已有固件，请勿将它当作本次构建结果。")
