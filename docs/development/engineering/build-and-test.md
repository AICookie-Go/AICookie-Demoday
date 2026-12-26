# M1 构建与测试

**先检查作品能力。** 使用 [`play_services.h`](../services.md) 的作品目前限电脑体验。构建工具会在探测 IDF 前停止。保留源码和存档，等掌机服务接入后再打包。

已有作品源码，想得到 Launcher 可用的独立应用候选时，从这里开始。只预览现成镜像请直接看[已有 BIN](simulator-testing.md#预览已有-bin)。仅做电脑试玩请回到[作品验证](../behavior-tests.md)。

**首次出包、换机或缺工具**　先看[固件环境准备](environment-setup.md#先检查现有环境)。已有可用环境时直接构建，命令会自行检查 SDK 和 IDF。本版已带 [Game SDK](../../../sdk/m1/README.md)，单文件默认面向 WLX-TMDCJ-M1 V1.1 和 ESP-IDF 6.0.1，不能跨用 V1.0 的引脚配置。

## 生成独立应用

**先查[硬件组合](../../../sdk/m1/README.md#选包表)。** 以下示例仅适用 1.2.1 IPS。旧作品请先读[升级指引](../../../IPS.md)。

1. 在工程根目录选定实际的 `ideas/*.c`。如目标有歧义，再运行 `python3 tools/creator.py list`。有试玩记录时比对源码 SHA-256，版本已变就保留变更、说明差异。不要自动切回示例、要求重做作品或重复试玩。
2. 以下命令**二选一**，用实际作品路径替换示例。Windows 用 `py -3`。只编译可信、自包含的单个 C 文件。若只想验证构建链路，直接使用仓内秒表。

**只生成 BIN**　不要求安装固件面板、运行时或连接设备。

```sh
python3 tools/m1_play/flow.py build --hardware m1-121-ips --source examples/original/stopwatch.c
```

**用户同时要求构建和预览**　固件预览工具目前另需提供。生成 BIN 成功以后才进入预览。若已执行上面的命令，直接用已有 BIN 预览，不要再编一次。

```sh
python3 tools/m1_play/flow.py build --hardware m1-121-ips --source examples/original/stopwatch.c --preview --open
```

## 核对本次结果

| 看到的结果 | 如何处理 |
| --- | --- |
| 预检返回缺项，尚未编译 | 按[对应缺项](environment-setup.md#先检查现有环境)处理。继续原请求，保留已有源码和当前可用试玩 |
| 已打印工程位置，编译失败 | 查看本次工程的 `build.log` 首个有效错误。工具故障回环境页，源码错误只修对应作品。旧文件不能当成本次产物 |
| 构建成功 | 取本次 `Project` 目录下的 `build-report.json` 和 `game0/build/authored_play.bin`。核对 `source_sha256`、`file`、`bytes`、`sha256` 和 `partitions_sha256`，确认 `target` 为 `esp32s3`。应用仍待上机验收 |
| 已出包，只有预览失败 | 即使组合命令退出码非零也保留已核对的 BIN 和报告。修复缺件后转[预览已有 BIN](simulator-testing.md#预览已有-bin)，无需重新构建 |

默认输出在用户目录 `.aicookie/plays/` 下，每次使用新工程。需要独立复核摘要时，macOS 用 `shasum -a 256 "实际文件"`，PowerShell 用 `Get-FileHash -Algorithm SHA256 "实际文件"`，分别核对源码与 BIN。仅向创作者交付本次应用、路径与验证结果。容量限制还需核对[平台规则](../../platform/内容包格式与上架.md)和实际 Launcher。禁止用根目录练习镜像代替，忽略通用的整机烧录提示。到此结束，安装和公开发布另需授权。

### 同一份源码怎样对上版本

使用随仓套件时，查看 `build-report.json`。根目录下运行 `python3 tools/creator.py version` 可核对当前仓库的四个版本。

| 字段 | 怎么看 |
| --- | --- |
| `toolkit_version`、`game_sdk_version`、`m1_play_version`、`play_runtime_version` | 仓库、Game SDK、M1 构建工具和玩法运行模块的版本，按[版本对照表](../../../iterations/MODULES.md)复查 |
| `hardware`、`panel`、`panel_model`、`layout` | 本次选择的硬件、屏型、屏型号和分区方案 |
| `lcd_verified`、`lcd_init_sha256` | 完整屏参表摘要已在应用中核实。仍需目视验收 |
| `board`、`launcher_reference` | 目标板型与参考 Launcher。实际掌机的板号和 Launcher 需另查 |
| `partitions_sha256`、`partition_sector_sha256` | 分区 CSV 和生成的分区扇区各自的摘要。以后者与套件参考值比对，两种文件的摘要不能互相替代 |
| `app_version` | `dev-` 加源码 SHA-256 的前 12 位和硬件配置名，便于辨认开发中的作品。只改 SDK 或编译参数时该值可能不变，区分实际产物用完整 BIN 摘要 |

### 怎样算完成

- 核对源码摘要与作者确认的文件一致，并确认产物在本次生成目录中。记录[模块版本](../../../iterations/MODULES.md)、板型、实际字节数、摘要和未验证项。仓内联调套件采用 2,400,000 字节预算。
- `build: NOT RUN` 表示还未编译。只有源码 ZIP 时，说明“源码已备份，掌机固件未生成”，保留原任务。构建通过但预览缺件时，照常交付 BIN 和报告。
- 仓内联调只生成独立应用，未做真机验收。不要调用 `confirm`，也不要执行通用 `app-flash` 或整机写入提示。

## 根目录练习与仓库检查

仅在明确维护仓库或 LVGL 练习工程时查看。这里的命令不会把个人作品打包为 M1 应用。缺 IDF 时可[单独检查](environment-setup.md#单独检查-esp-idf)。

| 命令 | 实际覆盖 |
| --- | --- |
| `python3 tools/creator.py check examples/original/glow.c` | 主机编译和链接该文件，返回源码摘要，不启动作品 |
| `python3 tools/aicookie.py test` | 根目录配置、主机测试、引脚和文档等静态检查 |
| `python3 -m unittest discover -s tools/m1_play` | 原有 WorkBuddy 工作流回归，含本机回环测试和模拟串口夹具。完整用例需要类 Unix 环境 |
| `python3 tools/aicookie.py list` | 核对根 LVGL 工程选中的入口 |
| `python3 tools/aicookie.py build` | 激活 ESP-IDF 6.0.1 后构建当前练习，核对 Xtensa ELF，生成练习镜像与报告 |
| `python3 tools/aicookie.py verify` | 对比镜像及已有报告，排查源码入口切换后误用旧包 |

兼容 `bash tools/validate.sh --static` 与 `bash tools/build_all.sh`。脚本会复用匹配配置的构建目录。版本或配置变更时按诊断保留旧产物后再重配。构建报告位于 `build/practice-report.json`。报告不证明真机通过，练习产物均不可安装至 M1。

构建、主机、交互、设备结果分列。静态检查没有验证中文字形覆盖、全部禁用接口、平台审核或设备行为。

### 输出路径导致构建停止

本机 macOS 与 ESP-IDF 6.0.1 在指定含中文的输出目录时曾报 `cannot read spec file ... picolibc.specs`。若命中同一错误，保留原作品和日志，只用 `--out` 另选一个仓库外、尚未创建、无空格的纯英文短路径。作品源码仍可保留在原目录。
