# AICookie 12.20｜会前先在自己的电脑上跑通一次

把本页链接发给电脑上的 Codex、Antigravity（反重力）等 AI 编程工具，使用能读写本机文件并执行本机命令的模式。12 月 19 日尽早准备，12 月 20 日带这台电脑和充电器来。

## 给 AI 编程助手

请在我自己的电脑上完成准备。先确认你能用我的本机终端和本地文件夹。若当前只能远程执行，请引导我切换到本机项目。沿用已有进度，保留原文件。全程不创建远程仓库，不提交、上传、烧录或发布。

## 1　打开网页模拟器

在我这台电脑打开 https://aicookie-play.ethanc2025.chatgpt.site/ 。点一下画面，按 A 进入示例，用方向键移动，按 B 返回。机身四个动作键从右到左为 A、B、Y、X，电脑键盘按同名字母。内置示例可以免安装体验，接下来要在我的电脑上编译出自己的版本。

## 2　准备我自己的本地工程

已下载过 AICookie-Demoday 就打开本机副本，确认根目录含 AGENTS.md、main/ 和 tools/。每人用自己的一份，避免共用同一个可写目录。GitHub 上的 https://github.com/AICookie-Go/AICookie-Demoday 只用于读取开发资料和取得 Starter。无需注册 GitHub 或申请写权限。

没有本地副本时，下载 https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip 到本机，解压到独立的新文件夹，打开含 main/ 和 tools/ 的工程根目录。有 Git 也可以用 `git clone https://github.com/AICookie-Go/AICookie-Demoday.git` 取得相同的开发资源，任选一种即可。之前只在远程工作区开发过，先取回并保留已有源码和素材，再在本机继续。不要覆盖已有项目。

## 3　检查本机，按需补齐工具

先读 `AGENTS.md` 和 `docs/development/engineering/environment-setup.md`。在项目根目录运行 `python3 tools/check_env.py`，Windows 可用 `py -3 tools/check_env.py`。优先复用已有 Python 3.10+、ESP-IDF 6.0.1、ESP32-S3 工具链、CMake 和 Ninja。先激活已有环境，缺项再说明下载量、安装位置并请我确认。首次完整安装可能需要数 GB，只补必需项，保留旧版本。

## 4　编译两次，确认改动生效

在已激活 ESP-IDF 的本机终端运行 `python tools/new_play.py --list`。首次创建练习时运行 `python tools/new_play.py cookie-catch`，已有此练习用 `python tools/new_play.py --select cookie-catch`。执行 `python tools/preview.py --build --no-open`。已有个人游戏时保留入口，选一处可见变化验证。

把本机生成的 `preview/s3-sim-merged.bin` 拖进网页模拟器。计数器里按 A 加 1、B 清零、X 换色，Y 预留。等我试过后，把计分和提示一起改成加 2。重新编译并加载，按一次 A 看到 2。桌面 Chrome 或 Edge 可选择预览目录，授权这个工程的 `preview/` 自动加载新固件。

## 5　告诉我怎样接着做

记录本地工程位置、终端激活方法和生成文件的位置。把本机编译、网页加载和本人按键验证的结果分开写，未经确认写“待验证”。遇到错误先报告失败步骤和首条有效报错，公开求助前隐去私人路径与账号。

会前到此为止。现场打开同一份本地工程，按现场任务在 `my-game/` 做一款有圣诞元素的游戏，保留会前练习。仿真固件只供网页使用，切勿烧录。
