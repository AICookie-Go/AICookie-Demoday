# AICookie 创作者仓库 · AI Agent 必读入口

> 本文件是本仓库**唯一强制入口**。任何 AI 辅助开发都先读这里，再按下方**任务路由表**只加载当前任务需要的文档——**不要默认通读所有 README**。

## 一、12.20 活动模式

每人独立创作，要求仅为圣诞元素和游戏。先读 [START.md](START.md) 并从已完成的步骤继续。每次只提示下一步。编译只选参与者自己的本机或个人云端。先复用已经能跑的环境。尚未选定且没有可用环境时，说明本机首次下载量、个人云端的账号和额度要求，让本人选择。禁止因缺少本机工具而自动安装整套 SDK、修改全局配置、开通云资源或上传源码。网页试玩无需安装。

用户已在云端开发容器中时，等待 postCreateCommand 完成，修改前检查已有作品。后续用 `bash tools/cloud.sh` 重新构建，只交付 preview/s3-sim-merged.bin 和源码供用户下载。云端无法直接刷新用户的本机文件夹。以下本机命令仅在本人选择本地工作区时使用。

1. 不限 AI 工具。仓库的 skills 目录是按需参考，活动不要求安装任何特定客户端、额外技能或社区账户。优先在本机用已有 Python 3 运行 `python3 tools/check_env.py` 或 `py -3 tools/check_env.py`。按[环境准备](docs/development/engineering/environment-setup.md)复核候选和缺项。仅 PATH 缺失时先复用现有工具。安装前说明下载量和用途，获同意后只补缺项，目标限定 esp32s3。不要因编译失败而删除缓存或重装整个 SDK。
2. 在已激活的 ESP-IDF 6.0.1 环境下执行 python tools/new_play.py --list。只有创建新玩法时才用 python tools/new_play.py cookie-catch。用 --select NAME 恢复已有入口。保留作者改动。
3. 执行 python tools/preview.py --build。已有网页使用 --build --no-open。浏览器首次读取目录需本人授权。仅在构建成功且 preview/s3-sim-merged.bin 更新后报告可加载。首轮验收为计数器 X 加一、Z 清零、C 换色。修改后必须核对一处可见变化。
4. 活动范围到本机网页试玩为止，不要求绑定、上传、推送、烧录、硬件门禁或询问是否刷机。单独报告编译、网页加载、实体键盘和真机状态，没验的写未验证。不得用模拟器镜像刷机。以下硬件约束仅供独立的正式硬件任务参考。

## 二、项目与安全基线

- 目标：**ESP32-S3**（带 PSRAM），**外挂 16 MB Flash**，屏幕 **320×240 横屏 SPI**，按键 **11 键**（开关机 1、四向 4、A 1、B 1、辅助 2、侧键 2），音频为 ES8311 类 Codec + ≥2 W 功放。板型细节以 `docs/hardware-design/specifications.md` 为准；该页提供当前公开硬件规格。
- **真机是 S3。** 唯一交付目标是 S3，用 **ESP-IDF 6.0.x**（6.0.1 自带 `xtensa-esp32s3-elf` 工具链）。正式硬件交付的组件改动需要通过 `./tools/build_all.sh`，它会校验 ELF 架构（S3 = Xtensa），防止编错目标却报成功。
- **上游权威页优先**：`docs/hardware-design/specifications.md` 提供当前公开硬件规格。与上游冲突时以上游为准；上游未定义的硬件细节**先问作者，不要猜**。
- 分区表保持最小：NVS + PHY + 一个 factory 应用。派生玩法可自行改布局，但**必须验证结果表**；不要把产品专属分区变成强制模板契约。
- 玩法核心只通过**官方模板/SDK** 与硬件打交道，不直接操作寄存器、不按固定地址读写闪存。
- **保留作者已有改动**：Git 工程开工先运行 `git status --short --branch`，ZIP 工程先检查已有文件。绝不覆盖或清理无关文件。
- 烧录新固件**不要求**先备份设备原有固件；但合并烧录可能重置已存数据，且不代表获得全片擦除授权。见 `docs/development/engineering/firmware-layout.md`。
- **硬件事实优先级**：产品规格 / 实测 > 板型配置头文件 > BSP 头文件与实现 > 硬件指南 > README 与示例。缺少定义的硬件细节**先问作者，不要猜**。
- 派生玩法**必须自行重新设计 UI**：禁止沿用官方示例的菜单、页面或界面外壳；改名、换色、加一个功能页都不算重新设计。模板接口与非 UI 逻辑可复用。
- 按键回调必须非阻塞；音频、存储、联网等慢操作放工作任务。
- 玩法退出前，先停掉所有可能访问 UI 的任务/定时器/回调，再销毁页面。
- 中文字体：默认 Montserrat 无中文字形，UTF-8 与编译通过都**不能**证明能显示。上中文前按字体检查清单验证字形覆盖与真机渲染。
- **不得提交**凭据、设备二维码密钥、私钥、个人数据或未脱敏日志。
- 每个维护中的 Markdown 文档：默认 `.md` 用中文即可（一期不强制双语）；如需双语，配 `.zh_CN.md` 并保持双向链接。

## 三、任务路由表

| 我要做什么 | 先读 |
|---|---|
| **任何代码改动** | `docs/development/ai-guide.md`、相关头文件与邻近实现 |
| 玩法开发流程 / 核心技能准备 | `skills/README.md`；按需读取，不要求安装 |
| 环境准备 / 缺工具链 | `docs/development/engineering/environment-setup.md` |
| 板型、按键、屏幕、音频、NFC | `docs/hardware-design/specifications.md`、`docs/hardware-design/AI_HARDWARE_DEVELOPMENT_GUIDE.md` |
| 示例玩法 / 菜单 | `docs/reference/README.md`、`main/` 下示例实现 |
| 中文字体 / 缺字 | `docs/development/engineering/coding-conventions.md`（中文字体检查清单） |
| Wi-Fi 配网 / 蓝牙绑定 | `docs/development/engineering/wifi-provisioning.md` |
| 构建、测试、包体、分区 | `docs/development/engineering/build-and-test.md`、`docs/development/engineering/firmware-layout.md` |
| **玩法规范（能做什么/不能做什么/怎么上架）** | `docs/platform/玩法规范.md`、`docs/platform/分层判定表.md` |
| 上传、审核、下发 | `docs/platform/上传审核与下发.md` |
| 交付与真机验收 | `docs/development/release/交付与验收.md` |
| Fork 与分支模型 | `docs/fork-guide.md` |
| CI 流程 | `docs/development/ci/` |
| 文档约定 | `docs/contribution/doc-conventions.md` |
| 提交或 PR | `docs/contribution/commit-and-pr.md` |

> 产品总览与文档索引见 `docs/README.md`。AI 开发的详细工作流（上下文建立、事实来源、应用/BSP 边界、运行时不可破坏规则、素材放置、交付格式）见 `docs/development/ai-guide.md`。

## 四、正式硬件任务的验证与交付

迭代时跑最小相关检查，交付前跑完整门禁：

```bash
./tools/validate.sh --static    # 仓库规则 + 主机测试 + 玩法规范检查
./tools/validate.sh --firmware  # S3 固件构建 + 包体校验
./tools/validate.sh             # 完整门禁
./tools/build_all.sh            # 单独跑固件编译（含 ELF 架构校验）
```

完整门禁需要已激活的 ESP-IDF 环境；`build_all.sh` 自带各目标的 PATH/venv，换机器只改它顶部的路径常量。**不要把构建成功描述成硬件验收。** 最终交付必须分别报告：

```text
Build: PASS / FAIL / NOT RUN
Host tests: PASS / FAIL / NOT RUN
Device tests: PASS / FAIL / NOT RUN
Unverified: 仍需板卡、仪器或用户确认的事项
```

仅在用户另行发起正式硬件任务且板型已核实时，**主动询问是否烧到设备测试**，不要等发布请求。未检测到设备时，请作者开机并用数据线连电脑 USB。**检测到设备不等于获得烧录授权。**

提交与推送仅在用户要求或当前工作流明确要求时进行。普通玩法与文档 PR **不要**改 `docs/CHANGELOG.md`；在 PR 描述里说明用户可见行为、兼容性与发布影响。

## 五、文档索引

- 开发指南：`docs/development/README.md`
- AI 技能：`skills/README.md`
- 硬件资料：`docs/hardware-design/README.md`
- 平台规范（玩法规范 / 分层判定表 / 上传审核）：`docs/platform/README.md`
- 参考（经验与档案）：`docs/reference/README.md`
- 协作规范：`docs/contribution/README.md`
- 变更记录：`docs/CHANGELOG.md`
