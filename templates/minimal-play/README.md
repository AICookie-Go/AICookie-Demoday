# 12.20 AICookie 共创活动 · 第一个玩法

先打开[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)试试自带的 Starter 示例。接下来把它换成你自己的计数器。

## 创建并试玩

在电脑上[准备 ESP-IDF](../../docs/development/engineering/environment-setup.md)，用本地 AI 编程工具打开仓库根目录。

```sh
python tools/new_play.py cookie-catch
python tools/preview.py --build
```

新建命令只需执行一次。它生成 `main/plays/cookie-catch.c`，并把 `main/CMakeLists.txt` 的 `AICOOKIE_PLAY_SRC` 切到该文件。同名文件已存在时直接继续编辑，保留已有内容。

在电脑浏览器授权 `preview/` 文件夹，或拖入 `preview/s3-sim-merged.bin`。看到 **PLAY // cookie-catch** 后点一下游戏画面。正面四个动作键从右到左为 A、B、Y、X，电脑键盘按同名字母。按 A 加 1，按 B 清零，Y 预留，按 X 换底色。手机试玩可点屏幕上的对应机身键。

## 做一个能玩完的版本

> 请只改 `main/plays/cookie-catch.c`，把计数器改为接曲奇小游戏。按 A 开始，左右移动篮子，接到曲奇加分，接到雪球扣心。三颗心用完显示得分，按 A 再来一局。保留原有启动和按键分发。改好后运行 `python tools/preview.py --build --no-open`，告诉我编译结果。不要烧录或上传。

已开启目录监听时，新的固件会从头启动。手动加载时请重新拖入文件。换一位同学试试能否自行开始、得分、结束并重玩。遇到问题可对照[网页模拟器指南](../../docs/development/engineering/simulator-testing.md)。

## 代码修改位置

| 位置 | 建议 |
|---|---|
| `on_key()` | 控制按键行为。单次动作只响应 `INPUT_EVT_PRESS`，避免一次按键加两次分 |
| `build_ui()` | 绘制 320×240 横屏页面。使用中文前检查[字体覆盖](../../docs/development/engineering/coding-conventions.md) |
| `key_listener()` | 只投递按键事件，在主循环里更新 LVGL |
| `app_main()` | 保留启动、8 键配置和任务循环。活动不需要初始化联网、配网或设备存储 |

## 检查或切换入口

- `python tools/new_play.py --list` 查看已有玩法及当前入口。
- `python tools/new_play.py --reset` 切回默认首页，保留自建文件。切换后需重新编译。
- macOS / Linux 也可用 `bash tools/new_play.sh cookie-catch`。两种创建方式任选一种。

活动产物仅用于 Starter 仿真，不直接烧录或推送到 M1。
