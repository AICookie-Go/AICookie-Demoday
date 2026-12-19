# AICookie AI 游戏掌机｜创作者开发资源

这个仓库为创作者和 AI 编程助手提供硬件规格、已接入的驱动、开发环境说明、可运行模板和验证工具。**每个人把 Starter 下载到自己的电脑，在本地创建、保存和编译游戏。** GitHub 只用于参考和获取开发资源。活动无需创建个人仓库、申请写权限或上传作品。

**[会前准备](https://aicookie-play.ethanc2025.chatgpt.site/guide/)　[现场创作](https://aicookie-play.ethanc2025.chatgpt.site/live/)　[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)**

## 从这里开始

| 你要做什么 | 编程助手应读取或使用的内容 |
| --- | --- |
| 让 AI 接手 | 先读 [AGENTS.md](AGENTS.md)，再按任务看[开发指南](docs/development/ai-guide.md) |
| 查硬件和驱动 | [产品规格](docs/hardware-design/specifications.md)、[驱动与能力限制](docs/hardware-design/AI_HARDWARE_DEVELOPMENT_GUIDE.md)、[按键映射](docs/hardware-design/按键映射表.md) |
| 在本机准备编译环境 | [会前任务](START.md)、[环境要求](docs/development/engineering/environment-setup.md)、[本机检查工具](tools/check_env.py) |
| 开发游戏 | [现场任务](LIVE.md)、[最小模板](templates/minimal-play/play_main.c)、[显示接口](main/board_port.h)、[输入接口](components/input_abstraction/include/input_types.h) |
| 验证与调试 | [本机构建脚本](tools/workshop.py)、[模拟器与排障](docs/development/engineering/simulator-testing.md)、[真机验证](docs/development/engineering/build-and-test.md) |

## 12.20 现场｜一句话开始

在 Codex、Antigravity（反重力）等编程工具打开自己会前准备好的本地工程，新建本机任务，发送下面这句话即可。

> 请按 https://aicookie-play.ethanc2025.chatgpt.site/live/ 开始。先读这个项目的开发规则和硬件接口，在我的电脑上做一款圣诞掌机游戏，编译后交给我在网页模拟器试玩。我想让玩家用方向键复现圣诞树亮灯的顺序。

最后一句可以换成你的想法。每人一份工程，保留自己的文件。即使用同一台电脑，也各自解压到独立目录，避免共用编译入口和预览文件。

| 本地作品目录 | 内容 |
| --- | --- |
| `my-game/game.c` | 可继续编辑的游戏源码 |
| `my-game/README.md` | 硬件取舍、玩法、任务清单、操作说明和试玩反馈 |
| `my-game/assets/` | 自己的素材 |
| `my-game/preview/` | 最新成功编译的网页仿真固件 |
| `my-game/demo/` | 个人录屏和展示材料 |

由编程助手在本机工程根目录运行 `python tools/workshop.py init`，编辑 `my-game/game.c`，再运行 `python tools/workshop.py build`。在[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)拖入 `my-game/preview/s3-sim-merged.bin`。现场目录与会前练习分开。兼容性检查通过后，还要亲手试玩，真机适配单独验收。仿真文件禁止烧录。

**正面四个动作键从右到左为 A、B、Y、X，电脑键盘按同名字母。** A 确认，B 返回。新建计数模板里，Y 预留，X 换色。Enter 和 Esc 也可代替 A 和 B。详见[按键映射表](docs/hardware-design/按键映射表.md)。

## 会前｜12 月 19 日准备环境

请按[会前指南](https://aicookie-play.ethanc2025.chatgpt.site/guide/)和 [START.md](START.md) 先检查本机工具，复用已有安装。运行 `python3 tools/check_env.py`（Windows 可用 `py -3 tools/check_env.py`）。全新安装可能需要数 GB，先说明缺项、位置和预计下载量，经本人同意后再补齐。

没有本地工程时，下载 [Starter 源码 ZIP](https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip) 并解压。已经有 Git 也可以执行以下命令。两种获取方式任选一种即可。

```sh
git clone https://github.com/AICookie-Go/AICookie-Demoday.git
cd AICookie-Demoday
```

### 会前练习｜在本机编译计数器

使用能打开本地项目并运行终端命令的任意 AI 编程工具。用本目录作为项目根目录。第一次构建请按[环境准备](docs/development/engineering/environment-setup.md)激活 ESP-IDF 6.0.1 和 ESP32-S3 工具链。首次编译可能需要联网取得 LVGL 8.4.0。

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

[上游基线 38b6904](https://github.com/AICookie-Go/aicookie-starter-public/tree/38b6904f85a1be44fc63029299713ff6f5ee9722)

- 本仓库独立维护，未启用上游的 GitHub 同步或自动构建工作流。活动版在公开基线之上增加网页入口、跨平台脚本、增量编译、失败保留和方向键边界保护。上游原版的预览文件在 `build-sim/s3-sim-merged.bin`。活动版另生成固定副本 `preview/s3-sim-merged.bin`。两个均为 **Starter 仿真合并镜像，禁止刷入或推送给 M1**。
- 页面默认使用 Starter 的 8 个玩法键。可另载入受支持的 M1 独立玩法作仿真。板型、背光、按键、Launcher、存档与分区都需要正式 M1 工程及硬件验收。仿真不能替代真机验证。
- [AI 协作](AGENTS.md) · [仿真排障](docs/development/engineering/simulator-testing.md) · [构建及测试](docs/development/engineering/build-and-test.md) · [贡献](docs/contribution/README.md) · [许可](LICENSE)
