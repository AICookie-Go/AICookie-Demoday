# AICookie 工程协作

README 的复制框只供创作者使用，不递归执行。不自动更新仓库。只咨询时不启动工程。创作需求为空时先问想做什么，有明确要求就直接落实。

**按当前进度接手。** 新会话从本地 [README 入口表](README.md#我从哪里开始)选择与用户目标匹配的一行，已有工程无需再走首次引导。只取该步骤缺少的上下文。同一会话目标未变时沿用已有结果。遇到环境或工具故障，仅修复阻塞的环节，再回到原任务。允许独立完成的步骤继续做。反馈时说明已完成的阶段、作品版本、证据与下一步，不能把预检当作构建成功。

## 按任务选择

| 任务 | 需要的上下文 |
| --- | --- |
| 续改指定作品 | 先看该文件及当前改动。保留未要求改变的界面、按键和规则。涉及接口再查 [play.h](tools/m1_play/open/play.h) |
| 新建作品或大改交互 | [原创技能](skills/m1-create/SKILL.md)和 [play.h](tools/m1_play/open/play.h)。只在作者要求改编时复制示例 |
| 修改原有双轨飞行关卡 | [m1-flight](skills/m1-flight/SKILL.md)，其他飞行创意按新作处理 |
| 加资源、语音、联网、存储或传感器 | 查[能力表](docs/sdk.md)和实际实现，区分现成接口、测试数据和待开发能力 |
| 原生工程、第三方 SDK、组件或 LVGL | [工程技能](skills/play-develop/SKILL.md)及对应组件。单文件约束仅适用于快速创作 |
| 首次准备、换机、工具异常 | [环境技能](skills/play-setup/SKILL.md)，按目标查[环境教程](docs/development/engineering/environment-setup.md)，由助手执行授权范围内的补缺和复验 |
| 生成 M1 BIN，或构建并预览 | [构建技能](skills/play-build/SKILL.md)，先按目标检查。构建不依赖面板。优先使用[随仓库交付的套件](sdk/README.md)，缺件时不要要求作者搜集三个路径 |
| 已有 BIN，只做预览 | 直接读[预览入口](tools/m1_play/README.md#预览已有-bin)，跳过 SDK 和编译，不要求作者提供源码 |
| 上机、排障、归档或贡献 | [按需选技能](skills/README.md)。M1 用[匹配工程](tools/m1_play/README.md)，根目录练习包禁用于 M1 |

## 本地作品

- 先保护已有修改。Git 工程看 `git status --short --branch`。离线包直接看目录。`ideas/` 默认被忽略，未指定作品才用 `python3 tools/creator.py list` 查找。目标有歧义时先确认。编辑旧作前在本地保留可恢复副本，不覆盖其他作品。
- 首次准备、换电脑或工具异常才检查环境，无 Python 时从原生脚本开始。源码试玩检查用 `python3 tools/creator.py doctor`。复用已有结果。不要求全局安装技能。命令从根目录运行，Windows 可用 `py -3`。
- 先审查源码和依赖。只编译用 `python3 tools/creator.py check ideas/my-play.c`。已有[行为用例](docs/development/behavior-tests.md)时用 `test` 替代 `check`，只验证受影响的动作。试玩用 `python3 workbuddy.py ideas/my-play.c`，替换实际文件名。仅重启自己确认的进程。
- 交代路径、版本、操作、实际结果和未测项。主机回放和浏览器反馈分开记录。普通创作停在本机。系统安装、上传、Git 推送、设备操作和公开发布分别依授权执行。

维护公共工具时运行 `python3 tools/aicookie.py test` 和相关测试。涉及根固件再按[工程说明](docs/development/engineering/build-and-test.md)构建。
