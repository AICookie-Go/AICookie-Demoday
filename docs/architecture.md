# 仓库结构与维护边界

[给创作者的说明](../README.md) · [本地协作](../AGENTS.md) · [接口表](sdk.md)

## 从一份作者源码出发

以[接星星](../examples/original/falling_star.c)为例。改编时把它另存为 `ideas/my-star.c`，玩法和交互只改这一份。电脑端用本机驱动运行它。正式 M1 套件齐备后，构建工具从同一文件生成独立应用工程。显示、按键和声音由两端各自实现。

```text
没有工程 → create/index.md → 获取一次工程
已有工程 → README.md + AGENTS.md
            ├─ 小改 → 指定作品与变更
            ├─ 新建或大改 → skills/m1-create/ + play.h
            └─ 扩展 → docs/sdk.md + 对应工程组件

                        ideas/my-star.c + play.h
                           ├─ workbuddy.py + host/ → 本地 C 程序 → 浏览器
                           └─ tools/m1_play/ + sdk/m1/（待交付）→ 应用 BIN

已有应用 BIN → sdk/preview/（待交付）→ 固件预览

工程练习 → templates/minimal-play/ → main/ + components/ → S3 练习固件
```

## 找到要改的文件

| 层次 | 已有内容 | 扩展时如何处理 |
| --- | --- | --- |
| 创作者入口 | [README](../README.md)、[WORKBUDDY](../WORKBUDDY.md)、[首次指南](../create/index.md) | 仅首次获取工程时读指南。继续开发以本地版本为准 |
| 作品 | [示例](../examples/README.md)、[模板](../templates/README.md)、[素材](../assets/README.md) | `ideas/` 存放个人源码和同名用例，按[备份与交接](development/project-handoff.md)保留原作。通用示例经授权后加入 `examples/` |
| 创作接口 | [play.h](../tools/m1_play/open/play.h)、[能力与测试对照](sdk.md#不同层能做什么) | 查明作品可直接调用的接口。工程模块需单独接入 |
| 宿主 | [本地入口](../workbuddy.py)、[M1 适配器](../tools/m1_play/open/game0_main.c) | 时间、按键位、色序等必须可对照。硬件实现不写进作者文件 |
| 工程底层 | [板级组件](../components/README.md)、[硬件资料](hardware-design/README.md) | 依据明确板型和 SDK 修改。根目录引脚及分区只适用于练习 |
| 验证 | [行为回放](development/behavior-tests.md)、[仓库测试](../tests/)、[持续集成](development/ci/CI-validation.md) | 作品用例跟随源码。工具、组件和入口改动由公共测试覆盖，浏览器与真机分别记录 |
| 固件 | [M1 构建套件](../sdk/m1/README.md)、[固件预览套件](../sdk/preview/README.md) | [生成应用 BIN](development/engineering/build-and-test.md)和[预览已有 BIN](development/engineering/simulator-testing.md#预览已有-bin)可独立进行，两个目录当前提供交付规范 |
| 交付 | [工程验收](development/release/README.md)、[平台](platform/README.md) | 关联源码、镜像和设备版本，分别确认私有上传、设备安装与公开发布 |
| 团队维护 | [任务技能](../skills/README.md)、[持续集成](development/ci/CI-build-and-release.md)、[经验](reference/README.md) | 复用接口和用例，个人作品不自动归档 |

## 如何扩展游戏以外的作品

先考虑作品是否只需要状态、计时和输入。番茄钟、习惯记录的单次交互可以直接实现。跨天记录需要定义存储接口与隔离策略。多智能体看板需要网络、事件队列与断线恢复。语音对话需要录音、音频流、打断和权限控制。

建议把这些硬件或服务依赖作为按需组件增加。在作品侧先约定动作和结果，在电脑端提供标明来源的测试数据，在对应设备端接入驱动。两端均验证之后再把能力表改为可用。不要将模型服务密钥保存在仓库或固件里。

## 维护依据

参考 [AI Passport 的创作交接方式](https://ai-passport.folotoy.com/create/index.md)及[工程分工](https://github.com/FoloToy/ai-passport/tree/b2c65ce162dfe18803af60040a038ff136132af3)。AICookie 保留[首个完整基线](https://github.com/AICookie-Go/AICookie-Demoday/tree/206cd75480e5a68e0513498b035b2e070dfb7a04)的单文件接口和原有工作台，并选择性复用[公开 Starter 的构建改进](https://github.com/AICookie-Go/aicookie-starter-public/tree/5b751cb8b142120775e4f1cf393e52e4a752c8d2)。历史工程评审可从基线查阅。当前开发按本仓库接口与测试执行。
