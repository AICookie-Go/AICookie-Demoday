# 12.20 AICookie 共创活动 · 网页模拟器

## 现场开发已有作品

按[现场任务](../../../LIVE.md)和[驱动说明](../../hardware-design/AI_HARDWARE_DEVELOPMENT_GUIDE.md)使用活动 SDK，作品位置自选。默认目录下，本机用 `python tools/workshop.py build`，个人云端加 `--cloud`。成功后加载 `my-game/preview/s3-sim-merged.bin`，本机也可直接监听 `my-game/preview/`。自选目录按现场任务选择实际入口，直接加载或监听活动工程的 `preview/` 下的固件。下文的计数器用于会前练习。

## 会前试公开示例

打开[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)。默认是 Starter 示例。手机点机身按键，电脑点一下游戏画面，再按 A 进入 2048，用方向键移动，按 B 回首页。

正面四个动作键从右到左为 A、B、Y、X，电脑键盘按同名字母。正面从左到右是 X、Y、B、A。

| 机身按键 | 电脑键盘 | Starter 逻辑键 | 新建计数模板 |
|---|---|---|---|
| 方向键 | ↑ ↓ ← → | 上下左右 | 留给自己的玩法 |
| A | A / Enter | `INPUT_KEY_A` | 加 1 |
| B | B / Esc | `INPUT_KEY_B` | 清零 |
| Y | Y | `INPUT_KEY_Y` | 留给自己的玩法 |
| X | X | `INPUT_KEY_X` | 改变底色 |

## 换成自己编译的游戏

1. 本机在[激活 ESP-IDF](environment-setup.md)后运行 `python tools/preview.py --build`。个人云端在已激活 SDK 的终端里运行 `bash tools/cloud.sh`，将生成的 `preview/s3-sim-merged.bin` 下载到自己电脑。两者都在自己电脑的浏览器打开模拟器。
2. 本机编译可在桌面 Chrome 或 Edge 中选择并授权项目内的 **`preview/` 文件夹**。个人云端或不支持目录监听时，直接把 **`preview/s3-sim-merged.bin`** 拖到页面，或用文件选择器加载。
3. 标题、计分或按键反馈应和你刚改的内容一致。新建模板会显示 `PLAY //` 和你的项目名。只看到默认首页时，运行 `python tools/new_play.py --list` 检查当前入口，再核对编译结果和加载的文件。

## 改一次，看变化

让 AI 修改一处看得见的内容。本机再运行 `python tools/preview.py --build --no-open`。个人云端再运行 `bash tools/cloud.sh` 并重新下载。保留已开启监听的网页。编译成功、镜像内容变化后，页面重启新固件，当前局会重置。使用手动拖入方式时，每次编译成功后重新拖入文件。若刚手动加载过文件，切回自动刷新前请重新确认目录监听状态。

| 遇到的情况 | 下一步 |
|---|---|
| 按键没反应 | 先点游戏画面，退出中文输入状态，试机身按键，再试 A |
| 仍是上一版 | 看终端是否编译成功，核对文件修改时间，再手动加载。失败时保留上次成功的预览 |
| 空白或提示格式错误 | 使用 Starter 合并镜像，检查是否错选单独的应用、引导程序或分区文件 |
| 只有云端截图或日志 | 在自己电脑上打开网页，下载生成的仿真镜像，手动拖入后操作 |

## 维护者核对范围

Starter 使用 8 个玩法键。当前 `BOARD_PINS_READY=1`，板级端口优先读 `main/board_pins.h`。仅在该标志为 0 且开启仿真选项时才使用 `main/board_pins_sim.h` 的备用映射。不要把这套映射直接套用到 M1。

网页可检查启动、游戏画面、输入响应和颜色数据。屏幕实物色差、按键手感、帧率、功耗和 M1 的 11 键与 Launcher 退出流程仍需另行验证。活动用仿真镜像禁止烧录。自动化截图和按键测试另见[构建与测试](build-and-test.md)。
