# 自动构建与交付

[主分支检查记录](https://github.com/AICookie-Go/AICookie-Demoday/actions)按提交号查找。向 main 或 feature 分支推送、提交 PR 或手动触发时分别执行两个任务。工作流只读取仓库，不自动提交或操作设备。

| 任务 | 做什么 | 产物 |
| --- | --- | --- |
| [static-checks](../../../.github/workflows/static-checks.yml) | 主机测试、原工作台回归、归档后解压，编译新作品骨架和目录内的全部样例 | main 非 PR 运行保存[源码 ZIP 和摘要](../../offline.md) 14 天 |
| [build-firmware](../../../.github/workflows/build-firmware.yml) | 在 ESP-IDF 6.0.1 容器编译根目录默认工程，再新建计数器，分别核验练习镜像 | 两份 JSON 报告，保留 7 天 |

练习任务只验证公开工程。没有把作者电脑中的个人源码上传到 GitHub，也不产生掌机安装包。正式独立应用候选需要匹配的 [M1 工程](../../../tools/m1_play/README.md)，首启、退出和真机体验都要另行验证。

[本地复现](CI-validation.md) · [人工同步](CI-sync-main.md)
