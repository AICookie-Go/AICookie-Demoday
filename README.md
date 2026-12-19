# AICookie · 12.20 活动版 Starter

**[网页试玩](https://aicookie-play.ethanc2025.chatgpt.site/)　[会前准备](https://aicookie-play.ethanc2025.chatgpt.site/guide/)　[现场创作](https://aicookie-play.ethanc2025.chatgpt.site/live/)　[上游基线 38b6904](https://github.com/AICookie-Go/aicookie-starter-public/tree/38b6904f85a1be44fc63029299713ff6f5ee9722)**

## 现场｜做一个自己的圣诞掌机游戏

1. 在 Codex、Antigravity（反重力）等能编辑文件和运行终端命令的编程工具中，打开准备好的 `AICookie-Demoday`。用个人云端的同学回到原工作区。
2. 新建开发任务，发送[现场链接](https://aicookie-play.ethanc2025.chatgpt.site/live/)和一句游戏想法。也可以打开链接，复制完整任务。编程助手按 [LIVE.md](LIVE.md) 读[掌机驱动与玩法约束](docs/hardware-design/AI_HARDWARE_DEVELOPMENT_GUIDE.md)，在你选择的位置创建或续用作品，把屏幕布局、按键与素材取舍写进作品 README，再实现游戏。
3. 拿到助手交付的 `s3-sim-merged.bin` 后，拖进[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)，玩一局。根据同伴反馈改一处，再演示。

**保存位置自选。** 可以放在当前工程的 `my-game/`，也可以用自己的本地文件夹、云端工作区或个人 GitHub 仓库（公开、私有均可）。参加活动无需注册 GitHub、公开源码或向活动仓库提交作品。 选好位置后告诉编程助手即可，已有作品可以直接继续。

| 默认目录示例 | 内容 |
| --- | --- |
| `my-game/game.c` | 可继续编辑的游戏源码 |
| `my-game/README.md` | 硬件取舍、玩法、任务清单、操作说明和试玩反馈 |
| `my-game/assets/` | 自己的素材 |
| `my-game/preview/` | 最新成功编译的网页仿真固件 |
| `my-game/demo/` | 个人录屏和展示材料 |

**使用默认目录时**，由编程助手在活动仓库根目录运行 `python tools/workshop.py init`，再用 `python tools/workshop.py build`（个人云端加 `--cloud`）。脚本将 `main/plays/my-game.c` 接到 `my-game/game.c`，沿用原仓库编译。

**自选目录时**，按 [LIVE.md](LIVE.md) 的“自选目录如何编译”连接实际源文件，保留自己的目录结构。源码可以独立保存，重新编译时仍需配套的 Starter 和 SDK。

**正面四个动作键从右到左为 A、B、Y、X，电脑键盘按同名字母。** A 确认，B 返回。新建计数模板里，Y 预留，X 换色。Enter 和 Esc 也可代替 A 和 B。详见[按键映射表](docs/hardware-design/按键映射表.md)。

## 会前｜12 月 19 日准备环境

仅需准备环境时使用[会前指南](https://aicookie-play.ethanc2025.chatgpt.site/guide/)和 [START.md](START.md)。优先复用已能编译的工程。没有现成环境时，AI 先检查自己的实际运行位置、读写和下载能力。能用自己的云端完成编译并取回文件，就可以省去本机的大下载。只有本机终端时就在本机编译。只走一条，安装前先说明缺项和下载量，征得本人同意。

- **本机**　用现有 Python 3 执行 `python3 tools/check_env.py`（Windows 可用 `py -3 tools/check_env.py`）。按[环境准备](docs/development/engineering/environment-setup.md)激活已有工具。首次完整安装可能下载数 GB。
- **个人云端**　参考[Codex 云端搭建范例](docs/development/engineering/environment-setup.md#codex-云端搭建范例)。其他平台由本人和自己的 AI 自行配置。环境就绪后运行 `bash tools/cloud.sh`，下载 `preview/s3-sim-merged.bin`，拖进自己电脑上的网页模拟器。每次修改后重复编译、下载和加载。保留自己的源码和工作区。

本机需要新工程时才执行以下命令。没有 Git 可解压[备用源码](https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip)。

```sh
git clone https://github.com/AICookie-Go/AICookie-Demoday.git
cd AICookie-Demoday
```

### 会前练习｜在本机编译计数器

使用能打开本地项目并运行终端命令的任意 AI 编程工具。用本目录作为项目根目录。第一次构建请按[环境准备](docs/development/engineering/environment-setup.md)激活 ESP-IDF 6.0.1 和 ESP32-S3 工具链。首次编译可能需要联网取得 LVGL 8.4.0。云端模式请使用上面的 cloud.sh。

```sh
python tools/new_play.py cookie-catch
python tools/preview.py --build
```

- 创建命令只运行一次。入口是 `main/plays/cookie-catch.c`。用 `python tools/new_play.py --list` 检查当前入口，用 `python tools/new_play.py --select cookie-catch` 切回现有玩法，`--reset` 切回默认示例。
- 编译成功后，浏览器打开在线模拟器。把 **`preview/s3-sim-merged.bin`** 拖进去，或在桌面 Chrome / Edge 点「选择预览目录」授权 **`preview`**。看到 **PLAY // cookie-catch** 后按 A 加一、B 清零、X 换色。只看到内置游戏时，尚未载入你的工程。
- 试着把一次加 1 改成加 2。运行 `python tools/preview.py --build --no-open`。已授权的页面在文件内容变化后自动重启，手动模式重新拖入即可。编译失败保留上次的文件。只打开网页用 `python tools/preview.py`。
- macOS / Linux 使用 Bash，Windows 走已激活 ESP-IDF 的 Python，Windows 原生路径待 Windows 电脑验证。使用中文前请核对字体覆盖。

## 让同伴试玩

参考[最小模板](templates/minimal-play/README.md)。圣诞元素和游戏类型以外，题材与机制都由作者决定。换个人试一局，记录他第一次停下来的位置，再改一次。

## 范围与维护

- 本仓库独立维护，未启用上游的 GitHub 同步或自动构建工作流。活动版在公开基线之上增加网页入口、跨平台脚本、增量编译、失败保留和方向键边界保护。上游原版的预览文件在 `build-sim/s3-sim-merged.bin`。活动版另生成固定副本 `preview/s3-sim-merged.bin`。两个均为 **Starter 仿真合并镜像，禁止刷入或推送给 M1**。
- 页面默认使用 Starter 的 8 个玩法键。可另载入受支持的 M1 独立玩法作仿真。板型、背光、按键、Launcher、存档与分区都需要正式 M1 工程及硬件验收。仿真不能替代真机验证。
- [AI 协作](AGENTS.md) · [仿真排障](docs/development/engineering/simulator-testing.md) · [构建及测试](docs/development/engineering/build-and-test.md) · [贡献](docs/contribution/README.md) · [许可](LICENSE)
