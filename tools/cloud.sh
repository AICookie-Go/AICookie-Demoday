#!/usr/bin/env bash
# 仅在个人云端构建仿真镜像。此脚本不安装 SDK，不上传，也不烧录。
set -eo pipefail
cd "$(dirname "$0")/.."
if [[ -z "${IDF_PATH:-}" ]]; then
  for candidate in "${AICOOKIE_IDF_PATH:-}" "$HOME/esp/esp-idf-v6.0.1" /opt/esp/idf; do
    if [[ -n "$candidate" && -f "$candidate/tools/idf.py" ]]; then
      export IDF_PATH="$candidate"
      break
    fi
  done
fi
if [[ -z "${IDF_PATH:-}" || ! -f "$IDF_PATH/tools/idf.py" ]]; then
  echo "未找到 ESP-IDF 6.0.1。请先在个人云端按 docs/development/engineering/environment-setup.md 准备工具并激活环境。本脚本不安装 SDK。" >&2
  exit 2
fi
if [[ ! -x "${IDF_PYTHON_ENV_PATH:-/nonexistent}/bin/python" ]] || ! command -v xtensa-esp32s3-elf-gcc >/dev/null; then
  if [[ ! -f "$IDF_PATH/export.sh" ]]; then
    echo "该 SDK 目录没有 export.sh。请在当前云端终端激活 ESP-IDF 6.0.1 并复核 IDF_PATH。" >&2
    exit 2
  fi
  source "$IDF_PATH/export.sh"
fi
set -u
py="${IDF_PYTHON_ENV_PATH:-}/bin/python"
if [[ -z "${IDF_PYTHON_ENV_PATH:-}" || ! -x "$py" ]]; then
  echo "缺少已激活的 IDF Python 环境，请检查 IDF_PYTHON_ENV_PATH。" >&2
  exit 2
fi
"$py" -c 'import sys; sys.exit(0 if sys.version_info >= (3,10) else "需要 Python 3.10 或以上版本")'
# Fail before creating a new play if this terminal still points to another SDK.
if ! "$py" "$IDF_PATH/tools/idf.py" --version | grep -E '^ESP-IDF v6[.]0[.]1([[:space:]]|$)'; then
  echo "请在本终端激活 ESP-IDF v6.0.1。旧版工具和已有作品均可保留。" >&2
  exit 2
fi
for tool in xtensa-esp32s3-elf-gcc cmake ninja; do
  command -v "$tool" >/dev/null || { echo "当前终端找不到 $tool，请先核对 PATH 和已有工具目录。" >&2; exit 2; }
done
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
