# 硬件资料（Hardware Design）

> 板卡事实、接口边界与验收清单。**硬件事实优先级**：产品规格 / 实测 > 板型配置头文件 > BSP 头文件与实现 > 硬件指南 > README 与示例。

**开发游戏先读 [掌机驱动与玩法约束](AI_HARDWARE_DEVELOPMENT_GUIDE.md)**，看当前 Starter 已经接通的接口、操作示例和真机待测项。

| 文档 | 内容 |
|---|---|
| [产品规格](specifications.md) | 尺寸、屏幕、按键、音频、NFC、电池、引脚与地址 |
| [按键映射表](按键映射表.md) | 11 个物理键 → 8 个玩法键 + 3 个系统键，含 LVGL 映射与归属 |
| [设备身份与 Wi-Fi 保留](设备身份与Wi-Fi保留.md) | SN/Wi-Fi 存哪、哪些刷机操作会丢、烧录工具硬规则、用户数据保护与验收清单 |
| [网页试玩与调试](../development/engineering/simulator-testing.md) | 仿真构建、固件加载、刷新与故障排查 |
