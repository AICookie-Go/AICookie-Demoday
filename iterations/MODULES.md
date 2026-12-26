# 仓库与模块版本

[当前接力](README.md#当前接力) · [各版下载](README.md#版本档案) · [架构与依赖](../docs/architecture.md) · [发布步骤](README.md#维护者怎样发布下一版)

**复现整套环境，选仓库版本。排查某个模块，先核对它的版本。** 同一个数字在不同模块中含义独立。作品、板型、Launcher 和 ESP-IDF 各有自己的版本。

在本地工程根目录执行 `python3 tools/creator.py version`，Windows 可用 `py -3`。在 ZIP 中也可直接读取下表的版本文件。若使用外部套件覆盖默认路径，以实际参与构建的套件与本次报告为准。

## 模块入口

| 维护范围 | 版本文件 | 责任与依赖 |
| --- | --- | --- |
| [仓库与创作流程](../README.md) | [iterations/VERSION](VERSION) | 全仓组合、任务入口、试玩与交付约定 |
| [M1 Game SDK](../sdk/m1/README.md) | [sdk/m1/VERSION](../sdk/m1/VERSION) | 板级驱动、音频、默认配置和分区。模块内子目录沿用 SDK 版本。板型与编译约束见 [kit.json](../sdk/m1/kit.json) |
| [M1 构建工具](../tools/m1_play/README.md) | [tools/m1_play/VERSION](../tools/m1_play/VERSION) | 预检、工程生成、[作品接口与适配器](../tools/m1_play/open/README.md)、镜像校验和报告。构建使用匹配的 SDK 与运行模块 |
| [玩法运行模块](../main/play_runtime/README.md) | [main/play_runtime/VERSION](../main/play_runtime/VERSION) | 通用运行代码，随目标工程编译。变更需回归调用方 |
| [固件预览](../sdk/preview/README.md) | 尚未集成 | 仅有接入说明。交付面板与浏览器运行时后再独立编号 |

## 版本组合记录

| 仓库 | Game SDK | M1 构建工具 | 玩法运行模块 | 联调目标 |
| --- | --- | --- | --- | --- |
| [v0.3.0](v0.3.0.md) | [game-sdk-v0.2.0](../sdk/m1.lock.json) · Firmware `3b46158` | [m1-play-v0.4.0](https://github.com/AICookie-Go/AICookie-Demoday/tree/m1-play-v0.4.0/tools/m1_play) | [play-runtime-v0.1.0](https://github.com/AICookie-Go/AICookie-Demoday/tree/play-runtime-v0.1.0/main/play_runtime) | 沿用 v0.2.1 的四种硬件配置和 IDF 6.0.1。`play_services.h` 仅限电脑 |
| [v0.2.1](v0.2.1.md) | [game-sdk-v0.2.0](https://github.com/AICookie-Go/AICookie-Demoday/tree/game-sdk-v0.2.0/sdk/m1) | [m1-play-v0.3.0](https://github.com/AICookie-Go/AICookie-Demoday/tree/m1-play-v0.3.0/tools/m1_play) | play-runtime-v0.1.0 | [四组配置](../sdk/m1/README.md#选包表)，当前 1.2.1 IPS。实机待验 |
| [v0.2.0](v0.2.0.md) | [game-sdk-v0.1.0](https://github.com/AICookie-Go/AICookie-Demoday/tree/game-sdk-v0.1.0/sdk/m1) | [m1-play-v0.2.0](https://github.com/AICookie-Go/AICookie-Demoday/tree/m1-play-v0.2.0/tools/m1_play) | [play-runtime-v0.1.0](https://github.com/AICookie-Go/AICookie-Demoday/tree/play-runtime-v0.1.0/main/play_runtime) | WLX-TMDCJ-M1 V1.1、ESP-IDF 6.0.1、参考 Launcher 1.1.0。真机待验 |
| [v0.1.1](v0.1.1.md) 和 [v0.1.0](v0.1.0.md) | 未随仓提供 | 当时未独立编号 | 当时未独立编号 | 回查对应的仓库标签 |

Git 标签指向整个提交，模块链接打开该提交下的对应目录。单独取得一个目录可能缺少依赖。日常联调优先下载同一行的完整仓库，再核对各模块版本。旧作品可按[迁移说明](../docs/development/engineering/environment-setup.md#旧版工程如何升级)恢复。

## 同步 M1 驱动

M1 驱动、引脚、音频、屏参及分区由 AICookie-M1-Firmware 统一维护。Demoday 和 Workshop 各自选择 SDK 标签。Demoday 将公开文件保存在 [sdk/m1](../sdk/m1/)，[锁文件](../sdk/m1.lock.json)记录上游标签、完整提交和各文件摘要。创作者下载 ZIP 后直接使用，不需要上游账号、Git 或联网取驱动。

1. 在 Firmware 完成驱动改动及版本验收。维护者在该仓运行以下命令，目标为干净的 Demoday 工作区。第一条核对差异，确认后再执行第二条。示例使用首次接入的标签，升级时两条命令选同一个新标签。

   ```sh
   python3 tools/sync_sdk.py sync --tag game-sdk-v0.2.0 --target ../AICookie-Demoday
   python3 tools/sync_sdk.py sync --tag game-sdk-v0.2.0 --target ../AICookie-Demoday --write
   ```

2. 回到 Demoday，审查驱动和锁文件差异。运行 `python3 tools/check_m1_sdk.py` 离线核对，`python3 tools/aicookie.py test` 和现有静态 CI 也执行这项检查。遇到不一致先保留本地改动，再核实上游，不手改摘要。
3. 核对选包表、[模块版本与适配器](#模块入口)，按[本机复验步骤](../docs/development/ci/CI-validation.md)检查干净 ZIP 和目标硬件的独立应用。提交时一起保存驱动与锁文件。回退沿用同一流程，明确选旧标签。Workshop 保留自己的版本选择。

## 改动一个模块时

1. 核对该模块 README、版本文件、当前仓库版本及调用方。先记录旧组合，再动代码。目录缺失或版本不明时保留现场，不从板号猜测软件版本。
2. 仅调整有行为或接口变化的模块编号。兼容修复递增末位，新增能力递增中位，破坏兼容性时递增首位并写清迁移方法。只修订说明可沿用模块版本。每次对外发布仓库都保留独立的仓库版本记录。
3. 同步更新模块 README、适用范围、依赖与测试。新增独立模块时提供 README、VERSION 和[版本查询](../tools/module_versions.py)入口，增加测试。模块内部目录沿用所属模块编号并说明归属。
4. 为新组合在上表增加一行，保留旧行。在[本版记录](TEMPLATE.md)注明实际验证、未测项和恢复办法。用干净归档验证变更路径及上游调用，保留本次构建报告。
5. 按发布授权为新版本建立仓库标签和有变更的模块标签。未变化的模块沿用已有标签。检查标签指向的代码及版本文件，旧标签不移动。需要撤回时先回到完整的已验组合，再发修订版。

仓库标签采用 `vX.Y.Z`。构建工具和运行模块分别采用 `m1-play-vX.Y.Z` 和 `play-runtime-vX.Y.Z`。Game SDK 的 `game-sdk-vX.Y.Z` 由 Firmware 维护。上表中指向 Demoday 的旧 SDK 标签保留作历史复现。
