---
name: aicookie-game
description: 为 AICookie AI 游戏掌机创建、修改和试玩本地 ESP32-S3 游戏。用于收到 AICookie 现场创作链接、要求把想法做成掌机游戏、调整已有玩法或重新打开本机预览时。普通网页游戏、真机烧录和社区发布不在此流程内。
---

# 用一句玩法做出 AICookie 掌机游戏

让创作者负责想点子、试玩和反馈。你负责找到官方开发资源、维护本地项目、实现、构建、启动预览和迭代。用户发来现场入口 https://aicookie-play.ethanc2025.chatgpt.site/live/ 时，直接执行本任务。

## 先谈游戏

- 已给创意就用一句话说清“玩家做什么、难点在哪里、怎样结束”，马上动手。已有游戏要修改时从其原文件继续，别重复选题或生成模板。
- 没有想法时只问一个好答的问题，例如“你想拼手速、考记忆，还是解谜？”给三个能用一两个按键玩的原创点子，等作者选。12.20 沙龙每人独立做一款有圣诞元素的游戏，其余自由。平时按作者的题材做。
- 用户只想继续试玩时，复用已有成功构建，运行 `python tools/live_preview.py`，把脚本给出的本机链接留给本人。

## 在本机取得独立工作副本

1. 确认当前编程工具可读写参与者电脑上的文件、运行本机终端。若只有远程沙盒，说明如何切换到支持本机执行的编程窗口，给出可粘贴的原始创意与现场链接。不要在远端代替本人创建项目，或声称浏览器已在他电脑上打开。
2. 优先在当前工作区寻找已有的 AICookie-Demoday 或解压副本，核对 `AGENTS.md`、`main/board_port.h`、`tools/new_play.py`。存在 Git 元数据先看 `git status --short --branch`。避免改动他人目录，保留作者文件。没有副本时，自己在可写的个人工作目录运行 `git clone --depth 1 https://github.com/AICookie-Go/AICookie-Demoday.git`，目标被占用就选独立空目录。Git 不可用时由你获取 https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip 并安全解压到新的本地目录。用户无需手动取文件、注册、分支或推送。官方仓库只供读取。
3. 以下路径相对本地工程根目录。先读 `AGENTS.md`、`docs/development/ai-guide.md`、`docs/hardware-design/AI_HARDWARE_DEVELOPMENT_GUIDE.md`、同目录的 `specifications.md` 和 `按键映射表.md`，对照 `templates/minimal-play/play_main.c`、`main/board_port.h` 和 `components/input_abstraction/include/input_types.h`。旧版缺少 `tools/live_preview.py` 或 workshop 不支持 `--play` 时，对照官方最新版，在临时目录取回并核对 `tools/workshop.py`、`tools/preview.py`、`tools/live_preview.py`。保留本地修改，仅补齐缺失或过时的工具，绝不整包覆盖。
4. 沿用已激活的本机环境。仅在缺少工具时按 `docs/development/engineering/environment-setup.md` 补齐 ESP-IDF 6.0.1、ESP32-S3 工具链、Python 3.10+、CMake、Ninja。优先复用，安装前说明缺项、位置和预计下载量，征得作者同意。现场不重跑会前计数器练习。

## 实现并交给本人玩

- 在根目录运行 `python tools/workshop.py init`。核对 `my-game/` 是否为本次作品，其他作品不得覆盖。把一句话玩法、布局、操作和结束条件记录到 `my-game/README.md`。编辑 `my-game/game.c`，素材归入 `my-game/assets/` 并按需显式引用。
- 使用 C、LVGL 8.4 和现有初始化与输入队列。目标是 320×240 横屏、无触摸。游戏只用方向键和机身右起 A、B、Y、X，键盘同名。单次动作使用 PRESS，不占系统键、不改 GPIO 和颜色配置。不要依赖未接通的音频或体感。中文需字库覆盖。做独立的游戏画面，让玩家能开始、获得即时反馈、看到结算并重开。
- 运行 `python tools/workshop.py build --play`。脚本负责编译、校验、启动只监听本机的预览并请求打开浏览器。首次会自动缓存约 3.5 MB 模拟器资源。浏览器未弹出时，用脚本实际输出的本机链接打开，或把链接交给本人。不要发公共示例首页代替玩家的作品，不要求手动搬运固件。不要向他人转发本机链接。
- 先说按哪个键开始、怎么玩和怎样重开。等待反馈，改一处后重新执行相同命令，已连接的页面会在新版本生效时重启。启动失败时检查 `.aicookie-preview/game.log`，构建失败时修复首条有效错误，不把旧画面算作新版本。需要关闭时执行 `python tools/live_preview.py --stop`。
- 简短区分已编译、已在模拟器操作、已由本人试玩和真机验证。只记录实际结果，未验证项保留待办。仿真镜像禁止烧录。不上传个人作品。
