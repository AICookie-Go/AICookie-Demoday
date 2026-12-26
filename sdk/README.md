# AICookie 开发套件

按照这次的交付目标选择依赖。联调版可在本地构建，创作者的作品不会自动上传。

| 我想做什么 | 需要什么 |
| --- | --- |
| 在电脑试玩或改作品 | [源码试玩环境](../docs/development/engineering/host-setup.md)。无需 M1 SDK、ESP-IDF 或设备 |
| 把同一份单文件源码编成掌机应用 | 随仓的 [M1 Game SDK](m1/README.md) 和本机 [ESP-IDF 6.0.1](../docs/development/engineering/environment-setup.md)。默认直接使用本目录 |
| 预览已有 BIN | [固件预览套件](preview/README.md)。面板和运行时另行提供，无需重新编译 |
| 对接第三方组件或替换底层 | [原生工程和能力边界](../docs/sdk.md)。保留相应板型的硬件和 Launcher 约定 |

**先核对[硬件组合](m1/README.md#选包表)。以下按 1.2.1 IPS 举例。**　在仓库根目录执行 `python3 tools/m1_play/flow.py doctor --target build --hardware m1-121-ips`。两项都显示 FOUND 后按[构建与测试](../docs/development/engineering/build-and-test.md)生成独立应用。

[版本组合](../iterations/MODULES.md)区分仓库、Game SDK、构建工具和运行模块。维护者按 [Firmware 版本同步驱动](../iterations/MODULES.md#同步-m1-驱动)，只随仓提供开发所需的文件。不要提交个人工程、设备备份、生产密钥、凭据、安装缓存和未核对的驱动。
