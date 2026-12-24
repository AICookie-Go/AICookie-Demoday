# 自动构建与交付

从 [GitHub Actions](https://github.com/AICookie-Go/AICookie-Demoday/actions) 按提交号查找两条工作流。向 main 或 feature 分支推送、提交 PR 或手动触发时执行。工作流只读取仓库，不自动提交或操作设备。

| 检查 | 输入与范围 | 产物 |
| --- | --- | --- |
| [static-checks](../../../.github/workflows/static-checks.yml) | 主机测试、原工作台回归、归档后解压，编译新作品骨架和目录内的全部样例 | main 非 PR 运行保存[源码 ZIP 和摘要](../../offline.md) 14 天 |
| [build-firmware](../../../.github/workflows/build-firmware.yml) 的 `practice` | 在 ESP-IDF 6.0.1 容器编译根目录默认工程，再新建计数器，分别核验练习镜像 | 两份 JSON 报告，保留 7 天。练习包不可用于 M1 |

当前工作流检查主机源码与 LVGL 练习工程。M1 应用 BIN 由本机[独立构建](CI-validation.md#m1-独立应用)，尚未启用自动归档。创作者电脑里的个人作品保留在本地。构建自己的作品时按[构建与测试](../engineering/build-and-test.md)指定源文件。复核镜像时对照报告中的版本和摘要，避免把示例当成自己的作品。固件预览、首启、按键、退出和重进需分别验证。

[本地复现](CI-validation.md) · [人工同步](CI-sync-main.md)
