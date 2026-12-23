"""Build original play source or a legacy flight level and run the existing M1 preview."""
import argparse
import hashlib
import json
import webbrowser
from pathlib import Path
import re
import shutil
import subprocess
import sys
from performance import analyze
import time
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
RUNTIME = HERE.parents[1] / "main/play_runtime"


def level(title, chart):
    if not re.fullmatch(r"[A-Z][A-Z0-9 ]{0,11}", title):
        raise ValueError("Use 1–12 uppercase ASCII characters")
    if not re.fullmatch("[01]{16}", chart) or chart.count("1") != 8:
        raise ValueError("Use eight 0s and eight 1s")
    return f'#define PLAY_TITLE "{title}"\n#define PLAY_CHART "{chart}"\n'


def generate(kit, out, title=None, chart=None, play_source=None):
    if play_source is None:
        header = level(title, chart)
    else:
        if chart is not None or title is not None or play_source.suffix != ".c":
            raise ValueError("Pass a standalone .c source without flight parameters")
        code = play_source.read_bytes()
        if not code.strip():
            raise ValueError("Empty play source")
    if out.exists() or kit in out.parents:
        raise ValueError("Use a fresh output directory outside the SDK")
    if HERE.parents[1] in out.parents:
        raise ValueError("Keep the private SDK and backups outside the repository")
    out.mkdir(mode=0o700, parents=True)
    shutil.copytree(kit / "game_sdk", out / "game_sdk", ignore=shutil.ignore_patterns(".git", "build"))
    shutil.copyfile(kit / "partitions.csv", out / "partitions.csv")
    (out / "game0").mkdir()
    for filename in ("sdkconfig", "sdkconfig.defaults", "dependencies.lock"):
        source = kit / "game0" / filename
        if source.is_file():
            shutil.copyfile(source, out / "game0" / filename)
    cache = kit / "game0/managed_components/espressif__esp_codec_dev"
    if cache.is_dir():
        shutil.copytree(cache, out / "game0/managed_components" / cache.name)
    main = out / "game0/main"
    if play_source is None:
        shutil.copytree(HERE / "src", main)
        (main / "level.h").write_text(header)
        metadata = dict(title=title, chart=chart)
    else:
        shutil.copytree(HERE / "open", main)
        for name in ("sound.c", "idf_component.yml"):
            shutil.copyfile(HERE / "src" / name, main / name)
        (main / "play.c").write_bytes(code)
        (main / "CMakeLists.txt").write_text(
            'idf_component_register(SRCS "game0_main.c" "play.c" "sound.c"\n'
            '    INCLUDE_DIRS "." PRIV_REQUIRES game_sdk esp_timer esp_driver_i2s)\n')
        metadata = dict(kind="source", source_sha256=hashlib.sha256(code).hexdigest())
    shutil.copytree(RUNTIME, main / "play_runtime")
    sdk = out / "game_sdk"
    display = sdk / "game_display.c"
    source = display.read_text()
    if "void game_display_flush_rect(" not in source:
        raise ValueError("M1 SDK with staging and flush_rect required")
    # Replace only known staging copies; do not silently double-swap.
    if "static void pack_pixels(" in source:
        start = source.index("static void pack_pixels(")
        end = source.index("\n}", start) + 2
        source = source[:start] + source[end:]
        source = source.replace("pack_pixels(", "play_pack_rgb565_be(")
    else:
        source = source.replace("memcpy(staging, cursor, chunk);",
                                "play_pack_rgb565_be(staging, (const uint16_t *)cursor, chunk / 2);")
        source = source.replace("memcpy(staging + i * row_bytes, src, row_bytes);",
                                "play_pack_rgb565_be(staging + i * row_bytes, src, w);")
    full, partial = source.split("void game_display_flush_rect(")
    if any(part.count("play_pack_rgb565_be(") != 1 for part in (full, partial)):
        raise ValueError("Unknown M1 pixel layout")
    shutil.copyfile(RUNTIME / "rgb565.h", sdk / "rgb565.h")
    display.write_text('#include "rgb565.h"\n' + source)
    project = "flight" if play_source is None else "authored_play"
    config = """cmake_minimum_required(VERSION 3.22)
include($ENV{IDF_PATH}/tools/cmake/project.cmake)
idf_build_set_property(MINIMAL_BUILD ON)
list(APPEND EXTRA_COMPONENT_DIRS "${CMAKE_CURRENT_LIST_DIR}/../game_sdk")
""" + f"project({project})\n"
    if play_source is None:
        config += 'target_link_options(flight.elf PRIVATE "-Wl,--wrap=game_profile_commit" "-Wl,--wrap=launcher_eeprom_init")\n'
    (out / "game0/CMakeLists.txt").write_text(config)
    (out / "level.json").write_text(json.dumps(metadata))


def digest(image):
    return hashlib.sha256(image.read_bytes()).hexdigest()


def image_path(out):
    return out / "game0/build" / ("authored_play.bin" if (out / "game0/main/play.c").exists() else "flight.bin")


def build(out):
    subprocess.run(["idf.py", "-D", "IDF_TARGET=esp32s3", "build"],
                   cwd=out / "game0", check=True)
    image = image_path(out)
    if not 0 < image.stat().st_size <= 0x260000:
        raise ValueError("Invalid app size")
    return image


def preview(args):
    url = f"http://127.0.0.1:{args.port}/"
    if args.source:
        generate(args.kit.resolve(), args.out, args.title, args.chart, args.source)
        args.title = args.source.stem
    elif args.out.exists():
        expected = level(args.title, args.chart)
        if ((args.out / "game0/main/level.h").read_text() != expected
                or (args.out / "preview.sha256").exists()):
            raise ValueError("Use a new output directory for a different or confirmed build")
    else:
        generate(args.kit.resolve(), args.out, args.title, args.chart)
    image = build(args.out)
    with (args.out / "panel.log").open("w") as log:
        proc = subprocess.Popen([sys.executable, str(args.panel), "--app", str(image),
            "--app-name", args.title, "--lcd-endian", "be", "--port", str(args.port),
            "--browser-runtime", str(args.runtime)], stdout=log, stderr=log,
            start_new_session=True)
    for _ in range(100):
        if proc.poll() is not None:
            raise RuntimeError("Preview exited, check panel.log and port")
        if url.rstrip("/") in (args.out / "panel.log").read_text().splitlines():
            with urlopen(url + "device/app", timeout=5) as response:
                if response.read() != image.read_bytes():
                    raise RuntimeError("Preview does not match build")
            (args.out / "preview.sha256").write_text(digest(image))
            print(url, digest(image), flush=True)
            if args.open:
                webbrowser.open(url)
            return
        time.sleep(.1)
    proc.terminate()
    raise TimeoutError("Preview startup timeout")


def confirm(out, approved, adapter):
    image = image_path(out)
    if not re.fullmatch("[0-9a-f]{64}", approved) or approved != (out / "preview.sha256").read_text() or digest(image) != approved:
        raise ValueError("Approval must match the exact preview")
    if digest(build(out)) != approved:
        raise ValueError("Build changed, preview again")
    subprocess.run(["bash", str(adapter.resolve()), str(image), approved], cwd=out, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    commands = parser.add_subparsers(dest="mode", required=True)
    create = commands.add_parser("preview")
    for key in ("kit", "panel", "runtime"):
        create.add_argument("--" + key, type=Path, required=True)
    create.add_argument("--open", action="store_true", help="Open the preview in the default browser")
    create.add_argument("--port", type=int, default=56997)
    mode = create.add_mutually_exclusive_group(required=True)
    mode.add_argument("--source", type=Path)
    mode.add_argument("--title")
    create.add_argument("--chart")
    install = commands.add_parser("confirm")
    install.add_argument("--approved-sha256", required=True)

    args = parser.parse_args()
    args.out = args.out.resolve()
    if args.mode == "preview":
        if bool(args.title) != bool(args.chart):
            parser.error("Use --source alone or --title with --chart")
        preview(args)
    else:
        confirm(args.out, args.approved_sha256, HERE / "temporary-m1.sh")
        if image_path(args.out).name == "authored_play.bin":
            print("Device restored. Review play-specific results; no flight benchmark applied.")
            sys.exit(0)
        result = analyze((args.out / "private/play.log").read_text())
        (args.out / "result.json").write_text(json.dumps(result, indent=2))
        print(result)
        sys.exit(0 if result["passed"] else 1)
