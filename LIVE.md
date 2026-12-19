# 现场任务｜在自己的电脑上做一款圣诞掌机游戏

1. 在 Codex、Antigravity（反重力）等 AI 编程工具中打开自己会前准备好的本地工程。使用能编辑本机文件、运行本机命令的模式。
2. 新建本地任务，发[现场链接](https://aicookie-play.ethanc2025.chatgpt.site/live/)和一句想法。AI 会先读掌机开发资料，再在你的电脑上创建或续用 `my-game/`。没想法也可以请它带你构思。
3. 把本机生成的 `my-game/preview/s3-sim-merged.bin` 拖进[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)。11:30 请朋友玩完一局并重开。

每人一份独立的本地工程。大家的文件夹即使同名也各自保存，不用注册 GitHub、建分支或提交作品。

## 目标与工作位置

在我的电脑上完成「AICookie 圣诞游戏开发」任务。只使用本机项目和本机终端。GitHub 上的 https://github.com/AICookie-Go/AICookie-Demoday 提供硬件约束、驱动、环境说明和模板，按只读资料使用。在本地用 Starter 写 C 游戏、编译 ESP32-S3 固件。网页仅负责模拟掌机。请直接执行，不另做网页游戏，不创建远程项目、不提交或上传。

## 读仓库，确认掌机能做什么

打开会前准备好的 AICookie-Demoday 本地副本，解压版也可以。每人只用自己的独立工程，不在共享文件夹中切换入口或编译。先读 `AGENTS.md`、`docs/development/ai-guide.md`。Git 工程先看 `git status --short --branch`，ZIP 工程核对文件，保留作者修改和会前练习。读 `docs/hardware-design/AI_HARDWARE_DEVELOPMENT_GUIDE.md`、同目录的 `specifications.md` 和 `按键映射表.md`。核对 `templates/minimal-play/play_main.c`、`main/board_port.h`、`main/board_pins.h`、`components/input_abstraction/include/input_types.h`。

## 创建自己的本地项目

先看本地 `tools/workshop.py` 是否存在并含 `check_starter`。缺失或版本较早时，对照官方仓库或 https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip 中的同名脚本，保留本地修改，只补齐必要工具。在本机工程根目录运行 `python tools/workshop.py init`，告知我实际创建的 `my-game/` 路径。保留会前练习。已有同一作品就接着做。目录内有其他作品或归属不清时，先停下核对，不能覆盖或重置。

## 确定想玩的那一局

我已给想法就直接提炼成一句规则。没想好时只问我「你想让朋友拼手速、靠记忆，还是动脑解谜？」给三个能在掌机上做的小点子，等我选择，也可自由命题。每人独立制作，有圣诞元素、属于游戏即可。

## 把硬件限制变成玩法

动笔写游戏前，先把三条设计写进 `my-game/README.md`，并简短告诉我。① 320×240 横屏上主画面和提示怎么摆。② 只用方向键及右起 A、B、Y、X 中需要的键，写清每个键的动作，保留电源与两侧键。③ 对照 `sdkconfig.defaults`、`partitions.csv` 和当前接口选素材、字体及替代方案。无触摸，先做离线玩法，别依赖未接通的声音或体感。例如把“摇掌机让雪落下”改成“左右键晃树，A 接住礼物”。说明后直接继续。

## 写代码并完成一局

编辑 `my-game/game.c`，素材放 `my-game/assets/`，需要时从 game.c 引入转换好的资源头。沿用 C、LVGL 8.4、板级初始化和输入队列，重做游戏画面。用 `on_key` 处理逻辑键，单次动作只响应 PRESS。保留 SDK 的显示颜色和引脚配置。目标清楚，能开始，操作有反馈，有得分或胜负，结束后能再来一局。

## 在我的电脑上编译并试玩

在已激活本机环境的工程根目录运行 `python tools/workshop.py build`。核对构建与兼容性检查结果，解决代码问题后重新编译。只交付本次成功的 `my-game/preview/s3-sim-merged.bin`。在我的电脑打开 https://aicookie-play.ethanc2025.chatgpt.site/ ，把文件拖进去，或在桌面 Chrome、Edge 授权监听 `my-game/preview/`。告诉我如何开始、操作和重开。仿真固件禁止烧录。

## 根据试玩修改

等我试玩，根据反馈改一处，重新编译并确认变化。把规则、操作和测试记录留在作品 README，录屏存入 `my-game/demo/`。编译、模拟器试玩、真机验证分别报告，未做的写“待验证”。已准备好的工程直接开工。只有缺少本机工程或编译工具时，先保留进度，按 https://aicookie-play.ethanc2025.chatgpt.site/guide/ 处理后回来继续。
