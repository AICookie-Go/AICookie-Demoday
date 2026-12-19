# AICookie 创作者仓库 · AI Agent 必读入口

> 本文件是本仓库**唯一强制入口**。任何 AI 辅助开发都先读这里，再按下方**任务路由表**只加载当前任务需要的文档——**不要默认通读所有 README**。

## 一、12.20 活动模式

**现场创作**　收到现场链接或开发游戏的请求时，按 [LIVE.md](LIVE.md) 先读开发指南及[掌机驱动与玩法约束](docs/hardware-design/AI_HARDWARE_DEVELOPMENT_GUIDE.md)，对照规格、键位、模板与 SDK 接口。优先用作者的现有作品或指定目录。只有新作品未指定位置时，才在活动工程执行 `python tools/workshop.py init`，默认使用 `my-game/`。允许使用自己的本地文件夹、云端工作区或个人 GitHub 公开或私有仓库。保留已有文件，不擅自搬动、上传、推送或更改可见性。

已有想法直接开发，没想好时给几个点子让作者选。写代码前把屏幕布局、可用键和资源取舍记入作品 README。用活动工程的 C、LVGL 和 SDK 开发，保留板级驱动。默认目录运行 `python tools/workshop.py build`，个人云端加 `--cloud`。自选目录按 [LIVE.md](LIVE.md) 绑定实际源文件，用现有入口编译，跳过会切换到 my-game 的脚本。把源码和固件的实际位置告知作者，交给本人在网页模拟器试玩。现场不重复会前准备。

正面四个动作键从右到左为 A、B、Y、X，电脑键盘按同名字母。界面、玩法说明和按键提示使用同一套名称。A 确认，B 返回。计数模板中 Y 预留，X 换色。编写玩法使用 `INPUT_KEY_A`、`INPUT_KEY_B`、`INPUT_KEY_Y`、`INPUT_KEY_X`，不要按位置重排枚举值。

### 仅供会前准备

收到会前准备任务时按 [START.md](START.md) 执行以下步骤。现场只有实际缺少工具或工程时才回到[会前指南](https://aicookie-play.ethanc2025.chatgpt.site/guide/)处理。

1. **AI 自行判断并只选一处编译。** 核对终端实际位置、工作区读写、工具版本、下载与保存能力。尊重本人已选方案，优先复用已有可用工程。两边均可直接用时优先本机。两边都为空时，有可安装依赖、编译和取回文件的个人云端就优先用它，只有本机终端就用本机。说明依据，无需让新手判断技术选项。若当前窗口只能聊天，说明所需的执行权限，别声称已检查另一台电脑。
2. **按需准备。** 先只读检查，再按[环境准备](docs/development/engineering/environment-setup.md)操作。安装前说明范围、位置和预计下载量，获得本人同意。开通付费资源或上传个人源码前也要本人确认。不要修改全局配置、删除缓存、覆盖现有工程或两边都安装。
3. **本机。** 用已有 Python 3 运行 `python3 tools/check_env.py` 或 `py -3 tools/check_env.py`。先核对 PATH 和已有工具。在已激活的 ESP-IDF 6.0.1 环境下运行 `python tools/new_play.py --list`。没有已有玩法且需新建时用 `python tools/new_play.py cookie-catch`，切回已有模板用 `python tools/new_play.py --select cookie-catch`。用 `python tools/preview.py --build --no-open` 编译。
4. **个人云端。** 云端搭建范例只提供 Codex，其他平台由本人和自己的 AI 按平台要求自行配置。在激活 ESP-IDF 的云端终端运行 `bash tools/cloud.sh`。成功后提供可取回的 `preview/s3-sim-merged.bin`。仅提供云端路径时要说明下载方法，取不回就明确标注。不要声称能自动刷新本机浏览器。
5. **本人确认。** 会前测试计数器时核对 A 加一、B 清零并改成加二。已有个人作品只验证约定的可见变化。保留源码和最新镜像，编译、网页加载和实体键盘分别报告。没有确认的写待验证。活动不做推送、烧录或硬件门禁。掌机约束同样适用于现场开发。正式上板验收另外进行。

## 二、项目与安全基线

- 目标：**ESP32-S3**（带 PSRAM），**外挂 16 MB Flash**，屏幕 **320×240 横屏 SPI**，按键 **11 键**（开关机 1、四向 4、A、B、Y、X 各 1、侧键 2），音频为 ES8311 类 Codec + ≥2 W 功放。板型细节以 `docs/hardware-design/specifications.md` 为准；该页提供当前公开硬件规格。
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
