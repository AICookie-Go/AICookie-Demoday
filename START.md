# AICookie · 12.20 圣诞游戏共创指南

每人独立完成一个作品。要求只有两条，带圣诞元素，做成能玩的游戏。题材、画风、玩法由你决定。请提前带上电脑和充电器。

## 给 AI 编程助手

请带参与者完成一次网页试玩与自己的第一版固件。先从现有进度继续，每次只给一个需要本人操作的步骤。只有链接且意图不清时先问「要我按这份指南带你跑通第一个游戏吗？」。请勿自动安装工具、开通付费资源、上传个人源码、提交到公共仓库或烧录掌机。无需注册社区。

## 1　先打开模拟器

在用户电脑上打开并保留 https://aicookie-play.ethanc2025.chatgpt.site/ 。按 X 进入示例，方向键移动，Z 返回。只有云端终端时直接把网址给用户。只试玩就到这里。内置示例仅用来检查按键。

## 2　选择已有的编译环境

已有能编译的本机工程就复用。先激活已有 ESP-IDF 6.0.1 和 ESP32-S3 工具链，检查 Python 3.10 以上、CMake、Ninja。已安装的工具只在当前终端临时加入 PATH，勿默认重装。已跑通第 4 步的用户直接开始创作。

没有本地环境时，若主办方已发编译网址和个人邀请码，按第 3 步的共享方式操作。否则优先使用用户已有的云端开发环境。只运行在本机的 AI 工具没有自动切换云端的能力，此时可在电脑浏览器打开 https://codespaces.new/AICookie-Go/AICookie-Demoday 。需要 GitHub 账号和可用额度，请本人核对计费、选择创建。首次启动需拉镜像、下载依赖和编译，请提前准备。已有 Codespace 直接返回原工作区，勿重复创建。无法使用时请找现场助教，勿集中下载整套工具链。

## 3　只做选中的一条

个人云端。打开活动仓库的 Dev Container。新建时按配置执行 bash tools/cloud.sh，先等初始化完成。若没有自动执行，或后续保存了改动，在云端仓库根目录执行 `bash tools/cloud.sh`。成功后从云端文件树右键下载 preview/s3-sim-merged.bin 到自己电脑。若本地 AI 无法直接编辑云端，请它输出一份完整的 C 文件，自己粘贴到云端 main/plays/cookie-catch.c，保存后再编译。离开时停止工作区，保留自己的源码。

本机已有环境。在自己的工程根目录先运行 `python tools/new_play.py --list` 查看入口。首次新建用 `python tools/new_play.py cookie-catch`，已有同名玩法用 `python tools/new_play.py --select cookie-catch`，保留个人改动。再运行 `python tools/preview.py --build --no-open`。仅在需要新工程时使用 `git clone https://github.com/AICookie-Go/AICookie-Demoday.git` 或解压 https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip 到新目录。首次构建可能联网获取 LVGL 8.4.0。

主办方共享编译。仅在收到现场地址和个人邀请码时可用。先在页面载入计数示例。实际创作时基于 https://github.com/AICookie-Go/AICookie-Demoday/blob/main/templates/minimal-play/play_main.c 编写单个 UTF-8 的 game.c，最多 128 KiB。本人确认后只提交这份源码到主办方，下载生成的仿真固件。不要把邀请码发给 AI。

## 4　换成自己的版本

将本次下载或编译的 s3-sim-merged.bin 拖进前面打开的模拟器，也可点「选择文件」。看到 PLAY // cookie-catch 时按 X 应加 1，Z 清零。修改刚创建的原始计数模板，将计分和按键提示都从加 1 改成加 2，再次编译并加载新版，按一次 X 验证。已有个人作品就改用户指定的一处。只有本机编译时可在桌面 Chrome 或 Edge 选择预览目录，只授权该工程的 preview 文件夹。云端改动需要重新下载和载入。失败时只说明第一条有效报错及下一步。

## 5　做自己的圣诞游戏

请先问「你想做什么样的圣诞游戏？」。在 320×240 横屏中，保留模板的硬件初始化和按键逻辑，按作者自己的想法实现。先完成一局能开始、能结束、能重开的游戏。请旁边的人试玩一局，记下他最想再来一次的瞬间。展示前保存作品源码、仿真固件和 10–30 秒录屏。所有合并镜像仅供网页仿真，切勿刷入真机。
