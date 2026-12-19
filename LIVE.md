# 现场任务｜做一款能玩完的圣诞掌机游戏

用 **Codex、Antigravity（反重力）等能编辑工程和执行终端命令的编程工具**打开会前用过的 AICookie-Demoday，个人云端请回到原工作区。新建一条开发任务，粘贴[现场链接](https://aicookie-play.ethanc2025.chatgpt.site/live/)和一句游戏想法。还没想好也能开始。

**11:30 展示**　打开网页模拟器，让另一人玩完并重开一局。保留自己的作品文件，后续编译继续使用活动工程和 SDK。

**保存位置自选。** 可以放在当前工程的 `my-game/`，也可以用自己的本地文件夹、云端工作区或个人 GitHub 仓库（公开、私有均可）。参加活动无需注册 GitHub、公开源码或向活动仓库提交作品。

## 开发目标

请执行「AICookie 圣诞游戏开发」。基于活动仓库 https://github.com/AICookie-Go/AICookie-Demoday 或它的 Starter 解压版开发游戏，写 C 代码，编译出能拖入网页模拟器的 ESP32-S3 固件。网页只负责模拟掌机，禁止另起 HTML、Python 或桌面游戏。沿用会前工作区，不重复配置环境。

## 读活动仓库和硬件说明

先读 `AGENTS.md`、`docs/development/ai-guide.md`。Git 工程先看 `git status --short --branch`，ZIP 工程核对文件，保留作者修改和会前练习。读 `docs/hardware-design/AI_HARDWARE_DEVELOPMENT_GUIDE.md`、同目录的 `specifications.md` 和 `按键映射表.md`。核对 `templates/minimal-play/play_main.c`、`main/board_port.h`、`main/board_pins.h`、`components/input_abstraction/include/input_types.h`。

## 按我的选择保存作品

优先沿用我的已有项目或指定位置，可以用本地文件夹、个人云端工作区或个人 GitHub 仓库（公开、私有均可）。不要求注册 GitHub 或向活动仓库提交。没有指定位置的新作品，在活动工程根目录运行 `python tools/workshop.py init`，默认使用 `my-game/`。下文的 my-game/ 都是默认路径示例。自选位置时，有作品就原地继续，空目录就从最小模板创建 game.c 和作品说明，告知我实际路径，不要另建一份、搬动或覆盖已有作品。

## 兼容会前旧版

仅当使用默认目录且缺少脚本时，从 https://raw.githubusercontent.com/AICookie-Go/AICookie-Demoday/main/tools/workshop.py 取回并核对 `tools/workshop.py`。也可从 https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip 仅取缺失脚本，在临时目录对照新版硬件指南。不要整包覆盖旧工程。旧版若只有 INPUT_KEY_AUX 和 INPUT_KEY_AUX2，分别代表 X 和 Y，界面仍显示 X 和 Y。其他接口有差异时，按当前代码支持的能力设计。

## 确定想玩的那一局

我已给想法就直接提炼成一句规则。没想好时只问我「你想让朋友拼手速、靠记忆，还是动脑解谜？」给三个能在掌机上做的小点子，等我选择，也可自由命题。每人独立制作，有圣诞元素、属于游戏即可。

## 把硬件限制变成玩法

动笔写游戏前，先把三条设计写进 `my-game/README.md`，并简短告诉我。① 320×240 横屏上主画面和提示怎么摆。② 只用方向键及右起 A、B、Y、X 中需要的键，写清每个键的动作，保留电源与两侧键。③ 对照 `sdkconfig.defaults`、`partitions.csv` 和当前接口选素材、字体及替代方案。无触摸，先做离线玩法，别依赖未接通的声音或体感。例如把“摇掌机让雪落下”改成“左右键晃树，A 接住礼物”。说明后直接继续。

## 写代码并完成一局

编辑作品源文件（默认 `my-game/game.c`），素材放作品的 assets/ 下，需要时从 game.c 引入转换好的资源头。沿用 C、LVGL 8.4、板级初始化和输入队列，重做游戏画面。用 `on_key` 处理逻辑键，单次动作只响应 PRESS。保留 SDK 的显示颜色和引脚配置。目标清楚，能开始，操作有反馈，有得分或胜负，结束后能再来一局。

## 自选目录如何编译

沿用已有的 Starter 编译入口。若源码独立存放，使用编译环境能访问的工作副本。在活动工程的 `main/plays/` 用未占用的文件名（如 solo-game.c）新建入口，通过相对路径 #include 实际游戏源文件，再运行 `python tools/new_play.py --select solo-game`。自选入口用 `python tools/preview.py --build --no-open` 或个人云端的 `bash tools/cloud.sh`，取活动工程的 `preview/s3-sim-merged.bin`。跳过会切回默认作品的 workshop.py 命令。

## 交给我试玩

默认目录才用 `python tools/workshop.py build`（本机）或 `python tools/workshop.py build --cloud`（个人云端），输出为 `my-game/preview/s3-sim-merged.bin`。自选目录按上一节编译。只走已选的一条路径，修复编译错误。成功后告诉我源码和最新固件实际位置，云端给出下载方式。让我在自己电脑打开 https://aicookie-play.ethanc2025.chatgpt.site/ 并拖入固件。本机也可授权监听实际输出目录。告诉我怎样开始、操作和重开。

## 按反馈改一处

等我试玩，保留上一版，按反馈改一处、重新编译，告诉我能看到什么变化。请我把 10–30 秒录屏存到自己选的位置。在 README.md 记录操作、修改、展示语和实际结果。编译、模拟器试玩、真机分别记录，未经验证保持待办。只有在我明确要求时才向我指定的个人仓库推送。不要擅自上传、公开或烧录。只有工程或工具确实缺失时才回到 https://aicookie-play.ethanc2025.chatgpt.site/guide/ ，解决后继续本项目。
