# 12.20 AICookie 共创活动 · 环境准备

只试玩内置示例，直接打开[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)，电脑点画面后按 X 即可。做自己的游戏时，只需在自己的本机或个人云端任选一处编译。先读[参与指南](../../../START.md)。

## 先看已有环境

- 优先使用已能编译的工程。Git 工程先运行 `git status --short --branch`，ZIP 工程检查已有文件。保留作者改动。
- 本机已有 Python 3 时，项目根目录运行 `python3 tools/check_env.py`，已激活的终端可运行 `python tools/check_env.py`，Windows 可用 `py -3 tools/check_env.py`。脚本仅查看常用路径和当前环境，不下载、不改配置。找不到时再检查自定义目录，候选路径需要核对版本。不要把包含用户名的完整路径发到公开群。
- 只在本机编译才补装本机工具。若已有合适的个人云端终端，直接使用下文的个人云端路径。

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

## 个人云端 · 用自己的工作区

已具备上面工具的个人 Linux 云端可在云端项目根目录构建。如果选择 [GitHub Codespaces](https://codespaces.new/AICookie-Go/AICookie-Demoday)，本人检查 GitHub 登录、额度和计费，再确认创建。首次创建会按 .devcontainer/devcontainer.json 拉取 ESP-IDF 6.0.1 镜像，等待自动运行的 `bash tools/cloud.sh` 结束，不要同时启动第二次。切换到已有工作区无需重复创建。其他个人云端需要可持久保存工程、执行终端命令并下载文件。仅有本机终端的 AI 工具可以输出完整 C 文件，供本人粘贴到个人云端编辑器。

## 确认自己的固件能玩

- 本机先用 `python tools/new_play.py --list` 检查入口，首次创建才用 `python tools/new_play.py cookie-catch`，然后执行 `python tools/preview.py --build --no-open`。个人云端在已配置的工作区运行 `bash tools/cloud.sh`。首次编译可能需要联网获取 LVGL 8.4.0。
- 在电脑浏览器将本机生成或从云端下载的 `preview/s3-sim-merged.bin` 拖入[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)。按 X 看计数加一。改成加二、重新编译、加载并再试一次。个人云端记得重新下载，保存源码后停止空闲工作区。详见[模拟器说明](simulator-testing.md)。
- 失败只记录首条有效报错、失败步骤和下一步。不要删除现有作品或把旧固件当作新版。仿真镜像禁止刷入真机。
