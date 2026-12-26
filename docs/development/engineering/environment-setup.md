# M1 固件环境准备

**适用时机**　第一次准备 M1 出包、换机或构建工具报错。工具已就绪可直接到[构建与测试](build-and-test.md#生成独立应用)。只想玩源码请看[电脑试玩](host-setup.md)，手上已有 BIN 直接去[固件预览](simulator-testing.md#预览已有-bin)。

## 先检查现有环境

助手先确认正在操作创作者的电脑还是远端环境，记录系统、架构、终端、项目版本和当前改动。已有 Git 工程可运行 `git status --short --branch`，没有 Git 可用[源码 ZIP](../../offline.md)。保留 `ideas/`、原工程、其他版本的工具和代理设置。远端检查结果只能说明远端状态。

**只检查时不安装。** 需要安装时，先说明缺项、来源、影响范围及所需权限，按现有授权执行。只在必要时请创作者确认系统弹窗或授权。核验发行方和对应版本的签名或校验值，拒绝不匹配的包。不要写永久 PATH、覆盖其他工具链或降低系统安全策略。

[核对屏型与布局](../../../sdk/m1/README.md#选包表)后再选 `--hardware`，本页以 1.2.1 IPS 为例。v0.2.0 的旧包仅带 TN 参数。换屏按[原作升级](../../../IPS.md)在新目录重编。

单文件 `--source` 默认从仓库读取 [M1 V1.1 联调 Game SDK](../../../sdk/m1/README.md)，无需设置私有路径。先确认 `sdk/m1/VERSION` 在当前工程内，只有说明文件时先看[旧版工程如何升级](#旧版工程如何升级)。在仓库根目录运行下方检查。Windows 使用 `py -3` 或已验证的 Python。若缺 Python，先复用已有解释器，或按 [Mac](host-setup.md#macos) 或 [Windows](host-setup.md#windows) 的 Python 小节补齐，无需先跑源码试玩。

```sh
python3 tools/m1_play/flow.py doctor --target build --hardware m1-121-ips
```

这个命令只检查构建所需的两项，不启动面板、不出包。看 `checks.kit` 和 `checks.idf`，缺项时退出码为 2。不要因此清理已有环境。

| 实际结果 | 接下来做什么 |
| --- | --- |
| 两项均为 `FOUND`，`preflight_ok` 为真 | 只要求检查就报告结果。已要求出包且套件与工具版本匹配时，直接到[构建与测试](build-and-test.md#生成独立应用) |
| `kit` 为 `MISSING` | 先看 `source`。若是 `env` 或 `cli`，核对是否有过期的 `M1_KIT` 或 `--kit`，仅在本次调用取消失效覆盖后复查。若是 `repo`，核对套件目录和仓库版本，按下节恢复完整工程 |
| `kit` 为 `INCOMPATIBLE` 或 `DENIED` | 按 `detail` 分清局刷接口、像素转换、四槽分区或读取权限。保留旧 SDK。匹配版本待提供时说明具体缺件和受阻步骤，不自动修补驱动或索要私仓路径 |
| `kit` 可用，`idf` 为 `UNAVAILABLE` | 按下方顺序先复用或激活，再按授权补缺。若 IDF 可用、套件有误，只处理套件 |

## 旧版工程如何升级

1. 读 `iterations/VERSION`。v0.1.1 和 v0.1.0 未随仓提供 Game SDK。当前版本缺文件时，也按完整包恢复。不要从不同作品拼凑驱动或重装已有的 IDF。
2. [备份作品](../project-handoff.md#备份作品)，保留原工程。经授权从[版本档案](../../../iterations/README.md#版本档案)选择带 Game SDK 的固定版本，在新目录解压。不要覆盖旧目录或自动同步个人创作。
3. 复制选定作品的源码、用例和资源，核对摘要后重跑本页开头的检查。若目标是生成 BIN，两项通过后[构建原作品](build-and-test.md#生成独立应用)。若仍缺件，记录具体版本、缺项与未完成的固件任务，保留已有源码试玩。

普通单文件只检查 SDK 和 IDF。原双轨飞行关卡的 `--title` 另需原配套件，按[飞行示例说明](../../../skills/m1-flight/SKILL.md)处理。已有 BIN 只想预览时跳过这套流程。

## 单独检查 ESP-IDF

仅准备 IDF 或维护根目录 LVGL 练习时可运行 `python3 tools/aicookie.py doctor --activate`。查看 `practice_build` 和 `idf` 字段。该检查不能代替 M1 套件检查。仅维护练习工程时后续看[练习构建](build-and-test.md#根目录练习与仓库检查)。

## ESP-IDF 6.0.1 与 ESP32-S3

当前[探测工具](../../../tools/idf_env.py)读取根目录练习配置 [project.json](../../../project.json) 的 IDF 6.0.1。随仓 Game SDK 的目标同为 6.0.1。使用其他 SDK 时先核对兼容性。预检通过仅说明当前工具能找到符合探测条件的环境。若版本要求不同，保留已有安装，待匹配工具就绪后再构建。

以下仅适用于准备或修复 IDF 6.0.1。需要 Python 3.10 或更高，具体支持范围还取决于 EIM 版本和安装方式。优先使用匹配的独立 Python 环境。

### 查找与复用

1. 运行本次目标对应的检查。终端中找不到 `idf.py` 时，先查已选的 `IDF_PATH`、`IDF_TOOLS_PATH`、`IDF_PYTHON_ENV_PATH` 和已有安装记录。有乐鑫安装管理器 EIM 时运行 `eim list`。仅在标准安装目录或获授权的工作目录内查找，不遍历整盘。
2. 版本正确但未激活时，优先使用仓库的进程内检测。需要手动复核时，在 EIM 管理面板选择对应版本的 **Open IDF Terminal**，在其中运行 `idf.py --version` 并回到项目目录。支持 `eim run` 的版本还可用 `eim run "idf.py --version" v6.0.1`，末尾替换为 `eim list` 实际列出的标识。
3. 旧式 Mac 安装可在同一 shell 内执行下例。只对已确认为同一安装的目录使用这些路径，默认工具目录的安装不需要设置第一行。Windows 按 [Windows 激活方式](https://docs.espressif.com/projects/esp-idf/en/v6.0.1/esp32s3/get-started/windows-start-project.html)操作，不能在 PowerShell 直接照抄 Bash 命令。

```bash
export IDF_TOOLS_PATH="$HOME/.espressif-v6.0.1"
. "$HOME/esp/esp-idf-v6.0.1/export.sh"
idf.py --version
```

应识别到 `ESP-IDF v6.0.1` 和 ESP32-S3 所需的 Xtensa、CMake、Ninja。只看到安装目录或版本号时，仍须重跑对应目标的检查。激活只影响当前进程及其子进程。助手每次另开终端时需在同一次调用内恢复环境并执行目标命令。

### 确实缺少时安装

先估算可用磁盘空间，工具链及缓存可能占用数 GB。保留其他 IDF 版本，选择仓库之外可写、路径短且无空格的独立安装目录，避免将已有其他版本的源码目录作为新安装目录。

| 系统 | 缺少 EIM 时的操作 |
| --- | --- |
| [macOS 官方步骤](https://docs.espressif.com/projects/esp-idf/en/v6.0.1/esp32s3/get-started/macos-setup.html) | 按该页先检查主机依赖，已使用 Homebrew 时只补缺项。执行 `brew tap espressif/eim`，CLI 用 `brew install eim`，图形版用 `brew install --cask eim-gui`。没有 Homebrew 时可下载官方 EIM 并按指南补依赖 |
| [Windows 官方步骤](https://docs.espressif.com/projects/esp-idf/en/v6.0.1/esp32s3/get-started/windows-setup.html) | 在原生 64 位 PowerShell 中运行 `winget install Espressif.EIM-CLI` 或图形版 `winget install Espressif.EIM`。没有 WinGet 时使用官方 EIM 下载。根据工具提示补装 Git、Python 等缺项 |

**选择一条路线即可。** 图形版选择 **Custom Installation**，明确选择 `v6.0.1` 和 `esp32s3`，避免默认安装其他版本。命令行版先用 `eim --version`、`eim install --help` 核对本机支持的参数，再按 [EIM 命令说明](https://docs.espressif.com/projects/idf-im-ui/en/latest/cli_commands.html)执行。

```sh
eim install -i v6.0.1 -t esp32s3
eim list
```

安装结束后在对应环境重跑开头的目标检查。若只有根工程练习检查通过，仍需单独核对 M1 套件。练习固件和应用 BIN 不可互换。

### 网络异常、安装中断与恢复

| 情况 | 处理 |
| --- | --- |
| GitHub 或工具归档下载失败 | 先看 EIM 是否仍在重试。确认失败后可按[乐鑫镜像说明](https://docs.espressif.com/projects/idf-im-ui/en/latest/troubleshooting.html)使用下方单次命令，仅影响这次安装 |
| 组件下载失败 | 仓内联调套件已带单文件作品所需的 I2S 与 ES8311 适配。练习或外部套件可能另需取 LVGL 或音频组件。保留项目的依赖锁和可信缓存，核对[组件仓库与国内 CDN](https://docs.espressif.com/projects/idf-component-manager/en/latest/guides/faq.html)的访问情况，区分下载失败与编译失败 |
| 下载中断 | 记录报错、版本和已完成步骤，复查 `eim list`。保留已下载内容，排除磁盘、网络或权限问题后重试对应步骤。不要循环清空缓存、删除安装或修改全局 Git、代理和证书设置 |
| 离线 | 若有匹配系统、架构和 IDF 版本的官方离线包，按 [EIM 离线说明](https://docs.espressif.com/projects/idf-im-ui/en/latest/cli_installation.html)校验后，仅解开外层 ZIP，用 `eim install --use-local-archive "实际文件.zst"`。离线包的 Python 要求单独核对，项目依赖可能仍需缓存 |
| 无权限、用户取消、公司策略拦截 | 保留可运行的部分，说明受影响步骤及必要授权。获得权限后从失败处复验，不改系统安全策略 |
| 工程路径报错 | 若工具明确报路径不兼容，保留原作，另建英文无空格的临时工作副本，复核源码摘要。不要重建或覆盖用户已有工程 |

```sh
eim install -i v6.0.1 -t esp32s3 --idf-mirror https://git.espressif.com.cn --mirror https://dl.espressif.cn/github_assets
```

## 复验后返回原任务

在同一工作目录重跑本次目标的检查。报告复用或补齐的工具、版本和仍缺的部分。只要求诊断或环境准备时到此结束。已要求出包且预检通过时，继续[原作品的构建](build-and-test.md#生成独立应用)。保留已有改动，不另建作品，不进入设备安装。
