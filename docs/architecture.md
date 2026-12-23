# 仓库结构与维护边界

[给创作者的说明](../README.md) · [AI 入口](../create/index.md) · [接口表](sdk.md)

## 从一份作者源码出发

以接星星为例。作者把原作复制到 `ideas/my-star.c`，AI 只改这一份。电脑和 M1 工程都消费这份文件，显示、按键、声音的底层实现由各自宿主提供。根目录的 ESP-IDF 工程可以独立构建，供研究 LVGL 和设备组件。

```text
创作需求 → create/index.md → AGENTS.md → skills/m1-create/
                                     ↓
                        ideas/my-star.c + play.h
                           ├─ workbuddy.py + host/ → 本地 C 程序 → 浏览器
                           └─ tools/m1_play/ + 外部 M1 SDK → 独立应用候选

工程练习 → templates/minimal-play/ → main/ + components/ → S3 练习固件
```

## 找到要改的文件

| 层次 | 已有内容 | 扩展时如何处理 |
| --- | --- | --- |
| 创作者入口 | [README](../README.md)、[WORKBUDDY](../WORKBUDDY.md)、[AI 指令](../create/index.md) | 人看起步和例子，AI 看任务顺序。所有分发渠道引用同一入口 |
| 作品 | [示例](../examples/README.md)、[模板](../templates/README.md)、[素材](../assets/README.md) | 个人作品留在 ideas。通用示例经授权后加入 examples，补上操作和用例 |
| API | [play.h](../tools/m1_play/open/play.h)、[运行模块](../main/play_runtime/README.md) | 先写清输入、输出、耗时、内存和缺失时的行为。扩展能力并单独测试 |
| 宿主 | [本地入口](../workbuddy.py)、[M1 适配器](../tools/m1_play/open/game0_main.c) | 时间、按键位、色序等必须可对照。硬件实现不写进作者文件 |
| 工程底层 | [板级组件](../components/README.md)、[硬件资料](hardware-design/README.md) | 依据明确板型和 SDK 修改。根目录引脚及分区只适用于练习 |
| 交付 | [构建与测试](development/engineering/build-and-test.md)、[平台](platform/README.md) | 主机、固件、真机分别验收。候选包与用户授权要对应同一版 |
| 团队维护 | [任务技能](../skills/README.md)、[持续集成](development/ci/CI-build-and-release.md)、[经验](reference/README.md) | 复用接口和用例，个人作品不自动归档 |

## 如何扩展游戏以外的作品

先考虑作品是否只需要状态、计时和输入。番茄钟、习惯记录的单次交互可以直接实现。跨天记录需要定义存储接口与隔离策略。多智能体看板需要网络、事件队列与断线恢复。语音对话需要录音、音频流、打断和权限控制。

建议把这些硬件或服务依赖作为按需组件增加。在作品侧先约定动作和结果，在电脑端提供标明来源的测试数据，在对应设备端接入驱动。两端均验证之后再把能力表改为可用。不要将模型服务密钥保存在仓库或固件里。

## 维护依据

参考 [AI Passport 的创作交接方式](https://ai-passport.folotoy.com/create/index.md)及[工程分工](https://github.com/FoloToy/ai-passport/tree/b2c65ce162dfe18803af60040a038ff136132af3)。AICookie 保留[首个完整基线](https://github.com/AICookie-Go/AICookie-Demoday/tree/206cd75480e5a68e0513498b035b2e070dfb7a04)的单文件接口和原有工作台，并选择性复用[公开 Starter 的构建改进](https://github.com/AICookie-Go/aicookie-starter-public/tree/5b751cb8b142120775e4f1cf393e52e4a752c8d2)。历史工程评审可从基线查阅。当前开发按本仓库接口与测试执行。
