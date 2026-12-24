"""Check M1 inputs without changing the kit, installing packages or running a panel."""
import csv
import os
from pathlib import Path
import re

SDK = Path(__file__).resolve().parents[2] / "sdk"
DEFAULTS = {"kit": "m1", "panel": "preview/panel/s3_simulator.py", "runtime": "preview/emu"}
HEADERS = ("board_pins.h", "game_display.h", "game_keys.h", "launcher_lcd.h")
FLIGHT_HEADERS = ("game_profile.h", "launcher_battery.h", "launcher_boot.h", "launcher_config.h",
                  "launcher_eeprom.h", "launcher_imu.h", "launcher_log.h")
PANEL = ("launcher_s3_preview.py", "runtime_paths.py", "browser_app.py",
         "s3_simulator.html", "browser-transport.js")
ASSETS = ("emu-worker.js", "pkg/esp_emu.js", "pkg/esp_emu_bg.wasm", "vendor/esp_cosim_pb.js",
          "boot/bootloader.bin", "boot/partition-table.bin")


def locate(name, override=None):
    if override is not None:
        return override.expanduser().resolve()
    key = "M1_" + name.upper()
    value = os.environ.get(key)
    if value:
        path = Path(value).expanduser()
        if not path.is_absolute():
            raise ValueError(f"{key} 覆盖值需要绝对路径，或清除该覆盖以使用仓库内套件")
        return path.resolve()
    return (SDK / DEFAULTS[name]).resolve()


def stage_display(source):
    """Validate and transform only a known layout, in memory. Never modify the SDK."""
    if source.count("void game_display_flush_rect(") != 1:
        raise ValueError("game_display.c 缺少兼容的 game_display_flush_rect 实现")
    if "static void pack_pixels(" in source:
        start = source.index("static void pack_pixels(")
        end = source.index("\n}", start) + 2
        source = source[:start] + source[end:]
        source = source.replace("pack_pixels(", "play_pack_rgb565_be(")
    else:
        source = source.replace("memcpy(staging, cursor, chunk);",
                                "play_pack_rgb565_be(staging, (const uint16_t *)cursor, chunk / 2);")
        source = source.replace("memcpy(staging + i * row_bytes, src, row_bytes);",
                                "play_pack_rgb565_be(staging, (const uint16_t *)cursor, w);")
    full, partial = source.split("void game_display_flush_rect(")
    if any(part.count("play_pack_rgb565_be(") != 1 for part in (full, partial)):
        raise ValueError("整屏或局部 staging 布局不兼容，请核对 SDK 的 RGB565 转换方式")
    return '#include "rgb565.h"\n' + source


def slot_limit(path):
    slots = {}
    for row in csv.reader(path.read_text(encoding="utf-8-sig").splitlines()):
        if len(row) < 5 or row[0].strip().startswith("#"):
            continue
        name, kind, subtype, _, size = [v.strip() for v in row[:5]]
        if kind != "app" or not re.fullmatch("ota_[0-3]", subtype):
            continue
        if subtype in slots or name != "game_" + subtype[-1]:
            raise ValueError("需要 game_0…game_3 对应 ota_0…ota_3，槽位不可重复")
        unit = size[-1:].upper()
        scale = {"K": 1024, "M": 1048576}.get(unit, 1)
        slots[subtype] = int(size[:-1] if scale > 1 else size, 0) * scale
    if len(slots) != 4 or min(slots.values()) <= 0:
        raise ValueError("partitions.csv 缺少有效的四个 M1 应用槽位")
    return min(slots.values())


def nonempty(path):
    return path.is_file() and path.stat().st_size > 0


def check_headers(sdk, headers):
    for header in headers:
        if not any(nonempty(folder / header) for folder in (sdk, sdk / "include")):
            raise FileNotFoundError(f"game_sdk 缺少有效的 {header}")


def require_files(root, files):
    missing = [str(name) for name in files
               if not nonempty(root / name)]
    if missing:
        raise FileNotFoundError("缺少或文件为空 " + "、".join(missing))


def inspect(name, path):
    if name == "panel":
        require_files(path.parent, (path.name,))
        # The reference panel imports these files even in browser-only mode.
        script = path.read_text(encoding="utf-8")
        if not all(flag in script for flag in ("--app", "--browser-runtime", "--port", "--lcd-endian", "--app-name")):
            raise ValueError("面板缺少 M1 应用预览参数，请核对版本")
        if "from browser_app import BrowserApp" in script:
            require_files(path.parent, PANEL)
        return
    if name == "runtime":
        require_files(path, ASSETS)
        return
    sdk = path / "game_sdk"
    if not sdk.is_dir():
        raise FileNotFoundError("本版缺少 M1 构建套件 game_sdk/、game0/ 配置或分区表，请核对整套 SDK")
    require_files(sdk, ["game_display.c"])
    stage_display((sdk / "game_display.c").read_text(encoding="utf-8"))
    require_files(sdk, ["CMakeLists.txt"])
    check_headers(sdk, HEADERS)
    if not any(nonempty(path / "game0" / name) for name in ("sdkconfig.defaults", "sdkconfig")):
        raise FileNotFoundError("game0 缺少 sdkconfig.defaults 或 sdkconfig")
    require_files(path, ["partitions.csv"])
    slot_limit(path / "partitions.csv")


def check(name, override=None):
    result = {"source": "cli" if override else "env" if os.environ.get("M1_" + name.upper()) else "repo"}
    try:
        path = locate(name, override)
        result["path"] = str(path)
        inspect(name, path)
        return dict(result, status="FOUND")
    except FileNotFoundError as exc:
        hint = ("请由维护者补齐同版 sdk/ 下的文件，见 sdk/README.md。保留本地源码试玩。"
                if result["source"] == "repo" else "检查指定位置或清除覆盖后使用仓库内套件。")
        return dict(result, status="MISSING", detail=str(exc), next=hint)
    except PermissionError as exc:
        return dict(result, status="DENIED", detail=str(exc), next="核对该目录的读取权限")
    except (ValueError, OSError) as exc:
        return dict(result, status="INCOMPATIBLE", detail=str(exc), next="使用同版 M1 套件，不自动改写旧 SDK")
