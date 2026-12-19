# AICookie AI 游戏掌机｜创作者开发资源

这个仓库为创作者和 AI 编程助手提供硬件规格、已接入的驱动、开发环境说明、可运行模板和验证工具。**告诉编程助手一个游戏想法，它会在你的电脑上写好并打开试玩。** GitHub 只用于参考和获取开发资源。活动无需创建个人仓库、申请写权限或上传作品。

**[会前准备](https://aicookie-play.ethanc2025.chatgpt.site/guide/)　[现场创作](https://aicookie-play.ethanc2025.chatgpt.site/live/)　[公开示例](https://aicookie-play.ethanc2025.chatgpt.site/)**

## 从一句话开始

在支持本机文件和终端的编程工具中发出这条任务。可以只把最后一句换成你自己的玩法。

> 请按 https://aicookie-play.ethanc2025.chatgpt.site/live/ 在我的电脑上做一款 AICookie 游戏，做完直接打开给我玩。我想用方向键按顺序点亮圣诞树上的灯。

项目内置 [aicookie-game](.agents/skills/aicookie-game/SKILL.md)。在已识别该技能的工具里，直接告诉它「用 aicookie-game 做一个驯鹿刹车游戏」即可。工具无法读链接时，可用现场页的「复制完整任务」。浏览器自动打开后，试玩并说出想改的地方。每次新版本编译成功后，原页面会更新。

## 编程助手参考

| 你要做什么 | 编程助手应读取或使用的内容 |
| --- | --- |
| 让 AI 接手 | 先读 [AGENTS.md](AGENTS.md)，再按任务看[开发指南](docs/development/ai-guide.md) |
| 查硬件和驱动 | [产品规格](docs/hardware-design/specifications.md)、[驱动与能力限制](docs/hardware-design/AI_HARDWARE_DEVELOPMENT_GUIDE.md)、[按键映射](docs/hardware-design/按键映射表.md) |
| 在本机准备编译环境 | [会前任务](START.md)、[环境要求](docs/development/engineering/environment-setup.md)、[本机检查工具](tools/check_env.py) |
| 开发游戏 | [现场任务](LIVE.md)、[最小模板](templates/minimal-play/play_main.c)、[显示接口](main/board_port.h)、[输入接口](components/input_abstraction/include/input_types.h) |
| 验证与调试 | [本机构建脚本](tools/workshop.py)、[模拟器与排障](docs/development/engineering/simulator-testing.md)、[真机验证](docs/development/engineering/build-and-test.md) |

## 每位创作者的本机工程

由助手复用本人已有副本。没有副本时由助手取得 Starter，放进独立目录。同名文件各自保存在本机，不共享可写工程。

| 本地作品目录 | 内容 |
| --- | --- |
| `my-game/game.c` | 可继续编辑的游戏源码 |
| `my-game/README.md` | 硬件取舍、玩法、任务清单、操作说明和试玩反馈 |
| `my-game/assets/` | 自己的素材 |
| `my-game/preview/` | 最新成功编译的网页仿真固件 |
| `my-game/demo/` | 个人录屏和展示材料 |

由编程助手运行 `python tools/workshop.py init` 和 `python tools/workshop.py build --play`。编译校验后自动在本机启动浏览器试玩，保持打开即可接收下一版。仅提供仿真预览，禁止烧录。真机适配单独验收。

**正面四个动作键从右到左为 A、B、Y、X，电脑键盘按同名字母。** A 确认，B 返回。新建计数模板里，Y 预留，X 换色。Enter 和 Esc 也可代替 A 和 B。详见[按键映射表](docs/hardware-design/按键映射表.md)。

## 会前｜12 月 19 日准备环境

请按[会前指南](https://aicookie-play.ethanc2025.chatgpt.site/guide/)和 [START.md](START.md) 先检查本机工具，复用已有安装。运行 `python3 tools/check_env.py`（Windows 可用 `py -3 tools/check_env.py`）。全新安装可能需要数 GB，先说明缺项、位置和预计下载量，经本人同意后再补齐。

会前练习时，助手创建或续用 `cookie-catch`，运行 `python tools/preview.py --build --play`。按 A 加 1，按 B 清零，X 换色，Y 预留。让助手改成加 2，重新编译，再按 A 确认。已完成准备的人在现场直接创作。

## 让同伴试玩

参考[最小模板](templates/minimal-play/README.md)。圣诞元素和游戏类型以外，题材与机制都由作者决定。换个人试一局，记录他第一次停下来的位置，再改一次。

## 范围与维护

[上游基线 38b6904](https://github.com/AICookie-Go/aicookie-starter-public/tree/38b6904f85a1be44fc63029299713ff6f5ee9722)

- 本仓库独立维护，未启用上游的 GitHub 同步或自动构建工作流。活动版在公开基线之上增加网页入口、跨平台脚本、增量编译、失败保留和方向键边界保护。上游原版的预览文件在 `build-sim/s3-sim-merged.bin`。活动版另生成固定副本 `preview/s3-sim-merged.bin`。两个均为 **Starter 仿真合并镜像，禁止刷入或推送给 M1**。
- 页面默认使用 Starter 的 8 个玩法键。可另载入受支持的 M1 独立玩法作仿真。板型、背光、按键、Launcher、存档与分区都需要正式 M1 工程及硬件验收。仿真不能替代真机验证。
- [AI 协作](AGENTS.md) · [仿真排障](docs/development/engineering/simulator-testing.md) · [构建及测试](docs/development/engineering/build-and-test.md) · [贡献](docs/contribution/README.md) · [许可](LICENSE)
