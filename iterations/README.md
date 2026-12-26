# 从这里接手创作者仓库

**当前工具链 [v0.3.0](v0.3.0.md)**　·　[模块版本](MODULES.md)　·　[长期目标与仓库分工](GOAL.md)　·　[版本计划](PLAN.md)　·　[工作记录](WORKLOG.md)　·　[回到创作](../README.md)

给后续维护者和 AI 助手。换会话或上下文压缩后，从本页恢复。只创作个人作品时，直接按[创作入口](../README.md#我从哪里开始)继续。

## 当前接力

| 项目 | 本次交接 |
| --- | --- |
| 目前做到哪里 | [v0.3.0](v0.3.0.md) 支持电脑端联网与小存档，能核对正在试玩的版本。已按 [Firmware 标签](MODULES.md#同步-m1-驱动)锁定 Game SDK 0.2.0，保留四种硬件配置 |
| 唯一在推进的目标 | [v0.3.1 体验复测](PLAN.md#下一轮体验复测)，先复现新电脑和换助手接手的体验，关联 R03、R15、S03、S04 |
| 下一步 | 在 Windows 原生环境解压 v0.3.0，使用新工作目录运行天气示例，保留首次启动记录，再用没有聊天历史的助手续改 |
| 怎么算通过 | 原作和存档保留，两个预览各自可辨。新助手能找到目标作品，重开后地址和当前摘要一致，实际操作能看到本次改动 |
| 阻塞与可继续项 | Windows 和独立助手接手待验。[IPS 与 TN 实机复验](PLAN.md#屏驱与分区复验)另列，M1 服务作品仍受限 |
| 本轮不做 | 不自动下载新驱动覆盖已锁定版本，不把电脑服务承诺为掌机能力。设备操作和公开作品发布分别确认 |

## 换会话怎样恢复

1. **先看实际版本。** 在本地运行 `git status --short --branch`、`git log -3 --oneline --decorate`。离线包读 [VERSION](VERSION) 并记录包摘要。旧标签里的接力表只描述当时状态。
2. **只读当前任务。** 看上表、[计划](PLAN.md)对应小节和[工作记录](WORKLOG.md)末条。方向不清再查[长期目标](GOAL.md)和相关决定。现场与记录不一致时先比对具体差异，保留未提交修改。
3. **从第一项未验证的动作继续。** 先确认当前需求仍然有效，报告正在做什么、上次证据和本次停止条件。已有结果可复用，不因更换助手重跑全部步骤。
4. **完成一小步或准备暂停时写回。** 在本页更新目标、证据、阻塞和下一步，在工作记录末尾追加检查点。若中断，留下分支、已提交基线、未提交文件及可恢复的第一条命令。没有推送或发布授权时只做本地记录。

可直接给下一位助手的指令

```text
继续维护 AICookie-Demoday。先读 AGENTS.md 和 iterations/README.md 的当前接力，
对照本地版本、PLAN.md 对应小节与 WORKLOG.md 末条。只推进当前一条路径。
保留已有修改，完成或暂停前写回证据、未验证项和下一步。
```

## 版本档案

每个已发布版本对应一个固定 Git 标签。候选保留 `iterations/CANDIDATE`，正式发版时移除并同步版本记录、模块组合与标签链接。查看[各模块版本与配套关系](MODULES.md)，作品和 Launcher 另记版本。

| 版本 | 改了什么 | 取得同一版 |
| --- | --- | --- |
| [v0.3.0](v0.3.0.md) · 2026-12-26 | 电脑联网、小存档、预览核对和 SDK 版本锁 | [源码](https://github.com/AICookie-Go/AICookie-Demoday/tree/v0.3.0) · [ZIP](https://github.com/AICookie-Go/AICookie-Demoday/releases/download/v0.3.0/AICookie-Demoday-v0.3.0.zip) · [发布页](https://github.com/AICookie-Go/AICookie-Demoday/releases/tag/v0.3.0) |
| [v0.2.1](v0.2.1.md) · 2026-12-26 | 1.2.1 IPS 与 TN 屏参独立，按硬件重编与检查旧包 | [源码](https://github.com/AICookie-Go/AICookie-Demoday/tree/v0.2.1) · [ZIP](https://github.com/AICookie-Go/AICookie-Demoday/archive/refs/tags/v0.2.1.zip) |
| [v0.2.0](v0.2.0.md) · 2026-12-24 | 仓内 M1 V1.1 Game SDK、单文件独立应用构建、模块版本记录 | [源码](https://github.com/AICookie-Go/AICookie-Demoday/tree/v0.2.0) · [ZIP](https://github.com/AICookie-Go/AICookie-Demoday/archive/refs/tags/v0.2.0.zip) |
| [v0.1.1](v0.1.1.md) · 2026-12-24 | 长期建设方向、版本顺序、任务中断恢复与记录检查 | [源码](https://github.com/AICookie-Go/AICookie-Demoday/tree/v0.1.1) · [ZIP](https://github.com/AICookie-Go/AICookie-Demoday/archive/refs/tags/v0.1.1.zip) |
| [v0.1.0](v0.1.0.md) · 2026-12-24 | 按任务开始创作、检查本机环境、分开构建与预览、保留交接信息 | [源码](https://github.com/AICookie-Go/AICookie-Demoday/tree/v0.1.0) · [ZIP](https://github.com/AICookie-Go/AICookie-Demoday/archive/refs/tags/v0.1.0.zip) |
| [编号前的记录](../docs/CHANGELOG.md#创作者仓库首轮迭代) | 最初导入、单文件工作台、示例与行为回放 | [基线 71262a7](https://github.com/AICookie-Go/AICookie-Demoday/tree/71262a7066558f1f670c82a0bdf32a9ba0cfa472) |

## 查看和切换版本

- 读 [VERSION](VERSION)，或运行 `python3 tools/creator.py version`。Windows 可用 `py -3`。没有 Git 和编译器也能查版本。
- 要复现问题，另记 `git rev-parse HEAD`、本地改动或 ZIP 摘要。`main` 会继续前进，活动和复测请用指定标签。
- 在新版本的工作目录中使用 `python3 tools/creator.py capabilities` 查看电脑和掌机的区别。
- 升级或回到旧版时，先[备份个人作品](../docs/development/project-handoff.md)，在新文件夹解压目标版本，复制一份作品验证。保留原目录。仓库 ZIP 不含你的 `ideas/`。

## 维护者怎样发布下一版

1. 从[计划](PLAN.md)选择一个用户目标，先复现，记录它关联的 R 或 S 编号。保留其他任务的原编号和验证结果。
2. 在独立分支改动。兼容修复递增末位，增加能力递增中位，破坏兼容性时先提供迁移说明。版本号采用 `主版本.次版本.修订号`。
3. 核对[模块版本与依赖](MODULES.md#改动一个模块时)，更新仓库 `VERSION`，按[模板](TEMPLATE.md)新增单独的 `vX.Y.Z.md`。同步本页、[工作记录](WORKLOG.md)、首页、[变更索引](../docs/CHANGELOG.md)和计划。新版本留新记录，旧版本按标签查原文。
4. 执行[仓库回归](../docs/development/ci/CI-validation.md)，从干净 ZIP 走通目标场景及一条相邻路径。对照上版，列出实测、未测和遗留问题。
5. 经授权将同一提交同步到主分支和同名 Git 标签，核对远端版本、工作流与下载包。已发布标签保持不动。发现问题发布修订版。

普通作品修改无需阅读本目录或更新版本号。
