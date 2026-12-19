# AICookie 12.20｜会前先在自己的电脑上跑通一次

用电脑上的 Codex、Antigravity（反重力）等 AI 编程工具，选择可以编辑本机文件、执行本机命令的模式，把本页链接发给它。12 月 19 日尽早准备，12 月 20 日带这台电脑和充电器来。

## 给 AI 编程助手

请在我的电脑上直接完成会前准备，自动取得官方资源、编译并打开试玩页。我只需要亲手试一下按键。不要要求我手动处理工程和构建产物，不要创建远程仓库、上传或烧录。

## 1　沿用本机工程

检查当前终端能否在我的电脑上执行，只有远程执行能力时请引导我打开本机项目。优先复用已有 AICookie-Demoday，保留源码和修改。没有副本就由你在个人工作目录执行 `git clone --depth 1 https://github.com/AICookie-Go/AICookie-Demoday.git`。若 Git 不可用，由你取得 https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip 并安全解压到新的本地目录。每人一份独立工程，GitHub 只提供开发资料和模板。

若已有副本缺少 `tools/live_preview.py` 或旧脚本没有 `--play`，先核对最新版。保留已有修改，补齐 `tools/live_preview.py`、`tools/preview.py` 和 `tools/workshop.py`，不覆盖作品。

## 2　检查已有工具

先读 `AGENTS.md` 和 `docs/development/engineering/environment-setup.md`。在工程根目录运行 `python3 tools/check_env.py`，Windows 可用 `py -3 tools/check_env.py`。优先复用已有 Python 3.10+、ESP-IDF 6.0.1、ESP32-S3 工具链、CMake 和 Ninja。缺项时先告知安装位置和预计下载量，经我确认后再补装。全新环境可能需要数 GB，保留其他版本。

## 3　编译并自动打开

在激活的本机终端运行 `python tools/new_play.py --list`。已有自己的游戏就保留原件并按其入口验证。首次创建练习运行 `python tools/new_play.py cookie-catch`，已有同名练习运行 `python tools/new_play.py --select cookie-catch`。再运行 `python tools/preview.py --build --play`。首次自动获取约 3.5 MB 预览资源。若浏览器没有弹出，请提供命令打印的本机链接。不要以公共示例页代替本机构建结果。

## 4　试两次按键

引导我在计数练习中按 A 加 1，按 B 清零。X 换色，Y 预留。听我确认后把计分和提示都改为加 2，重新运行同一条编译命令，保持原页面打开。按一次 A 看到 2 即可。实际结果分开记录，未看到的写待验证。正面四键从右到左为 A、B、Y、X，键盘同名。

保存工程位置和激活方式。现场直接做自己的圣诞游戏，已有练习不重做。卡住时保留进度并给我首条有效错误。仿真产物不要烧录。
