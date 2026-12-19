# AICookie · 12.20 圣诞游戏共创指南

每人独立做一款带圣诞元素的游戏。题材、画风和玩法由你决定。带上电脑和充电器，请提前跑通一次自己的作品。

## 给 AI 编程助手

请带我做一款有圣诞元素的游戏。先检查已有进度，每次只提示一个需要我操作的步骤。无需指定 AI 工具、注册社区或连接掌机。未经我同意，不要安装软件、开通付费资源、上传源码、提交到公开仓库或烧录。

## 1　先在我的电脑上试玩

请打开并保留 https://aicookie-play.ethanc2025.chatgpt.site/ 。如果你只能操作云端，把网址发给我。点一下游戏画面，按 X 进入示例，方向键移动，Z 返回。只想试玩可以到这里，免装开发工具。

## 2　决定在哪里编译

优先复用我已有的可用环境。我已选过就不要重复询问。没有现成环境时，先说清两条路的成本，让我选一条。请勿两边都装。

本机适合频繁修改，可在编译后自动刷新。首次完整安装可能下载数 GB，先检查缺什么。个人云端可用我自己的云工作区，或用 GitHub Codespaces，需要账号和可用额度。首次准备镜像和依赖需要时间，之后要把成品下载回来。本地 AI 工具未必自带云端终端。

## 3　只执行选中的一条

【本机】先用已有工程。确需新工程才执行 `git clone https://github.com/AICookie-Go/AICookie-Demoday.git` 并进入项目根目录，或解压 https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip 到新目录。用已有 Python 3 运行 `python3 tools/check_env.py`，Windows 可用 `py -3 tools/check_env.py`。按仓库的 docs/development/engineering/environment-setup.md 核对 ESP-IDF 6.0.1、ESP32-S3 工具链、Python 3.10+、CMake 和 Ninja。缺什么先告诉我，确认后才补装。

激活后先执行 `python tools/new_play.py --list`。已有作品就保留并继续。新建计数模板用 `python tools/new_play.py cookie-catch`，切回已有同名模板用 `python tools/new_play.py --select cookie-catch`。编译运行 `python tools/preview.py --build --no-open`。

【个人云端】在我自己的兼容云工作区打开活动仓库。需要新建时可打开 https://codespaces.new/AICookie-Go/AICookie-Demoday ，由我登录并确认额度与创建。首次等待自动构建结束。若未自动执行或保存了新修改，在已加载项目开发容器的云端终端运行 `bash tools/cloud.sh`。如果你无法直接编辑云端文件，请给我完整的 C 源码，由我粘贴到 main/plays/cookie-catch.c 保存后再编译。成功后从云端文件树下载 preview/s3-sim-merged.bin 到我的电脑。结束时保存源码并停止不用的工作区。

## 4　验证自己的版本

把新生成的 s3-sim-merged.bin 拖进模拟器，或点「选择文件」。计数模板会显示 PLAY // cookie-catch，按 X 加 1，Z 清零。把计分和按键提示都改为加 2，重新编译并加载，按一次 X 核对。已有个人作品则验证自己指定的一处变化。失败时说明首条有效报错和下一步。仅看见内置示例不能算编译成功。

本机可用桌面 Chrome 或 Edge 点「选择预览目录」，只授权此工程的 preview 文件夹。个人云端每次重新下载并拖入。所有仿真镜像仅供网页使用，切勿刷入掌机。

## 5　做自己的圣诞游戏

请先问我「你想做什么样的圣诞游戏？」。在 320×240 横屏里实现这份创意，保留模板硬件初始化和按键逻辑。先让一局游戏能开始、能结束、能重开。请旁边的人玩一局，记下他最想再来一次的瞬间。展示前保存源码、仿真固件和 10–30 秒录屏。
