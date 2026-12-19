# AICookie · 12.20 活动版 Starter

**[网页试玩](https://aicookie-play.ethanc2025.chatgpt.site/)　[共创指南](https://aicookie-play.ethanc2025.chatgpt.site/guide/)　[上游基线 38b6904](https://github.com/AICookie-Go/aicookie-starter-public/tree/38b6904f85a1be44fc63029299713ff6f5ee9722)**

每人独立做一款带圣诞元素的游戏，玩法由你决定。先用[参与指南](START.md)检查现有进度。网页试玩无需安装开发工具，X 进入，方向键移动，Z 返回。

## 只选一种编译方式

- **本机**　已有工程无需重复克隆。先用现有 Python 3 执行 `python3 tools/check_env.py`（Windows 可用 `py -3 tools/check_env.py`）。只读检查已有 SDK、Python、CMake、Ninja 与编译器，按[环境准备](docs/development/engineering/environment-setup.md)激活并复用。全新完整安装可能下载数 GB，先说明缺项和下载量，确认后再安装。
- **个人云端**　[用浏览器打开 GitHub Codespaces](https://codespaces.new/AICookie-Go/AICookie-Demoday)。需本人登录、检查使用额度并确认创建。新建后按配置加载官方 ESP-IDF 6.0.1 镜像并执行 `bash tools/cloud.sh`。请提前等待初始化。修改 `main/plays/cookie-catch.c` 后保存，在云端终端重跑同一命令。下载 `preview/s3-sim-merged.bin` 拖进网页模拟器。关闭前保存源码，停止不使用的工作区。若 AI 工具只有本机终端，可以让它写好文件后手动复制到浏览器中的工作区。

本机需要新工程时才执行以下命令。没有 Git 可解压[备用源码](https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip)。

```sh
git clone https://github.com/AICookie-Go/AICookie-Demoday.git
cd AICookie-Demoday
```

## 在本机编译自己的玩法

使用能打开本地项目并运行终端命令的任意 AI 编程工具。用本目录作为项目根目录。第一次构建请按[环境准备](docs/development/engineering/environment-setup.md)激活 ESP-IDF 6.0.1 和 ESP32-S3 工具链。首次编译可能需要联网取得 LVGL 8.4.0。云端模式请使用上面的 cloud.sh。

```sh
python tools/new_play.py cookie-catch
python tools/preview.py --build
```

- 创建命令只运行一次。入口是 `main/plays/cookie-catch.c`。用 `python tools/new_play.py --list` 检查当前入口，用 `python tools/new_play.py --select cookie-catch` 切回现有玩法，`--reset` 切回默认示例。
- 编译成功后，浏览器打开在线模拟器。把 **`preview/s3-sim-merged.bin`** 拖进去，或在桌面 Chrome / Edge 点「选择预览目录」授权 **`preview`**。看到 **PLAY // cookie-catch** 后按 X 加一、Z 清零、C 换色。只看到内置游戏时，尚未载入你的工程。
- 试着把一次加 1 改成加 2。运行 `python tools/preview.py --build --no-open`。已授权的页面在文件内容变化后自动重启，手动模式重新拖入即可。编译失败保留上次的文件。只打开网页用 `python tools/preview.py`。
- macOS / Linux 使用 Bash，Windows 走已激活 ESP-IDF 的 Python，Windows 原生路径待 Windows 电脑验证。使用中文前请核对字体覆盖。

## 让同伴试玩

参考[最小模板](templates/minimal-play/README.md)。圣诞元素和游戏类型以外，题材与机制都由作者决定。换个人试一局，记录他第一次停下来的位置，再改一次。

## 范围与维护

- 本仓库独立维护，未启用上游的 GitHub 同步或自动构建工作流。活动版在公开基线之上增加网页入口、跨平台脚本、增量编译、失败保留和方向键边界保护。上游原版的预览文件在 `build-sim/s3-sim-merged.bin`。活动版另生成固定副本 `preview/s3-sim-merged.bin`。两个均为 **Starter 仿真合并镜像，禁止刷入或推送给 M1**。
- 页面默认使用 Starter 的 8 个玩法键。可另载入受支持的 M1 独立玩法作仿真。板型、背光、按键、Launcher、存档与分区都需要正式 M1 工程及硬件验收。仿真不能替代真机验证。
- [AI 协作](AGENTS.md) · [仿真排障](docs/development/engineering/simulator-testing.md) · [构建及测试](docs/development/engineering/build-and-test.md) · [贡献](docs/contribution/README.md) · [许可](LICENSE)
