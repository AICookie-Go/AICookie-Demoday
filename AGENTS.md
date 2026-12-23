# AICookie 创作与工程协作

先识别作者在做什么，再选一条路径。默认在本机完成原创作品，保留作者写过的内容。使用当前检出的文档与技能，无需全局安装。Git 工程先检查 `git status --short --branch`，离线包先看已有文件和作品目录。

## 按任务选择入口

| 任务 | 先读 | 动手位置 |
| --- | --- | --- |
| 一句话创作、继续改自己的玩法、小工具 | [创作流程](create/index.md)、[m1-create](skills/m1-create/SKILL.md)、[头文件](tools/m1_play/open/play.h) | `ideas/<作品名>.c` |
| 用户明确要求改已有双轨关卡 | [m1-flight](skills/m1-flight/SKILL.md) | 指定标题和关卡数据，仅在配套环境验证 |
| 新增资源、按键、显示、音频、联网能力 | [接口清单](docs/sdk.md)、[组件](components/README.md)、[开发规范](docs/development/ai-guide.md) | 先确认宿主支持，再改所需接口与测试 |
| 维护根工程或 LVGL 练习 | [练习模板](templates/minimal-play/README.md)、[工程规范](docs/development/engineering/README.md) | `main/` 和 `components/` |
| 正式 M1 工程与设备验证 | [构建说明](tools/m1_play/README.md)、[交付条件](docs/platform/内容包格式与上架.md) | 独立、授权且版本匹配的 SDK 工作区 |
| 排错、开发环境、贡献或归档 | [技能索引](skills/README.md)、[协作入口](.github/CONTRIBUTING.md) | 对应文档与最小复现 |

## 交给创作者前

- 优先能操作的一小局。先确定首屏、第一次动作、反馈、目标和重开。用户给出了规则就按规则实现。重新设计玩法时重新组织画面和交互，保留明确要保留的内容。
- 首次使用 `python3 tools/creator.py doctor`。用 `list` 找已有作品，`new` 安全新建，`check` 记录主机编译结果及源文件版本。换工具时用 `python3 tools/creator.py handoff ideas/my-play.c` 生成带摘要的本地交接指令，替换成实际文件名。不要通过根目录固件模板来编译单文件作品。
- 避免阻塞。只使用已声明的接口，按位读取按键，按毫秒差推进。避免读写系统文件、私有存储和设备身份。新增依赖要说明来源、体积和离线影响。
- 只执行可信、审查过的源码。运行 `python3 workbuddy.py ideas/my-play.c` 时用实际文件名。保存修改后重启自己核实过的预览进程。只有看到新版交互才说试玩成功。
- 交付时分开报告源文件、主机编译、实际交互、固件构建、真机验证及未测项。没有验证的写“未运行”，失败给出第一处可处理原因。不要把上一个版本的结果带到新版本。

## 交付与贡献边界

练习包不可提交给 M1。个人作品默认保存在本机。登录、上传、指定设备安装、公开发布与 GitHub 提交分别依作者授权执行。不要在普通创作任务运行工程机夹具或恢复流程，不提交凭据、设备备份、业务数据及未经许可的素材。

公共工具改动运行 `python3 tools/aicookie.py test` 和关联的测试。涉及根固件时使用项目规定的 ESP-IDF 版本，构建并复核镜像。更多见[仓库结构](docs/architecture.md)。
