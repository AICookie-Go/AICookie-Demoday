# AICookie · 12.20 活动版 Starter

**[网页试玩](https://aicookie-play.ethanc2025.chatgpt.site/)　[共创指南](https://aicookie-play.ethanc2025.chatgpt.site/guide/)　[上游基线 38b6904](https://github.com/AICookie-Go/aicookie-starter-public/tree/38b6904f85a1be44fc63029299713ff6f5ee9722)**

先在电脑上点一下模拟器画面。回车或 X 进入 2048，方向键移动，Z 返回。只试玩无需安装。活动目标是在 60 分钟里做一款可以让别人独立开始、玩完和重开的小游戏。

## 把仓库交给 AI

把[共创指南链接](https://aicookie-play.ethanc2025.chatgpt.site/guide/)发给能操作本机工程的 AI 编程助手。若它只做摘要，补一句「按指南带我在本机跑通，先打开模拟器」。AI 已在仓库中时，可直接读 [START.md](START.md)，从未完成的步骤继续。

手动准备时，在新目录执行以下命令。已有工程请直接打开，Git 不可用时可解压[备用源码包](https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip)。

```sh
git clone https://github.com/AICookie-Go/AICookie-Demoday.git
cd AICookie-Demoday
```

## 用自己的工程替换示例

使用能打开本地项目并运行终端命令的任意 AI 编程工具。用本目录作为项目根目录。第一次构建请按[环境准备](docs/development/engineering/environment-setup.md)激活 ESP-IDF 6.0.1 和 ESP32-S3 工具链。首次编译可能需要联网取得 LVGL 8.4.0。仅有云端执行权限的 AI 请提供网址和本机命令。

```sh
python tools/new_play.py cookie-catch
python tools/preview.py --build
```

- 创建命令只运行一次。入口是 `main/plays/cookie-catch.c`。用 `python tools/new_play.py --list` 检查当前入口，用 `python tools/new_play.py --select cookie-catch` 切回现有玩法，`--reset` 切回默认示例。
- 编译成功后，浏览器打开在线模拟器。把 **`preview/s3-sim-merged.bin`** 拖进去，或在桌面 Chrome / Edge 点「选择预览目录」授权 **`preview`**。看到 **PLAY // cookie-catch** 后按 X 加一、Z 清零、C 换色。只看到内置游戏时，尚未载入你的工程。
- 试着把一次加 1 改成加 2。运行 `python tools/preview.py --build --no-open`。已授权的页面在文件内容变化后自动重启，手动模式重新拖入即可。编译失败保留上次的文件。只打开网页用 `python tools/preview.py`。
- macOS / Linux 使用 Bash，Windows 走已激活 ESP-IDF 的 Python，Windows 原生路径待 Windows 电脑验证。使用中文前请核对字体覆盖。

## 让同伴试玩

参考[最小模板](templates/minimal-play/README.md)。例如做《接住曲奇》，用左右键移动篮子，接住曲奇加分，碰到雪球扣心，三颗心用完显示得分，按 X 重来。换个人试一局，记录他第一次停下来的位置，再改一次。

## 范围与维护

- 本仓库独立维护，未启用上游的 GitHub 同步或自动构建工作流。活动版在公开基线之上增加网页入口、跨平台脚本、增量编译、失败保留和方向键边界保护。上游原版的预览文件在 `build-sim/s3-sim-merged.bin`。活动版另生成固定副本 `preview/s3-sim-merged.bin`。两个均为 **Starter 仿真合并镜像，禁止刷入或推送给 M1**。
- 页面默认使用 Starter 的 8 个玩法键。可另载入受支持的 M1 独立玩法作仿真。板型、背光、按键、Launcher、存档与分区都需要正式 M1 工程及硬件验收。仿真不能替代真机验证。
- [AI 协作](AGENTS.md) · [仿真排障](docs/development/engineering/simulator-testing.md) · [构建及测试](docs/development/engineering/build-and-test.md) · [贡献](docs/contribution/README.md) · [许可](LICENSE)
