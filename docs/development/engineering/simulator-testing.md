# 固件预览与源码试玩

## 预览已有 BIN

已有可信的 M1 独立应用镜像，只检查预览工具。无需作品源码、ESP-IDF、构建 SDK 或设备。先确认配套工具已提供。缺 Python 时仅参照电脑指南的 [Mac](host-setup.md#macos) 或 [Windows](host-setup.md#windows) 解释器准备步骤，跳过 C 编译器。

首次使用或预览报错时，在仓库根目录运行以下命令。Windows 用 `py -3`。

```sh
python3 tools/m1_play/flow.py doctor --target preview
```

检查 `checks.panel` 和 `checks.runtime`。当前[预览套件](../../../sdk/preview/README.md)待交付。缺件时说明是面板模块还是浏览器资源，保留原 BIN 和已有报告，停止在预览这一步。若只要求检查环境，在报告结果后结束。

工具齐备时，替换实际文件名并执行。

```sh
python3 tools/m1_play/flow.py preview --bin "/path/to/authored_play.bin" --open
```

面板优先使用 56997，忙时自动换端口，不停止原试玩服务。以实际输出的网址为准。回读 `/device/app` 与输入摘要一致只证明加载了同一份文件，页面首屏与按键反馈另验。未观察到时明确写出。独立预览不触发设备安装。

## 其他验证目标

- 给作者试玩单文件作品，使用[原工作台](../../../WORKBUDDY.md)。先检查作品路径和编译结果，再单独记录真实按键、画面和状态变化。
- 验证 LVGL 根工程，按[构建指南](build-and-test.md#根目录练习与仓库检查)执行。工程工具目录保留了原有 esp-emu 辅助脚本。使用前核对仿真工具版本和对应配置。可从[首个完整基线](https://github.com/AICookie-Go/AICookie-Demoday/blob/206cd75480e5a68e0513498b035b2e070dfb7a04/docs/development/engineering/simulator-testing.md)查阅旧版实验记录，命令按当前脚本帮助为准。
- 验证正式独立应用候选，先确认应用来源和板型。真实屏幕、按键、Wi-Fi、功耗和返回 Launcher 都需要指定板型、固件版本和真机记录。
