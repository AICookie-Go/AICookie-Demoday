#!/usr/bin/env python3
"""现场创作。init 建立或继续我的游戏，build 编译并保存试玩固件。"""
import argparse
import os
from pathlib import Path
import shutil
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

游戏名　待填写

一句话玩法　玩家要做什么？圣诞元素怎样参与游戏？

## 本局规则

- 目标和挑战　待填写
- 操作与反馈　方向键、A、B、Y、X 按需使用，键盘同名。
- 结束与重开　待填写

## 掌机限制与本作的设计

动手前阅读 [仓库规则](../AGENTS.md)、[开发指南](../docs/development/ai-guide.md)、
[硬件规格](../docs/hardware-design/specifications.md) 和 [按键映射](../docs/hardware-design/按键映射表.md)。
对照 [原始模板](../templates/minimal-play/play_main.c)、[屏幕接口](../main/board_port.h) 和
[输入定义](../components/input_abstraction/include/input_types.h)，把下面三项改成自己游戏的具体设计。

- 画面　320×240 横屏，无触摸。主画面、分数和提示分别放哪里？待填写
- 输入　上下左右和从右到左的 A、B、Y、X 可用。每个用到的键做什么？待填写
- 资源　按 ESP32-S3 的当前配置和分区控制素材用量。需要哪些字体和外设？缺少时如何玩？待填写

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
在活动仓库根目录运行 `python tools/workshop.py build`，个人云端加 `--cloud`。
成功后将本目录的 `preview/s3-sim-merged.bin` 拖进[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)。
失败时可能留有上次成功的固件。仿真镜像仅供网页试玩，切勿烧录。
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


def build(cloud):
    previous = SOURCE.stat() if SOURCE.is_file() else None
    cmd = (["bash", "tools/cloud.sh"] if cloud else
           [sys.executable, "tools/preview.py", "--build", "--no-open"])
    subprocess.run(cmd, cwd=ROOT, check=True)
    check_paths()
    if not SOURCE.is_file() or not SOURCE.stat().st_size:
        raise ValueError("未生成有效固件。")
    # Both Starter builders publish a newly staged file on every successful build.
    if previous is not None and os.path.samestat(previous, SOURCE.stat()):
        raise ValueError("未确认本次生成了新固件，已保留原试玩版本。")
    OUTPUT.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=OUTPUT.parent, prefix=".stage-") as tmp:
        staged = Path(tmp) / OUTPUT.name
        shutil.copyfile(SOURCE, staged)
        os.replace(staged, OUTPUT)
    print("本次作品固件", OUTPUT)
    print("拖入 https://aicookie-play.ethanc2025.chatgpt.site/ 试玩。禁止刷入掌机。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init", help="创建或继续 my-game 作品")
    compile_cmd = commands.add_parser("build", help="编译当前作品并保存仿真固件")
    compile_cmd.add_argument("--cloud", action="store_true", help="在已激活的个人云端编译")
    args = parser.parse_args()
    prepare(args.command == "init")
    if args.command == "build":
        build(args.cloud)
    else:
        print("作品目录", PROJECT)
        print("按 my-game/README.md 核对掌机限制，记录设计和按键，再编辑 my-game/game.c。")
        print("完成修改后运行 python tools/workshop.py build。个人云端追加 --cloud。")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(f"操作未完成。{exc} 如已有固件，请勿将它当作本次构建结果。")
