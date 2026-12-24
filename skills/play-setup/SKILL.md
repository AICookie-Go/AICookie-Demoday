---
name: play-setup
description: 首次使用、换机、首次准备 M1 或工具失效时，按目标发现、复用、按授权补齐并验证环境。已正常工作的日常续改跳过。
---

# 准备环境并恢复原任务

读[工程规则](../../AGENTS.md)。确认当前目录、操作系统、架构、终端和本地或远程执行位置。保留已有作品和其他工具版本。只读[环境教程](../../docs/development/engineering/environment-setup.md)中本次目标、系统和故障对应的章节。已有本次有效结果就复用。

| 作者的目标 | 由助手执行 | 判断依据 |
| --- | --- | --- |
| 本机源码试玩 | macOS 或 Linux 用 `bash tools/setup-host.sh`，Windows 用 `powershell -NoProfile -File .\tools\setup-host.ps1`。Python 已就绪也可直接执行 `python3 tools/creator.py doctor` | `local_requirements_found` 为真且探针编译、链接、运行都通过。浏览器首屏和输入另验 |
| M1 出包 | `python3 tools/m1_play/flow.py doctor --target build` | 仓库内 SDK 与 ESP-IDF 分开检查。只检查到版本、目录或配置文件都不等于构建通过 |
| 预览已有 M1 BIN | `python3 tools/m1_play/flow.py doctor --target preview` | 面板和运行时均通过预检。跳过 IDF。实际加载另验 |
| 根工程练习 | `python3 tools/aicookie.py doctor --activate` | 仅适用于练习工程，禁止拿练习包代替 M1 |

Windows 上用已验证的 `py -3` 或 Python 解释器替换 `python3`。缺少 Python 时由助手按教程准备，先查已有安装和系统占位命令。仅要求诊断时不安装、不改配置。

## 怎样处理缺项

1. 优先复用。PATH 缺命令时检查本机安装记录及标准目录。M1 命令会在子进程中复用 IDF，避免在另一个已退出的终端中单独激活。不扫描整个磁盘。
2. M1 先核对仓库内 [SDK](../../sdk/README.md) 和实际版本。默认不需要环境变量。旧覆盖失效时仅在本次调用取消。官方套件尚未交付时明确报告缺项，保留源码试玩，避免为受阻的构建先下载数 GB 的工具。不要让用户提供三条绝对路径，也不要给旧 SDK 打补丁。
3. 缺少公开工具时，说明来源、影响及必要权限。按现有授权选择教程中的安装方式并执行，尽量只请用户处理系统弹窗。只补缺项，保留已有版本、缓存和代理。断网后按教程恢复，遇到权限阻塞说明所需的最小操作。不得索取私密凭据、设备备份或私有 SDK。
4. 同一目标重新检查。通过后主动回到原作品，试玩走[原创技能](../m1-create/SKILL.md)，构建或预览走[构建技能](../play-build/SKILL.md)。只缺面板时保留独立出包能力。分开报告环境、源码试玩、固件和真机结果。
