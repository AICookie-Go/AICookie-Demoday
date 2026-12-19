# 现场任务｜做一款能玩完的圣诞掌机游戏

用 **Codex、Antigravity（反重力）等能编辑工程和执行终端命令的编程工具**打开会前用过的 AICookie-Demoday，个人云端请回到原工作区。新建一条开发任务，粘贴[现场链接](https://aicookie-play.ethanc2025.chatgpt.site/live/)和一句游戏想法。还没想好也能开始。

**11:30 展示**　打开网页模拟器，让另一人玩完并重开一局。保存整个 my-game/，后续开发仍需原活动仓库和 SDK。

## 开发目标

请执行「AICookie 圣诞游戏开发」。在我已打开的活动仓库 https://github.com/AICookie-Go/AICookie-Demoday 或其 Starter 解压目录内建一个可继续开发的作品，写 C 代码，编译出能拖入网页模拟器的 ESP32-S3 固件。网页只负责模拟掌机，禁止另起 HTML、Python 或桌面游戏。沿用会前工作区，不重复配置环境。

## 读仓库，建立作品

先读 `AGENTS.md`、`docs/development/ai-guide.md`。Git 工程先看 `git status --short --branch`，ZIP 工程核对文件，保留作者修改和会前练习。读 `docs/hardware-design/AI_HARDWARE_DEVELOPMENT_GUIDE.md`、同目录的 `specifications.md` 和 `按键映射表.md`。核对 `templates/minimal-play/play_main.c`、`main/board_port.h`、`main/board_pins.h`、`components/input_abstraction/include/input_types.h`。在此仓库根目录运行 `python tools/workshop.py init` 创建或续用 `my-game/`，告知我位置。其他目录已有作品时保留原件，先问我是否沿用。

## 兼容会前旧版

仅当缺少脚本时，从 https://raw.githubusercontent.com/AICookie-Go/AICookie-Demoday/main/tools/workshop.py 取回并核对 `tools/workshop.py`。也可从 https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip 仅取缺失脚本，在临时目录对照新版硬件指南。不要整包覆盖旧工程。旧版若只有 INPUT_KEY_AUX 和 INPUT_KEY_AUX2，分别代表 X 和 Y，界面仍显示 X 和 Y。其他接口有差异时，按当前代码支持的能力设计。

## 确定想玩的那一局

我已给想法就直接提炼成一句规则。没想好时只问我「你想让朋友拼手速、靠记忆，还是动脑解谜？」给三个能在掌机上做的小点子，等我选择，也可自由命题。每人独立制作，有圣诞元素、属于游戏即可。

## 把硬件限制变成玩法

动笔写游戏前，先把三条设计写进 `my-game/README.md`，并简短告诉我。① 320×240 横屏上主画面和提示怎么摆。② 只用方向键及右起 A、B、Y、X 中需要的键，写清每个键的动作，保留电源与两侧键。③ 对照 `sdkconfig.defaults`、`partitions.csv` 和当前接口选素材、字体及替代方案。无触摸，先做离线玩法，别依赖未接通的声音或体感。例如把“摇掌机让雪落下”改成“左右键晃树，A 接住礼物”。说明后直接继续。

## 写代码并完成一局

编辑 `my-game/game.c`，素材放 `my-game/assets/`，需要时从 game.c 引入转换好的资源头。沿用 C、LVGL 8.4、板级初始化和输入队列，重做游戏画面。用 `on_key` 处理逻辑键，单次动作只响应 PRESS。保留 SDK 的显示颜色和引脚配置。目标清楚，能开始，操作有反馈，有得分或胜负，结束后能再来一局。

## 编译交给我试玩

只走会前已选的路径。本机运行 `python tools/workshop.py build`，个人云端运行 `python tools/workshop.py build --cloud`。修复编译错误。成功后给出 `my-game/preview/s3-sim-merged.bin` 的实际位置或可取回的文件。让我在自己电脑打开 https://aicookie-play.ethanc2025.chatgpt.site/ 并拖入，云端先下载。本机也可授权监听 `my-game/preview/`。告诉我怎样开始、操作和重开。

## 按反馈改一处

等我试玩，保留上一版，按反馈改一处、重新编译，告诉我能看到什么变化。请我把 10–30 秒录屏放入 `my-game/demo/`。在 README.md 记录操作、修改、展示语和实际结果。编译、模拟器试玩、真机分别记录，未经验证保持待办。不要推送、公开个人文件或烧录。只有工程或工具确实缺失时才回到 https://aicookie-play.ethanc2025.chatgpt.site/guide/ ，解决后继续本项目。
