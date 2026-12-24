---
name: play-setup
description: 核实 AICookie 本地源码试玩、LVGL 练习构建或 M1 固件开发所需的环境，优先复用已有安装。
---

# 检查开发环境

按[工程规则](../../AGENTS.md)先确定目标，检查当前工作空间与本机终端。只准备本次所需的工具，保留已有安装、其他版本和全局配置。

| 目标 | 需要什么 | 怎样确认 |
|---|---|---|
| 创作和源码试玩 | Python 3.9+、本机 C 编译器、现代浏览器 | 按[本机指南](../../WORKBUDDY.md)启动可信的 C 文件，核对首屏和按键 |
| 根目录 LVGL 练习 | Bash、ESP-IDF 6.0.1、ESP32-S3 Xtensa 工具链 | 按[环境说明](../../docs/development/engineering/environment-setup.md)激活匹配终端，执行 `bash tools/build_all.sh` |
| 正式 M1 工程 | 与目标板和工程版本匹配的 SDK、编译器与配套工具 | 对照 [M1 工程指南](../../tools/m1_play/README.md)核对环境，不用练习固件代替 |

## 源码试玩排查

- 从仓库根目录运行 `python3 tools/creator.py doctor`，核对工具和缺项。
- Mac、Linux 先检查 `python3 --version` 与 `cc --version`。Windows 可用 `py -3 --version` 与 `gcc --version`。
- 启动脚本优先使用 `CC` 指定的编译器或 `cc`，再查找 `clang`、`gcc`。需要切换时只调整当前会话。
- 端口占用时使用 `--port 0`，记录新地址。没有浏览器访问能力时，提供启动结果并标明交互未验证。
- 仅进行源码试玩时无需 ESP-IDF、USB 或设备。若需要下载或安装工具，先说明用途、范围和缺项，按作者授权执行。不要索取凭据、设备备份或私有 SDK 文件。

按实际结果报告可用条件、阻塞原因及下一步。排障结束回到原任务。新建或大改用 [m1-create](../m1-create/SKILL.md)，正式构建按 [play-build](../play-build/SKILL.md)。
