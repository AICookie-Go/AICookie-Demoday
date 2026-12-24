# 构建套件接入规范

正式文件待交付。此目录对应历史工程的 M1_KIT，目标为 ESP32-S3。对照 [M1 适配器](../../tools/m1_play/open/game0_main.c) 和 [SDK 检查](../../tools/m1_play/kit.py) 提供以下相对路径。

| 文件 | 内容与核对点 |
| --- | --- |
| `game_sdk/` | 独立 ESP-IDF 组件、CMakeLists.txt、实现与头文件。现有适配器使用 board_pins.h、game_display.h、game_keys.h、launcher_lcd.h。提供屏幕、按键、I²C/I²S、启动及退出等依赖 |
| `game_sdk/game_display.c` | 整屏与 game_display_flush_rect 局刷都可用。确认 RGB565 的缓冲与传输字节序。生成器只在工程副本中转换已知格式，不改原文件 |
| `game0/` | 提供可复现的 sdkconfig.defaults 与 dependencies.lock，注明组件来源及编译选项。现有适配器从 [idf_component.yml](../../tools/m1_play/src/idf_component.yml) 取得音频依赖 |
| `partitions.csv` | 与目标 Launcher 同版，四个应用槽 game_0…game_3 对应 ota_0…ota_3，列出偏移及大小。平台限额另外核对 |

交付时附最小示例、SDK 和 Launcher 版本、板型、构建步骤、预期结果与许可证。不同板号的电源、背光、按键方式可能不同。现有适配器直接读 GPIO，必须先核验兼容性。如需 ADC 或系统组合键处理，先对接正确的按键与退出接口。文件结构检查无法代替上述验证。

构建工程生成在仓库外，不要求预览工具。不要把练习固件、SDK 缓存、烧录镜像或其他设备的数据当作开发套件。
