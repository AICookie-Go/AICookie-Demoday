# AICookie 首次创作指南

供尚未准备好工程的编程助手使用。先看作者选定的目录及项目子目录。如果已有工程或解压好的离线包，直接进入其中，按本地 README.md 和 AGENTS.md 继续。已有作品优先保留，避免重新下载。

## 已经知道要做什么

用户若只想试玩现成示例、诊断环境或预览已有 BIN，就沿用该任务。已有工程按本地 README 的入口表选一行，跳过新建作品。目标仅为固件时，从该行直接进入环境、构建或预览，不运行源码试玩检查。仅预览固件时不要求取得作品源码或安装 ESP-IDF。一次任务结束后不主动进入下一阶段。

## 先听创意

用户没有说明想做什么时，只问“你想用 AICookie 做个什么游戏或小工具？”然后等回答。暂不下载或创建文件。已有需求就沿用原话、交互和限制，关键目标不清时才追问。用户只想讨论时先讨论。

## 取得一次工程

1. 没有工程时，由助手在作者的工作目录运行 `git clone https://github.com/AICookie-Go/AICookie-Demoday.git`。没有 Git 可用[源码 ZIP](https://github.com/AICookie-Go/AICookie-Demoday/archive/refs/heads/main.zip)。使用新的子目录，不覆盖同名文件或已有工程。网络不通就优先用作者提供的可信离线包。
2. 确认根目录含 `workbuddy.py`、`AGENTS.md` 和 `tools/creator.py`。记录实际提交号或 ZIP 摘要。遇到旧版或仅有个人源码，先保留原件，按匹配版本在旁边准备工程。
3. 进入本地工程，明确读取 README.md 入口表和 AGENTS.md。按本地版本操作。首次源码试玩按 [环境技能](../skills/play-setup/SKILL.md)检查并复用 Python 3.9+、C11 编译器和浏览器。无 Python 也可以从 `bash tools/setup-host.sh` 或 Windows 的 `powershell -NoProfile -File .\tools\setup-host.ps1` 开始。缺项时由助手按[环境教程](../docs/development/engineering/host-setup.md)说明影响、按授权安装、复验并继续创作。普通试玩无需登录、绑定设备、全局安装技能或配置 ESP-IDF。

## 交给本地工程

新作按本地规则完成一版可操作的作品。打开原工作台，验证一次输入和反馈，告诉作者源码在哪、怎么玩、哪些未验证。不能操作浏览器时给出实际启动地址，标明交互待验。默认不上传、不发布、不操作设备。

下一次直接打开同一工程，说“继续改……”或“再做一个……”。无需重复本指南。
