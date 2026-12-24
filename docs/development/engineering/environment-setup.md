# 环境准备

首次使用、换电脑、切换构建目标或工具报错时查对应小节。原作能跑就直接续改。创作者只需描述需求，助手负责检查、在授权范围内补齐工具并回到原任务。日常试玩不需要 ESP-IDF、掌机、账号或全局 Skill。

## 先选目标

在包含 `AGENTS.md` 和 `workbuddy.py` 的工程根目录执行。表中 `python3` 在 Windows 换成已验证的 `py -3` 或实际 Python 解释器。没有 Python 时先读对应系统的小节。只做固件预览时无需本机 C11 编译器。

| 这次要做的事 | 首个检查 | 通过后继续 |
| --- | --- | --- |
| 写作品、源码试玩 | Mac 用 `bash tools/setup-host.sh`，Windows 用 `powershell -NoProfile -File .\tools\setup-host.ps1` | 回到[新手教程](../../../WORKBUDDY.md)检查目标作品、启动浏览器 |
| 生成 M1 独立应用 BIN | `python3 tools/m1_play/flow.py doctor --target build` | 确认 M1 SDK 与 ESP-IDF 均可用，按 [M1 工程指南](../../../tools/m1_play/README.md)构建，不要求预览套件 |
| 预览已有 M1 BIN | `python3 tools/m1_play/flow.py doctor --target preview` | 核对镜像与目标，按 M1 指南加载。无需安装编译工具链 |
| 根目录 LVGL 练习 | `python3 tools/aicookie.py doctor --activate` | 按[练习工程说明](build-and-test.md)验证。产物禁止用于正式 M1 |

助手先确认正在操作创作者的电脑还是远端环境，记录系统、架构、终端、项目版本和当前改动。已有 Git 工程可运行 `git status --short --branch`，没有 Git 可用[源码 ZIP](../../offline.md)。保留 `ideas/`、原工程、其他版本的工具和代理设置。远端检查结果只能说明远端状态。

**只检查时不安装。** 需要安装时，先说明缺项、来源、影响范围及所需权限，按现有授权执行。只在必要时请创作者确认系统弹窗或授权。核验发行方和对应版本的签名或校验值，拒绝不匹配的包。不要写永久 PATH、覆盖其他工具链或降低系统安全策略。

## 源码试玩

两个启动脚本都能从没有 Python 的系统开始检查。找到 Python 3.9+ 后会调用 `tools/creator.py doctor`，用内置的最小 C11 程序验证编译、链接和运行。脚本不安装软件，不执行用户作品。检查通过后即可跳过下面的安装步骤。

### macOS

1. 运行 `bash tools/setup-host.sh`。用 `uname -m` 确认当前进程架构。Apple 芯片上若当前终端在转译环境中，优先复用已有且能运行的工具，避免混用两套 Homebrew。
2. **缺 C 编译器**时检查 `xcode-select -p` 和 `xcrun --find clang`。已有 Xcode 时先核对开发者目录。确实未装时，按 [Apple 命令行工具说明](https://developer.apple.com/documentation/xcode/installing-the-command-line-tools)运行 `xcode-select --install`，由用户完成系统弹窗后复检。无需为了试玩安装完整 Xcode。
3. **缺 Python** 时先复查装好命令行工具后的状态。有 Homebrew 可运行 `brew install python@3.12`。当前终端使用 `export PATH="$(brew --prefix python@3.12)/libexec/bin:$PATH"`，再核对 `python3 --version`。没有 Homebrew 时可取 [Python 官方 macOS 安装包](https://docs.python.org/3/using/mac.html)，按当前系统选受支持的 universal2 版本。无需替换系统 Python。
4. 重跑 `bash tools/setup-host.sh`。若需要指定工具，在同一个终端临时设置 `export CC="$(xcrun --find clang)"`。仅在上一步已找到 Clang 时设置。

### Windows

在原生 PowerShell 中执行 `powershell -NoProfile -File .\tools\setup-host.ps1`。若组织策略阻止运行脚本，保留策略，改用系统允许的终端检查 `Get-Command py,python,gcc,clang -All -ErrorAction SilentlyContinue` 和 `py -0p`。Windows 应用商店占位入口不能证明 Python 已安装。WSL 的工具不自动供原生 Windows 使用。

**缺 Python** 时，已有 Python Install Manager 可跳过第一行。已有解释器可直接使用，无需切换管理器。以下为 [Python 官方 Windows 安装方式](https://docs.python.org/3/using/windows.html)，示例选择 Python 3.12。安装后如当前进程找不到新命令，重新打开终端再继续。

```powershell
winget install 9NQ7512CXL7T -e
py install 3.12
py -3.12 -c "import sys; print(sys.executable, sys.version)"
```

无 WinGet 时可使用 Python 官网或 Microsoft Store 提供的 Python Install Manager。若旧版启动器接管了 `py`，先看 `py -0p`，已安装新管理器时可以用 `pymanager` 调用其管理命令。保留原有解释器。

**缺 C11 编译器** 时，优先沿用能通过本仓库探针的 GCC 或 Clang。Windows x64 可使用 [MSYS2 UCRT64](https://www.msys2.org/)。先查已有安装，缺失时从官方发行页选匹配架构的安装器，按[安装及校验说明](https://www.msys2.org/docs/installer/)用 `Get-FileHash -Algorithm SHA256` 对照同版摘要。以下以新安装到 `C:\msys64` 为例，已有安装按实际位置替换，跳过安装器步骤。

1. 将 `$installer` 设为已核验的 x64 安装器完整路径。仅在目标目录不存在并已授权安装时运行 `& $installer in --confirm-command --accept-messages --root C:/msys64`，等待完成。也可使用其图形向导。
2. 在 **MSYS2 UCRT64 终端** 运行 `pacman -S --needed mingw-w64-ucrt-x86_64-gcc`。若已有工具提示需要更新，先说明对原安装的影响，按 [MSYS2 升级指南](https://www.msys2.org/docs/updating/)处理。
3. 回到 **PowerShell**，仅对本次会话配置并验证，后续试玩沿用这个环境。

```powershell
$env:Path = "C:\msys64\ucrt64\bin;$env:Path"
$env:CC = "C:\msys64\ucrt64\bin\gcc.exe"
powershell -NoProfile -File .\tools\setup-host.ps1
```

Windows 11 ARM64 参考 [MSYS2 ARM64 说明](https://www.msys2.org/docs/arm64/)，使用 CLANGARM64 环境的 `pacman -S --needed mingw-w64-clang-aarch64-clang`，将上例改为对应的 `clangarm64\bin` 和 `clang.exe`。这一路线需在实际机器上验证。Windows 各架构的完整新机体验尚待实测。

### 判断是否可用

- 已有 Python 时也可直接运行 `python3 tools/creator.py doctor`。确认 `local_requirements_found` 为真，`missing` 为空，`probe` 下的 `compile`、`link`、`run` 均为 `PASS`。失败时查首个失败阶段和 `detail`。如指定的 `CC` 无效，修正当前会话的路径，勿把编译选项写进 `CC`。
- 编译失败先查 C11 支持、头文件和系统开发工具。链接失败查同架构链接器、标准库和数学库。运行失败查临时目录权限、运行库和系统策略。若 `missing` 列出仓库文件，补齐同版源码，重装编译器无助于恢复缺失文件。
- 回到原请求，只对审查过的可信源码执行检查、[回放](../behavior-tests.md)或试玩。端口占用可给 `workbuddy.py` 加 `--port 0`，保留其他服务。看到浏览器实际加载并响应按键后才能报告交互通过。

## M1 套件与固件预览

构建前先查本版仓库中的 `sdk/m1/`。仅预览时查 `sdk/preview/panel/s3_simulator.py`、配套依赖和 `sdk/preview/emu/`。这些是约定位置，本版尚待正式套件交付。以 [M1 工程指南](../../../tools/m1_play/README.md)与分项目标检查结果为准。

- 预检若显示来源为 `env` 或 `cli`，核对是否存在旧的覆盖配置。只在本次调用取消失效的覆盖，复查仓库内文件。`FOUND` 仅说明预检通过，`MISSING` 查缺失文件，`DENIED` 查读取权限，`INCOMPATIBLE` 查版本、局部刷新接口与四槽分区。
- 构建套件缺失或不兼容时，先核对是否取得同版完整工程。缺官方发行件时，明确报告所缺组件和受影响步骤，保留可运行的源码试玩。不要让创作者搜集三条绝对路径、修改旧 SDK 或重复安装 ESP-IDF。
- 只缺固件预览工具时，仍可单独构建。若用户要求构建并预览，分别检查两个目标，保留成功步骤的产物和摘要。端口冲突时保留原源码试玩窗口。
- SDK 未就绪时，除非用户另外要求准备 IDF 或运行练习工程，先不下载大型工具链。

## ESP-IDF 6.0.1 与 ESP32-S3

只在构建固件时进入本节。版本以 [project.json](../../../project.json) 和 M1 对应版本要求为准。IDF 6.0.1 需要 Python 3.10 或更高，具体支持范围还取决于 EIM 版本和安装方式。优先使用匹配的独立 Python 环境。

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
| 组件下载失败 | 首次构建可能还需取 LVGL 或音频组件。保留项目的依赖锁和可信缓存，核对[组件仓库与国内 CDN](https://docs.espressif.com/projects/idf-component-manager/en/latest/guides/faq.html)的访问情况，区分下载失败与编译失败 |
| 下载中断 | 记录报错、版本和已完成步骤，复查 `eim list`。保留已下载内容，排除磁盘、网络或权限问题后重试对应步骤。不要循环清空缓存、删除安装或修改全局 Git、代理和证书设置 |
| 离线 | 若有匹配系统、架构和 IDF 版本的官方离线包，按 [EIM 离线说明](https://docs.espressif.com/projects/idf-im-ui/en/latest/cli_installation.html)校验后，仅解开外层 ZIP，用 `eim install --use-local-archive "实际文件.zst"`。离线包的 Python 要求单独核对，项目依赖可能仍需缓存 |
| 无权限、用户取消、公司策略拦截 | 保留可运行的部分，说明受影响步骤及必要授权。获得权限后从失败处复验，不改系统安全策略 |
| 工程路径报错 | 若工具明确报路径不兼容，保留原作，另建英文无空格的临时工作副本，复核源码摘要。不要重建或覆盖用户已有工程 |

```sh
eim install -i v6.0.1 -t esp32s3 --idf-mirror https://git.espressif.com.cn --mirror https://dl.espressif.cn/github_assets
```

### 本机页面显示 502

仅针对助手启动的 `127.0.0.1` 地址，先核对进程和实际端口。若 Python 回读走了系统代理，用 `curl --noproxy 127.0.0.1 "http://127.0.0.1:实际端口/"` 对照，Windows 使用 `curl.exe`。成功时检查浏览器的本机例外规则。保留系统和全局代理设置。本机回读通过只说明服务可访问，浏览器按键仍需单独验证。

## 恢复原任务

按实际结果说明使用的系统与工具版本、复用或新装了什么、哪一步通过、哪一步受阻及下一步。源码回放、浏览器交互、固件构建、固件预览、真机验收分别记录。仅做环境检查时到此结束。需要设备操作、推送或公开发布时按对应授权另行处理。
