# AICookie 12.20｜会前准备指南

请在 12 月 19 日尽早把这个链接发给你的 AI 编程助手。今天先在自己电脑上玩到自己编译的版本，明天带电脑和充电器来做游戏。每人独立创作，只要求是游戏、有圣诞元素，玩法自由。

## 给 AI 编程助手

请按这份指南直接带我完成会前准备。你来判断并选择本机或我的个人云端，只配置一处。已有进度就接着做，每次只提示一个需要我操作的步骤。安装前说明缺项、位置和大致下载量，由我确认。使用付费资源、上传个人源码前也要先问我。无需注册社区、公开提交或烧录掌机。

## 1　打开模拟器

在我自己的电脑上打开 https://aicookie-play.ethanc2025.chatgpt.site/ 。如果你只能操作云端，就把网址发给我。正面四个动作键从右到左为 A、B、Y、X，电脑键盘按同名字母。点一下画面，按 A 进入示例，方向键移动，按 B 返回。Enter 和 Esc 也可代替 A 和 B。内置示例免安装，只用于检查按键。

## 2　替我选好编译环境

先检查你实际能用的终端、文件读写和已有工具。优先复用能编译的工程。两边都能用时，优先本机，方便自动刷新。没有现成环境时，如果我的个人云端能装依赖、运行构建、保存项目和下载固件，就优先选云端，避免本机大下载。只有本机终端时就选本机。不能操作任何终端时，请告诉我怎样换到能执行命令的窗口。

简短说明选了哪里、为什么。不要让我自己比较技术方案，也不要在两边重复安装。只检查你能访问的环境，别把云端终端当成我的电脑。

## 3　只在选定的位置编译

先打开已有活动工程。需要新工程时使用 `git clone https://github.com/AICookie-Go/AICookie-Demoday.git`，进入项目根目录。Git 不可用可解压 https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip 到新目录。先读 AGENTS.md 和 docs/development/engineering/environment-setup.md，保留已有作品。

【本机】用已有 Python 3 运行 `python3 tools/check_env.py`，Windows 可用 `py -3 tools/check_env.py`。复用已有 ESP-IDF 6.0.1、ESP32-S3 工具链、Python 3.10+、CMake 和 Ninja。全新安装可能下载数 GB，确认后只补缺项。

激活后运行 `python tools/new_play.py --list`。新建计数模板用 `python tools/new_play.py cookie-catch`。仅需切回已有模板时用 `python tools/new_play.py --select cookie-catch`。执行 `python tools/preview.py --build --no-open`。

【个人云端】已有可用环境就复用。其他云平台由参与者和自己的 AI 按平台要求自行配置。环境就绪后，在已激活 ESP-IDF 的云端工程根目录运行 `bash tools/cloud.sh`。将生成的 `preview/s3-sim-merged.bin` 下载到自己电脑。该命令只编译，不负责安装 SDK。

【Codex 云端范例】仅在需要新建环境时使用。打开 Codex 网页或桌面端，在新任务中选「云端 → 选择环境 → 创建环境」，按提示连接 GitHub，选择 AICookie-Go/AICookie-Demoday。开始设置后，把下一段发给 Codex。检查结果和使用额度，验证通过后把环境设为仅自己使用并发布。已有环境可直接继续原任务。

请在我的个人 Codex 云端为 https://github.com/AICookie-Go/AICookie-Demoday 配置可复用的 Linux 编译环境。只在云端操作。先检查现有工具，缺项经我确认后准备 Python 3.10+、CMake、Ninja、ESP-IDF v6.0.1 和 ESP32-S3 工具链。只安装 esp32s3 目标，按工程配置获取 LVGL 8.4.0。在同一终端激活 SDK，再回工程根目录运行 `bash tools/cloud.sh`。记录可复用的安装与激活步骤。成功后给我可下载的 `preview/s3-sim-merged.bin`，失败时告诉我首条有效报错。保留已有作品，不要推送或烧录。

## 4　亲手验证两次

把刚生成的 s3-sim-merged.bin 拖进电脑浏览器里的模拟器，或点「选择文件」。看到 PLAY // cookie-catch 后，按 A 加 1，按 B 清零，按 X 换色。Y 留给自定义玩法。请等我确认第一版，再把计分和提示一起改为加 2。重新编译、加载后按一次 A，看到 2 就准备好了。已有个人游戏可改一处看得见的内容验证，不要覆盖作品。

本机可在桌面 Chrome 或 Edge 点「选择预览目录」，只授权工程的 preview 文件夹。云端每次修改后重新编译、下载并拖入。保存源码与最新固件，明天继续用同一个工程。仿真固件只用于网页，切勿刷入掌机。

## 5　完成后告诉我结果

分别说清编译、网页加载和本人按键验证的结果，不能确认的就写「待验证」。卡住时整理电脑系统、AI 工具、运行位置、失败步骤和首条有效报错，隐去账号、密钥和私人路径，方便发到活动群求助。

会前准备到这里即可。12 月 20 日现场，每人做一款带圣诞元素的游戏。先让一局能开始、结束、重开，再请旁边的人试玩。
