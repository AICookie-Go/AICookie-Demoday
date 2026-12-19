#!/usr/bin/env bash
# 在个人云端工作区内使用已准备的 SDK。仅生成网页仿真用合并镜像。
set -eo pipefail
cd "$(dirname "$0")/.."
export IDF_PATH="${IDF_PATH:-/opt/esp/idf}"
if [[ ! -f "$IDF_PATH/tools/idf.py" ]]; then
  echo "未找到 ESP-IDF。请确认正在云端活动容器中操作。此脚本不会在电脑上安装工具。" >&2
  exit 2
fi
if [[ ! -x "${IDF_PYTHON_ENV_PATH:-/nonexistent}/bin/python" ]] || ! command -v xtensa-esp32s3-elf-gcc >/dev/null; then
  source "$IDF_PATH/export.sh"
fi
set -u
py="$IDF_PYTHON_ENV_PATH/bin/python"
"$py" -c 'import sys; assert sys.version_info >= (3,10), "需要 Python 3.10 或以上版本"'
# In a new workspace the active entry is the upstream demo. Never replace a participant's code.
if grep -Eq '^set\(AICOOKIE_PLAY_SRC "landscape_ui.c"\)[[:space:]]*$' main/CMakeLists.txt; then
  if [[ -e main/plays/cookie-catch.c ]]; then
    "$py" tools/new_play.py --select cookie-catch
  else
    "$py" tools/new_play.py cookie-catch
  fi
fi
"$py" tools/new_play.py --list
export CMAKE_BUILD_PARALLEL_LEVEL="${CMAKE_BUILD_PARALLEL_LEVEL:-2}"
"$py" tools/preview.py --build --no-open
echo "云端编译完成。下载 preview/s3-sim-merged.bin，在电脑上打开 https://aicookie-play.ethanc2025.chatgpt.site/ 并拖入文件。仅用于 Starter 仿真，勿刷入掌机。"
