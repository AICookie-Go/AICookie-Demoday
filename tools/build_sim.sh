#!/usr/bin/env bash
# AICookie Starter 仿真专用。首次构建后复用 build-sim 和 sdkconfig.sim。
# 只有成功生成、校验的固件才会替换 preview/s3-sim-merged.bin，供浏览器监听。
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

fail() { printf '[sim-build] %s\n' "$*" >&2; exit 1; }
unset PYTHONPATH PYTHONHOME
export IDF_PATH="${IDF_PATH:-${AICOOKIE_IDF_PATH:-$HOME/esp/esp-idf-v6.0.1}}"
[[ -f "$IDF_PATH/tools/idf.py" ]] || fail "找不到 $IDF_PATH/tools/idf.py，请先激活 ESP-IDF 6.0.1 环境。"
export IDF_PYTHON_ENV_PATH="${IDF_PYTHON_ENV_PATH:-${AICOOKIE_PY_ENV:-${VIRTUAL_ENV:-}}}"
if [[ -z "$IDF_PYTHON_ENV_PATH" && -x "$HOME/.espressif-v6.0.1/python_env/idf6.0_py3.10_env/bin/python" ]]; then
    IDF_PYTHON_ENV_PATH="$HOME/.espressif-v6.0.1/python_env/idf6.0_py3.10_env"
fi
PY="$IDF_PYTHON_ENV_PATH/bin/python"
[[ -n "$IDF_PYTHON_ENV_PATH" && -x "$PY" ]] || fail "请先运行 source \"\$IDF_PATH/export.sh\" 激活 ESP-IDF 6.0.1 的 Python 环境。"
if [[ -n "${AICOOKIE_XTENSA_BIN:-}" ]]; then
    export PATH="$AICOOKIE_XTENSA_BIN:$PATH"
elif ! command -v xtensa-esp32s3-elf-gcc >/dev/null; then
    export PATH="$HOME/.espressif-v6.0.1/tools/xtensa-esp-elf/esp-15.2.0_20251204/xtensa-esp-elf/bin:$PATH"
fi
command -v xtensa-esp32s3-elf-gcc >/dev/null || fail "未找到 ESP32-S3 编译器，请先激活 ESP-IDF 6.0.1 工具链。"
if [[ -n "${AICOOKIE_ROM_ELF_DIR:-}" && -z "${ESP_ROM_ELF_DIR:-}" ]]; then
    export ESP_ROM_ELF_DIR="$AICOOKIE_ROM_ELF_DIR"
fi
export PATH="$IDF_PYTHON_ENV_PATH/bin:$PATH"
export ESP_IDF_VERSION=6.0.1
export IDF_TARGET=esp32s3

# 不重写相同的 defaults，避免每次修改玩法都触发 CMake 重新配置。
SIM_DEFAULTS="$ROOT/sdkconfig.sim.defaults"
defaults='# 仿真配置，由 tools/build_sim.sh 生成
CONFIG_AICOOKIE_SIM_PANEL=y
CONFIG_AICOOKIE_BLE_PROV=n'
if [[ ! -f "$SIM_DEFAULTS" || "$(<"$SIM_DEFAULTS")" != "$defaults" ]]; then
    printf '%s\n' "$defaults" >"$SIM_DEFAULTS"
fi
export SDKCONFIG_DEFAULTS="$ROOT/sdkconfig.defaults;$SIM_DEFAULTS"
idf_sim() {
    "$PY" "$IDF_PATH/tools/idf.py" -B build-sim -D SDKCONFIG="$ROOT/sdkconfig.sim" "$@"
}
# ESP-IDF 的 set-target 会触发 fullclean。先检查目标和仿真配置。
if grep -Eq '^IDF_TARGET:[^=]+=esp32s3$' build-sim/CMakeCache.txt 2>/dev/null &&
   grep -qx 'CONFIG_IDF_TARGET="esp32s3"' sdkconfig.sim 2>/dev/null &&
   grep -qx 'CONFIG_AICOOKIE_SIM_PANEL=y' sdkconfig.sim &&
   ! grep -qx 'CONFIG_AICOOKIE_BLE_PROV=y' sdkconfig.sim; then
    echo "[sim-build] ESP32-S3 增量构建"
    idf_sim build
else
    echo "[sim-build] 初始化 ESP32-S3 仿真构建"
    idf_sim set-target esp32s3 build
fi

"$PY" - build-sim/aicookie_starter.elf <<'PYELF'
import sys
with open(sys.argv[1], 'rb') as elf:
    header = elf.read(20)
if header[:6] != b"\x7fELF\x01\x01" or header[18:20] != b"\x5e\x00":
    sys.exit("ELF 架构不是 ESP32-S3 所用的 Xtensa，请检查目标。")
print("[sim-build] ELF32 Xtensa")
PYELF
grep -qx 'CONFIG_AICOOKIE_SIM_PANEL=y' sdkconfig.sim || fail "仿真配置未生效。"

# 浏览器监听的是 build-sim 之外的稳定目录。合并到新文件再替换，避免读取半包。
mkdir -p preview
merged="$(mktemp -d "$ROOT/build-sim/.merge.XXXXXX")"
staged="$(mktemp "$ROOT/preview/.s3-sim-merged.XXXXXX")"
name=s3-sim-merged.bin
cleanup() { rm -f "$merged/$name" "$staged"; rmdir "$merged"; }
trap cleanup EXIT
idf_sim merge-bin -o "$merged/$name"
[[ -s "$merged/$name" ]] || fail "未生成合并镜像。"
"$PY" - "$merged/$name" <<'PY'
import sys
from pathlib import Path

path = Path(sys.argv[1])
if not 0x20020 < path.stat().st_size <= 16 * 1024 * 1024:
    sys.exit("[sim-build] 合并镜像尺寸异常。")
with path.open("rb") as stream:
    for offset in (0, 0x20000):
        stream.seek(offset)
        header = stream.read(24)
        if header[0] != 0xE9 or header[12:14] != b"\x09\x00":
            sys.exit("[sim-build] 预期在 %#x 处读取 ESP32-S3 镜像头。" % offset)
PY
cp "$merged/$name" "$staged"
mv -f "$merged/$name" "$ROOT/build-sim/$name"
mv -f "$staged" "$ROOT/preview/$name"
echo "模拟器固件就绪：preview/$name（保留兼容路径 build-sim/$name）"
