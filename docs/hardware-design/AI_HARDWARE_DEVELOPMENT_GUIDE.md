# AICookie-Demoday 里的硬件驱动与玩法约束

**给现场创作者和编程助手**　这套 Starter 可以在 ESP32-S3 固件中用 LVGL 画图、计时、收按键。用活动仓库提供的 Starter 在自己的电脑上写游戏，用网页模拟器加载编译出的固件。做第一版时，保证关掉声音、断开网络、只靠屏幕和按键也能玩完。

动手前读 [AGENTS.md](../../AGENTS.md)、[开发指南](../development/ai-guide.md)、[产品规格](specifications.md) 和[按键映射表](按键映射表.md)。产品规格记录目标硬件。下表说明当前仓库的代码实际接通了什么。实物接线和性能以同版样板的核对结果为准。

## 1. 开发时先做三个决定

在你的作品说明里（本机 `my-game/README.md`）用三行写出自己游戏的具体设计。以「摇落圣诞礼物」为例。

| 要决定什么 | 这个游戏的选择 |
| --- | --- |
| 320×240 横屏如何排布 | 顶部留 28 像素显示得分，中间画树和礼物，底部显示操作提示。 |
| 哪些键对应什么动作 | 左右交替晃树，A 接礼物，B 返回。接满 5 个结束，A 再来一局。 |
| 哪些能力需要替代 | 用左右键替代晃动机身。接住时星星亮起、分数加一，不靠音效判断。 |

## 2. 哪些能力能直接用

| 能力 | 目前能确认的实现 | 玩法怎么接 |
| --- | --- | --- |
| 横屏显示 | [board_port.h](../../main/board_port.h) 定义 320×240。[board_port.c](../../main/board_port.c) 初始化 LVGL、SPI2、面板和刷新定时器。没有触摸输入。 | 沿用 `board_port_init()`，使用 `SCREEN_WIDTH`、`SCREEN_HEIGHT` 在 `build_ui()` 中布局。游戏不再初始化面板。 |
| 按键 | [输入类型](../../components/input_abstraction/include/input_types.h) 定义 8 个逻辑键。[输入驱动](../../components/input_abstraction/src/input_abstraction.c) 轮询、消抖，再经[状态机](../../components/input_abstraction/src/input_fsm.c)发送事件。 | [最小模板](../../templates/minimal-play/play_main.c) 已注册监听。只改 `on_key()` 中的游戏逻辑。单击只处理 `INPUT_EVT_PRESS`。 |
| 动画与计时 | 板级代码每 5 ms 推进 LVGL 时钟，模板主循环调用 `lv_timer_handler()`。这是时钟间隔，帧率另测。 | 用 `lv_timer_create()` 做倒计时或移动。重开前复位状态，退出先停定时器再释放对象，避免越玩越快。 |
| 字体、图片 | [LVGL 8.4.0](../../main/idf_component.yml) 使用[工程默认配置](../../sdkconfig.defaults)。内置 Montserrat 不含中文字形。 | 优先画图形或用简短英文。中文按[字体检查清单](../development/engineering/coding-conventions.md)嵌入所需字形并实看。素材目录不会自动打包，最简方式是从 game.c 引用转换好的资源头。 |
| 音频、麦克风 | [板型头文件](../../main/board_pins.h) 有 I²S、I²C、功放引脚草案。活动模板尚未提供可直接播放或录音的接口。 | 第一版用闪光、动作和得分反馈。节奏游戏要有屏幕节拍。 |
| 体感、TF 卡、电量、RTC、NFC | 加速度计、TF 和外置 RTC 为预留项。当前模板无对应传感器、存储卡或电量读取接口。被动 NFC 标签不接主控。 | 用方向键替代倾斜，局内状态放 RAM。避免虚构电量、刷卡和跨重启存档。 |
| Wi-Fi、蓝牙、设备身份 | 仓库包含[配网组件](../../components/ble_provision/CMakeLists.txt)，[仿真构建](../../tools/build_sim.sh)关闭 BLE 配网。模板不启动配网。 | 先做单机玩法。保留系统按键和 [SN、Wi-Fi 及绑定数据](设备身份与Wi-Fi保留.md)，禁止自行改写系统存储。 |

## 3. 从机身到游戏的按键路径

| 机身 | 电脑键盘 | 玩法事件里的键 | 建议动作 |
| --- | --- | --- | --- |
| 方向键 | ↑ ↓ ← → | `INPUT_KEY_UP`、`INPUT_KEY_DOWN`、`INPUT_KEY_LEFT`、`INPUT_KEY_RIGHT` | 移动或选择 |
| 最右 A | A 或 Enter | `INPUT_KEY_A` | 确认、主操作 |
| 右起第二 B | B 或 Esc | `INPUT_KEY_B` | 取消、返回 |
| 右起第三 Y | Y | `INPUT_KEY_Y` | 次要动作 |
| 最左 X | X | `INPUT_KEY_X` | 切换模式 |

- 右起 **A、B、Y、X**。电源和两个侧键留给系统。旧版若只有 `INPUT_KEY_AUX` 和 `INPUT_KEY_AUX2`，分别对应 X、Y。以现有头文件为准，保留枚举值和板级映射。
- `key_listener()` 在输入任务中只投队列。模板主循环取出事件后才调用 `on_key()` 更新游戏与界面。按住移动可用 PRESS / RELEASE 管理方向，在定时器里移动。一次操作同时处理 PRESS 和 CLICK 会重复触发。
- [LVGL 键盘适配层](../../components/input_abstraction/src/input_lvgl.c) 是另一条可选路径，须显式绑定焦点组。最小模板直接收事件，Y 默认没有动作。已用焦点组时避免再手动补发确认事件。

## 4. 驱动、板型和颜色

| 入口 | 实际行为 | 调试边界 |
| --- | --- | --- |
| Starter 活动固件 | 当前 `BOARD_PINS_READY=1`。模板把 [board_pins.h](../../main/board_pins.h) 的 8 个键写入输入配置，覆盖 Kconfig 的默认禁用值。面板优先读同一张表。 | 在网页用 Starter 映射测试。这个开关选择代码路径，实际 PCB 接线仍需同版样板确认。 |
| 备用仿真配置 | [board_pins_sim.h](../../main/board_pins_sim.h) 是另一套备用引脚。模板仅在启用仿真且 READY 为 0 时切到备用按键，Y 在此分支禁用。 | 网页 Starter 不用这套备用键表。不要为适配网页更改 READY 或硬编码 GPIO。 |
| M1 | 网页另有 M1 模式，见[映射差异](按键映射表.md)。 | 不把 M1 的引脚复制到 Starter。键名相同也要分别核对驱动引脚。 |

**显示链路**　游戏传入 `lv_color_hex(0xRRGGBB)`。默认配置为 16 位 RGB565，`CONFIG_LV_COLOR_16_SWAP=y`。LVGL 刷新缓冲经 `flush()` 送到 `esp_lcd_panel_draw_bitmap()`，传输完成由 `flush_done()` 通知 LVGL。避免在玩法里再次交换字节或全局反色。驱动暂按 ST7789 初始化，面板型号、色序、反色和背光电平都要在对应样板上核对。代码读取背光引脚，当前 board_port.c 未实现亮度调节。

**资源预算**　16 MB Flash 是整机容量。[当前分区表](../../partitions.csv) 的 factory 应用分区为 0x800000 字节（8 MiB）。按应用大小和分区余量判断能否装入，合并仿真镜像包含其他段。PSRAM 以实际配置和启动日志为准，勿按总容量预分配。当前显示双缓冲为 2 × 320 × 40 × 2 字节，约 50 KiB。增加整屏 RGB565 图再占约 150 KiB，优先复用小图和对象，检查最大连续空闲块。

## 5. 本机编译后检查什么

[现场构建脚本](../../tools/workshop.py) 用同一套 Starter 约束核对本次配置和固件，通过后才更新 `my-game/preview/`。失败时保留上一次通过检查的作品固件。

| 核对范围 | 本机构建自动检查 | 仍要观察 |
| --- | --- | --- |
| 芯片与显示 | ESP32-S3、16 MB Flash、仿真面板开启、BLE 配网关闭、320×240、16 位色与字节交换 | 画面边界、字形、颜色、方向及真机帧率 |
| 输入 | 当前 Starter 板型头文件的八个按键映射与网页约定一致 | 每个动作对应的逻辑、实际手感、消抖与长按 |
| 固件 | 从合并镜像读取 factory 分区，检查应用大小和合并后的应用内容 | 模拟器启动、完整一局、退出与重开 |

**同一份游戏源码，分开验证。** 参与者用网页仿真固件。维护者使用相同游戏入口运行 `bash tools/build_all.sh s3` 和 `python tools/verify_firmware.py build` 核对硬件目标构建。核对板型、引脚、面板后再另行安排设备测试。不要将仿真镜像刷到设备，不用编译结果代替测试结论。

## 6. 调试与验证

GitHub 提供规范、驱动和模板。每人使用自己的本地工程，保留 SDK 和硬件配置。

1. 在本地工程根目录用 `python tools/workshop.py init`。它保留会前作品，经 [main/CMakeLists.txt](../../main/CMakeLists.txt) 选择桥接文件 `main/plays/my-game.c`，实际编辑 `my-game/game.c`。
2. 本机运行 `python tools/workshop.py build`。成功后用[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)打开 `my-game/preview/s3-sim-merged.bin`。该文件仅供仿真，禁止烧录。
3. 依次试开始、操作、得分或失败、重开。改一个可见参数，重新编译，确认载入新版本。把实际结果写进作品 README。

| 症状 | 先核对什么 |
| --- | --- |
| 还是默认菜单或旧画面 | 运行 `python tools/new_play.py --list` 核对入口，查看构建结果和刚加载的文件。上次成功的镜像会保留。 |
| 黑屏或画面不动 | 查启动日志中的 `display=ready`、复位与内存报错。缺少面板时可能只运行逻辑并丢弃刷新。检查主循环是否被阻塞。 |
| 颜色异常 | 在同一工程画红、绿、蓝、白、黑五块纯色，分别观察模拟器和实物。纯色正常时查素材转换，纯色也错时记录板型、固件、配置和照片交固件维护者复核。 |
| 漏键或重复计分 | 先看板型和窗口焦点，再记录 `input_key_name(evt->key)` 与 `input_event_name(evt->event)`。检查是否同时处理了两种事件。 |

**维护者复核**　用 `bash tools/validate.sh --static` 检查仓库、输入状态机、引脚分配和内部链接，用 `python tests/test_workshop.py` 检查建项目和产物保护。正式固件按[构建与测试](../development/engineering/build-and-test.md)另验。编译、网页试玩、真机测试各自记录，未测项保留“待验证”。

| 真机待验证项 | 核对方式 |
| --- | --- |
| 实际板型、引脚、屏幕和按键 | 对照原理图、面板料号、方向、色块、背光和八键事件，验证冷启动和长按。 |
| 音频、存储、电源及预留外设 | 核对是否贴装、驱动接入、读写或回放、休眠唤醒与身份数据保留。 |
| 性能与稳定性 | 记录帧率、内存峰值、最大连续块、连续重开和长时间运行表现。 |
