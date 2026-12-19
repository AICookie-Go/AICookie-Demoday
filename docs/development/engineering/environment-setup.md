# 12.20 AICookie 共创活动 · 环境准备

只试玩内置示例，直接打开[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)，电脑点画面后按 A 即可。请于 12 月 19 日提前准备。由你的 AI 先检查实际运行环境，选择本机或个人云端，只配置一处。先读[参与指南](../../../START.md)。

## 先看已有环境

- 优先使用已能编译的工程。Git 工程先运行 `git status --short --branch`，ZIP 工程检查已有文件。保留作者改动。
- 本机已有 Python 3 时，项目根目录运行 `python3 tools/check_env.py`，已激活的终端可运行 `python tools/check_env.py`，Windows 可用 `py -3 tools/check_env.py`。脚本仅查看常用路径和当前环境，不下载、不改配置。找不到时再检查自定义目录，候选路径需要核对版本。不要把包含用户名的完整路径发到公开群。
- 已有可用环境优先，两处都可用就优先本机。没有现成环境时，能在本人云端安装依赖、运行命令、保存工程并取回固件，就优先选个人云端。只有本机执行能力时才在本机准备。先说清选择依据，安装、付费和上传个人源码前请本人确认。

## 本机 · 在同一终端核验

要求 ESP-IDF 6.0.1、ESP32-S3 工具链、Python 3.10+、CMake 3.22+ 和 Ninja。旧的 IDF 5.x 可留在原处。Windows 使用已配置的官方 ESP-IDF 6.0.1 终端，原生 Windows 构建待实机验证。macOS 和 Linux 优先复用原安装时的 IDF_TOOLS_PATH，在当前终端执行 `source "$IDF_PATH/export.sh"`，未设置 IDF_PATH 时改用已核对的 SDK 绝对路径。

```sh
python --version
idf.py --version
xtensa-esp32s3-elf-gcc --version
cmake --version
ninja --version
```

工具已在磁盘上但命令找不到时，先复用。比如已确认 CMake 3.30.2 和 Ninja 1.12.1 位于下列目录的 Mac，可临时运行以下命令。其他版本、目录或架构请替换为核对通过的路径。

```sh
if [ -x "$HOME/.espressif/tools/cmake/3.30.2/CMake.app/Contents/bin/cmake" ]; then
  export PATH="$HOME/.espressif/tools/cmake/3.30.2/CMake.app/Contents/bin:$PATH"
elif [ -x "$HOME/.espressif/tools/cmake/3.30.2/bin/cmake" ]; then
  export PATH="$HOME/.espressif/tools/cmake/3.30.2/bin:$PATH"
fi
if [ -x "$HOME/.espressif/tools/ninja/1.12.1/ninja" ]; then
  export PATH="$HOME/.espressif/tools/ninja/1.12.1:$PATH"
fi
cmake --version
ninja --version
```

### 确实缺项才安装

先告诉本人还缺什么、下载量、安装位置，获得同意后继续。全新 Apple 芯片 Mac 如用[乐鑫完整归档](https://github.com/espressif/esp-idf/releases/tag/v6.0.1)及[官方 S3 默认工具](https://github.com/espressif/esp-idf/blob/v6.0.1/tools/tools.json)，两项压缩下载合计约 2.45 GB。实际流量受获取方式和缓存影响，另需 Python 依赖、系统工具和 LVGL。解压和构建还会占用磁盘。已有环境无需重装。

- 按[乐鑫安装说明](https://docs.espressif.com/projects/esp-idf/en/v6.0.1/esp32s3/get-started/linux-macos-setup-legacy.html)准备主机依赖。只装缺少的项目。不要默认安装额外 IDE、桌面模拟器、所有芯片的工具或改写全局 shell 配置。
- macOS / Linux 首次获取 SDK 可用 `git clone --branch v6.0.1 --recursive https://github.com/espressif/esp-idf.git "$HOME/esp/esp-idf-v6.0.1"`，目标目录需未占用。也可改用同一发行页带子模块的 `esp-idf-v6.0.1.zip`，任选其一，避免 GitHub 通用 Source code 包。已有完整 SDK 就跳过。
- 若采用独立目录，在 SDK 目录内先执行 `export IDF_TOOLS_PATH="$HOME/.espressif-v6.0.1"`，只为目标芯片运行 `./install.sh esp32s3`。每次激活前都要使用同一工具目录，再执行 `source ./export.sh`，返回活动工程。其他安装位置请沿用原路径。
- 工具下载较慢时可按乐鑫说明，仅在当前终端运行 `export IDF_GITHUB_ASSETS="dl.espressif.cn/github_assets"` 再重试安装。它只影响乐鑫工具归档。网络中断先确认上一个进程是否仍在运行。Git 子模块缺失在 SDK 目录执行 `git submodule update --init --recursive`，工具归档下载失败沿用相同目录重试，保留下载缓存。请勿关闭证书校验。

## Codex 云端搭建范例

仅在 AI 选中个人云端且你使用 Codex 时按此示例操作。已有能运行的工作区就继续原任务。仅打开本机 Codex 客户端不能证明当前终端在云端。

1. 在 Codex 网页或桌面端新任务里找到「云端 → 选择环境 → 创建环境」，也可从「设置 → Codex Cloud → 环境」进入。按提示连接 GitHub，选 [AICookie-Go/AICookie-Demoday](https://github.com/AICookie-Go/AICookie-Demoday)，开始设置。能否创建取决于账号、权限和可用额度。
2. 将下段交给 Codex。由它检查依赖并记录已验证的安装和启动步骤。公开仓库若不出现在列表里，可在账号允许的个人云端任务中让 AI 克隆公开仓库。无需申请主仓库写权限。
3. 确认构建通过后核对环境配置和访问范围，将可复用环境设为仅自己可用并发布。保存自己的代码和固件，明天优先继续原任务。新任务各自隔离，未提交的个人改动不会自动带入。参见 [Codex 官方云端说明](https://learn.chatgpt.com/docs/environments/cloud-environments)。

> 请在我的个人 Codex 云端为 https://github.com/AICookie-Go/AICookie-Demoday 配置可复用的 Linux 编译环境。只在云端操作。先检查现有工具，缺项经我确认后准备 Python 3.10+、CMake、Ninja、ESP-IDF v6.0.1 和 ESP32-S3 工具链。只安装 esp32s3 目标，按工程配置获取 LVGL 8.4.0。在同一终端激活 SDK，再回工程根目录运行 `bash tools/cloud.sh`。记录可复用的安装与激活步骤。成功后给我可下载的 `preview/s3-sim-merged.bin`，失败时告诉我首条有效报错。保留已有作品，不要推送或烧录。

首次设置需要云端能访问 SDK、工具、Python 包和组件的下载源。若有网络限制，先报告失败的目标和步骤，在平台允许的范围内解决。云端已安装但新终端找不到工具时，先找出原来的 IDF_TOOLS_PATH 和 SDK 目录，在同一个终端激活并运行编译。不要重复安装整套 SDK。

其他云平台请本人和自己的 AI 依照平台要求自行配置，保留自己的源码和可下载的固件。仓库的 `bash tools/cloud.sh` 只负责在已配置的 Bash 环境里检查工具、选取已有入口或初始化计数模板、编译并生成预览文件，不负责创建虚拟机或安装 SDK。

## 确认自己的固件能玩

- 本机先用 `python tools/new_play.py --list` 检查入口，首次创建才用 `python tools/new_play.py cookie-catch`，然后执行 `python tools/preview.py --build --no-open`。个人云端在已配置的工作区运行 `bash tools/cloud.sh`。首次编译可能需要联网获取 LVGL 8.4.0。
- 在电脑浏览器将本机生成或从云端下载的 `preview/s3-sim-merged.bin` 拖入[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)。按 A 看计数加一，按 B 清零。改成加二、重新编译、加载并再试一次。个人云端记得重新下载，保存源码后停止空闲工作区。详见[模拟器说明](simulator-testing.md)。
- 失败只记录首条有效报错、失败步骤和下一步。不要删除现有作品或把旧固件当作新版。仿真镜像禁止刷入真机。
