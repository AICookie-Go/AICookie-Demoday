# AICookie 工程协作

**先区分维护仓库与创作个人作品。** 继续仓库建设、做下一版或恢复中断的维护任务时，直接按[仓库维护](#仓库维护)接手。个人创作无需阅读迭代计划。

README 的复制框只供创作者使用，不递归执行。不自动更新仓库。只咨询时不启动工程。创作需求为空时先问想做什么，有明确要求就直接落实。

**按当前进度接手。** 新会话从本地 [README 入口表](README.md#我从哪里开始)选择与用户目标匹配的一行，已有工程无需再走首次引导。只取该步骤缺少的上下文。同一会话目标未变时沿用已有结果。遇到环境或工具故障，仅修复阻塞的环节，再回到原任务。允许独立完成的步骤继续做。反馈时说明已完成的阶段、作品版本、证据与下一步，不能把预检当作构建成功。

## 按任务选择

| 任务 | 需要的上下文 |
| --- | --- |
| 续改指定作品 | 先看该文件及当前改动。保留未要求改变的界面、按键和规则。涉及接口再查 [play.h](tools/m1_play/open/play.h) |
| 备份、迁移或换电脑 | 只按[作品交接](docs/development/project-handoff.md)核对版本、源码、素材和用例。已收到交接指令时先验证原文件，不新建同名作品 |
| 新建作品或大改交互 | [原创技能](skills/m1-create/SKILL.md)和 [play.h](tools/m1_play/open/play.h)。只在作者要求改编时复制示例 |
| 修改原有双轨飞行关卡 | [m1-flight](skills/m1-flight/SKILL.md)，其他飞行创意按新作处理 |
| 读取公开数据、缓存、保存进度 | 仅电脑试玩。按[服务技能](skills/play-services/SKILL.md)复用接口，先说明掌机侧限制 |
| 加资源、语音或传感器 | 查[能力表](docs/sdk.md)和实际实现，区分现成接口、测试数据和待开发能力 |
| 原生工程、第三方 SDK、组件或 LVGL | [工程技能](skills/play-develop/SKILL.md)及对应组件。单文件约束仅适用于快速创作 |
| 试玩示例或已有作品 | 直接用[已有文件](examples/README.md#看一份示例)。首次或缺工具才查[电脑试玩环境](docs/development/engineering/host-setup.md)。不新建作品，不读固件教程 |
| 只准备或诊断 M1 构建环境 | [环境技能](skills/play-setup/SKILL.md) → [固件环境](docs/development/engineering/environment-setup.md)。按诊断或安装的实际授权执行，报告结果即停 |
| 从选定源码生成 M1 BIN | [构建技能](skills/play-build/SKILL.md) → [构建与测试](docs/development/engineering/build-and-test.md)。首次或缺项才查[环境准备](docs/development/engineering/environment-setup.md)。只有明确要求预览时才继续预览 |
| 只预览已有 BIN | 直接去[固件预览](docs/development/engineering/simulator-testing.md#预览已有-bin)。不读编译教程，不要求源码或构建 SDK |
| 上机、排障、归档或贡献 | [按需选技能](skills/README.md)。M1 用[匹配工程](tools/m1_play/README.md)，根目录练习包禁用于 M1 |

**作者要给掌机打包时**　先查作品是否依赖 `play_services.h`。使用该头文件时仅支持电脑试玩，说明限制并保留原作，不安装 IDF 或删功能凑包。其他作品默认继续已经选定的单文件作品，先核对[主板、实物屏与分区](sdk/m1/README.md#选包表)，按 `--hardware` 和 `--source` 生成 M1 V1.1 独立应用。已明确 1.2.1 IPS 时用 `m1-121-ips`。旧玩法按[升级指引](IPS.md)取原源码重编，不替换旧 BIN。未知组合先核实，不能只按版本选屏。仓库已带 [Game SDK](sdk/m1/README.md)，无需寻找私有工程或预览器。先核对版本和板型，旧版缺件时按[升级步骤](docs/development/engineering/environment-setup.md#旧版工程如何升级)保留原作。未出 BIN 时明确受阻原因和恢复步骤。作者另要源码 ZIP 才做备份，备份成功后仍保留未完成的固件任务。联调包止于本地构建和校验。

## 本地作品

以下步骤只适用于新建、续改和源码试玩。用户只要求检查环境、出包或预览 BIN 时跳过。

- 先保护已有修改。Git 工程看 `git status --short --branch`。离线包直接看目录。`ideas/` 默认被忽略，未指定作品才用 `python3 tools/creator.py list` 查找。目标有歧义时先确认。编辑旧作前在本地保留可恢复副本，不覆盖其他作品。
- 首次准备、换电脑或工具异常才检查环境，无 Python 时从原生脚本开始。源码试玩检查用 `python3 tools/creator.py doctor`。复用已有结果。不要求全局安装技能。命令从根目录运行，Windows 可用 `py -3`。
- 先审查源码和依赖。仅在主机检查源码用 `python3 tools/creator.py check ideas/my-play.c`。已有[行为用例](docs/development/behavior-tests.md)时用 `test` 替代 `check`，只验证受影响的动作。试玩用 `python3 workbuddy.py ideas/my-play.c`，替换实际文件名。仅重启自己确认的进程。
- 交代路径、版本、操作、实际结果和未测项。主机回放和浏览器反馈分开记录。普通创作停在本机。系统安装、上传、Git 推送、设备操作和公开发布分别依授权执行。

- 续改后用本次打印出的地址查 `/status`，核对 `source_sha256` 和 `source_changed=false`，再验证本版一次独有操作。只停止本任务启动的进程。存档与断网测试用独立临时目录，不清理其他作品和作者数据。

## 仓库维护

1. 从 [iterations/README.md 的当前接力](iterations/README.md#当前接力)恢复，检查当前分支、提交、未提交改动或 ZIP 版本。换会话、历史被压缩时同样适用。旧对话摘要只作线索。
2. 只看[版本计划](iterations/PLAN.md)对应条目和[工作记录](iterations/WORKLOG.md)末条。涉及方向取舍再看[建设目标](iterations/GOAL.md)与有关决定。若证据冲突，先读实际代码与结果，保留他人的修改。
3. 按最新需求明确本次目标、要验证的结果和停止位置，从上次未完成处继续。计划中的能力、发布或设备动作不代表已实现或已授权。
4. 有实质进展或准备暂停时，把当前结果、未验项、阻塞与第一步恢复动作写回接力表，并在工作记录末尾追加检查点。不要等整轮结束才记录。原编号不变，改方向时说明原因和替代关系。不要记录个人源码、凭据和未脱敏日志。

仅在维护公共工具时运行 `python3 tools/aicookie.py test` 和相关测试。涉及根固件再按[工程说明](docs/development/engineering/build-and-test.md#根目录练习与仓库检查)构建。

涉及模块时核对[版本对应表](iterations/MODULES.md)和模块 README。[M1 驱动](iterations/MODULES.md#同步-m1-驱动)统一在 Firmware 维护，按标签更新本仓的 SDK 副本和锁文件。发布时按[版本步骤](iterations/README.md#维护者怎样发布下一版)新增独立记录，保留旧标签。排障时可用 `python3 tools/creator.py version` 确认工具链版本，另记实际提交号或 ZIP 摘要。
