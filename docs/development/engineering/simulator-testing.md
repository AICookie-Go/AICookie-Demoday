# 区分本地试玩与工程验证

- 给作者试玩单文件作品，使用[原工作台](../../../WORKBUDDY.md)。先检查作品路径和编译结果，再单独记录真实按键、画面和状态变化。
- 验证 LVGL 根工程，按[构建指南](build-and-test.md)执行。工程工具目录保留了原有 esp-emu 辅助脚本。使用前核对仿真工具版本和对应配置。可从[首个完整基线](https://github.com/AICookie-Go/AICookie-Demoday/blob/206cd75480e5a68e0513498b035b2e070dfb7a04/docs/development/engineering/simulator-testing.md)查阅旧版实验记录，命令按当前脚本帮助为准。
- 验证正式独立应用候选，先核对 [M1 工程要求](../../../tools/m1_play/README.md)。真实屏幕、按键、Wi-Fi、功耗和返回 Launcher 都需要指定板型、固件版本和真机记录。
