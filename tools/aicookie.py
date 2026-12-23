#!/usr/bin/env python3
"""Tools for the root LVGL practice firmware. WorkBuddy has its own entry point."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

import new_play
from verify_firmware import CONFIG, check_config, verify, write_report

ROOT = Path(__file__).resolve().parents[1]
VERSION = CONFIG["esp_idf"]
PATH_NOTE = ("当前工程路径含空格或非英文字符。如果 Xtensa 报 specs 文件不存在，请另存至英文无空格路径。"
             if " " in str(ROOT) or not str(ROOT).isascii() else "")
CC = os.environ.get("CC") or next((cc for cc in ("cc", "clang", "gcc") if shutil.which(cc)), None)


def environment():
    env = os.environ.copy()
    if not env.get("IDF_PATH"):
        raise ValueError(f"未激活 ESP-IDF，请打开已配置 {VERSION} 的终端")
    idf = Path(env["IDF_PATH"]).resolve()
    cli = idf / "tools/idf.py"
    if not cli.is_file():
        raise ValueError("IDF_PATH 无效，找不到 tools/idf.py")
    venv = env.get("IDF_PYTHON_ENV_PATH")
    python = Path(venv) / ("Scripts/python.exe" if os.name == "nt" else "bin/python") if venv else Path(sys.executable)
    cmd = [str(python), str(cli)]
    actual = subprocess.check_output(cmd + ["--version"], env=env, text=True, stderr=subprocess.STDOUT)
    if not re.search(r"ESP-IDF v" + re.escape(VERSION) + r"(?:-dirty)?(?:\s|$)", actual):
        raise ValueError(f"需要 ESP-IDF {VERSION}，当前 {actual.strip()}")
    for tool in ("xtensa-esp32s3-elf-gcc", "cmake", "ninja"):
        if not shutil.which(tool):
            raise ValueError(f"缺少 {tool}，请检查已激活的 IDF 环境")
    return cmd, env


def doctor():
    try:
        environment()
        status, detail = "AVAILABLE", VERSION
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        status, detail = "NOT RUN", str(exc)
    return {"python": sys.version.split()[0], "project_kind": CONFIG["kind"], "target": CONFIG["target"],
            "entry": new_play.entry()[1][2], "host_c_compiler": shutil.which(CC) if CC else None,
            "path_note": PATH_NOTE,
            "expected_idf": VERSION, "practice_build": status, "idf": detail, "m1_installable": False,
            "workbuddy": "python3 workbuddy.py --help", "device_tests": "NOT RUN"}


def idf_step(cmd, env):
    # Drop the generic device instructions printed by IDF after a successful build.
    result = subprocess.run(list(map(str, cmd)), cwd=ROOT, env=env, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, errors="replace")
    text = result.stdout.split("Project build complete. To flash")[0]
    if result.returncode:
        print(text, file=sys.stderr)
        raise ValueError(f"ESP-IDF 退出码 {result.returncode}")
    for line in text.splitlines():
        if "warning:" in line.lower() or "binary size" in line.lower():
            print(line)


def identity():
    source = new_play.entry()[1][2]
    path = new_play.checked_file(source)
    return {"entry": "main/" + source, "entry_sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def build(sim=False):
    check_config()
    info = identity()
    if PATH_NOTE:
        print(PATH_NOTE, file=sys.stderr)
    cmd, env = environment()
    folder = ROOT / ("build-sim" if sim else "build")
    sdkconfig = ROOT / ("sdkconfig.sim" if sim else "sdkconfig.s3")
    defaults = [ROOT / "sdkconfig.defaults"]
    if sim:
        extra = ROOT / "sdkconfig.sim.defaults"
        settings = "CONFIG_AICOOKIE_SIM_PANEL=y\nCONFIG_AICOOKIE_BLE_PROV=n\n"
        if extra.exists() and extra.read_text(encoding="utf-8") != settings:
            raise ValueError(f"已有不同配置 {extra.name}，请先另存")
        if not extra.exists():
            extra.write_text(settings, encoding="utf-8")
        defaults.append(extra)
    env["SDKCONFIG_DEFAULTS"] = ";".join(map(str, defaults))
    env["IDF_TARGET"] = CONFIG["target"]
    inputs = defaults + [ROOT / "project.json", ROOT / "partitions.csv", *sorted(ROOT.glob("*/idf_component.yml")),
                         *sorted(ROOT.glob("components/*/idf_component.yml"))]
    config_id = hashlib.sha256(b"\0".join([str(ROOT).encode(), str(cmd).encode(),
                                         *(path.read_bytes() for path in inputs)])).hexdigest()
    marker = folder / "aicookie-config"
    if marker.exists():
        if marker.read_text(encoding="utf-8") != config_id:
            raise ValueError(f"工具或配置发生改变，请另存 {folder.name} 和 {sdkconfig.name} 再构建")
    elif (folder.exists() and any(folder.iterdir())) or sdkconfig.exists():
        raise ValueError(f"已有外部构建目录或配置，请另存 {folder.name} 和 {sdkconfig.name} 再构建")
    folder.mkdir(exist_ok=True)
    if not marker.exists():
        marker.write_text(config_id, encoding="utf-8")
    base = cmd + ["-B", folder, "-D", f"SDKCONFIG={sdkconfig}", "-D", f"IDF_TARGET={CONFIG['target']}"]
    start = time.monotonic()
    print(f"开始 ESP32-S3 练习构建，入口 {info['entry']}，缓存 {folder.name}", flush=True)
    idf_step(base + ["build"], env)
    with (folder / "aicookie_starter.elf").open("rb") as stream:
        elf = stream.read(52)
    if len(elf) != 52 or elf[:7] != b"\x7fELF\x01\x01\x01" or int.from_bytes(elf[18:20], "little") != 94:
        raise ValueError("ELF 架构不是 Xtensa")
    compiled = json.loads((folder / "compile_commands.json").read_text(encoding="utf-8"))
    if not any((Path(x["directory"]) / x["file"]).resolve() == ROOT / info["entry"] for x in compiled):
        raise ValueError("编译清单中缺少所选入口")
    merged = folder / ("s3-sim-merged.bin" if sim else "s3-merged.bin")
    print("合并镜像，核对架构、分区、镜像结构与文件摘要", flush=True)
    idf_step(base + ["merge-bin", "-o", merged], env)
    result = verify(folder)
    if identity() != info or not merged.is_file():
        raise ValueError("构建期间入口已变更，或未生成合并镜像")
    result.update(info, esp_idf=VERSION, config_sha256=config_id)
    write_report(folder, result)
    print(f"练习构建完成，耗时 {time.monotonic() - start:.2f} 秒。禁止上传或安装到 M1。")


def verify_selected(folder):
    result = verify(folder)
    report = folder / "practice-report.json"
    if report.exists():
        prior = json.loads(report.read_text(encoding="utf-8"))
        if any(prior.get(k) != v for k, v in {**result, **identity()}.items()) or prior.get("merged") != result.get("merged"):
            raise ValueError("校验结果与上次构建或当前入口不符，请重新构建")
        result = prior
    print(json.dumps(result, ensure_ascii=False, indent=2))


def run_tests():
    check_config()
    info = identity()
    for name in ("AGENTS.md", "README.md", "CMakeLists.txt", "sdkconfig.defaults", "docs/platform/玩法规范.md",
                 "components", "skills", "tools", "templates/minimal-play/play_main.c"):
        if not (ROOT / name).exists():
            raise ValueError(f"缺少路径 {name}")
    for script in (["tools/check_pins.py"],
                   ["-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py"]):
        subprocess.run([sys.executable] + script, cwd=ROOT, check=True)
    if not CC:
        raise ValueError("缺少本机 C 编译器，请准备 cc、clang 或 gcc")
    cases = {"test_input_fsm": ["-Icomponents/input_abstraction/include", "-Icomponents/input_abstraction/src",
                                "components/input_abstraction/src/input_fsm.c"],
             "test_play_runtime": ["-Imain"]}
    with tempfile.TemporaryDirectory(prefix="aicookie-host-") as temp:
        for name, flags in cases.items():
            binary = Path(temp) / (name + (".exe" if os.name == "nt" else ""))
            subprocess.run([CC, "-std=c11", "-Wall", "-Wextra", "-Werror", *flags,
                            f"tests/{name}.c", "-o", str(binary)], cwd=ROOT, check=True)
            subprocess.run([str(binary)], cwd=ROOT, check=True)
            print(name, "PASS")
    subprocess.run([sys.executable, "tools/check_repo.py", "links"], cwd=ROOT, check=True)
    print(json.dumps({**info, "static": "PASS", "host": "PASS", "build": "NOT RUN",
                      "simulator": "NOT RUN", "device": "NOT RUN", "font_coverage": "NOT RUN",
                      "forbidden_api_audit": "NOT RUN"}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("doctor", "list", "reset", "test"):
        commands.add_parser(name)
    for name in ("init", "select"):
        commands.add_parser(name).add_argument("name")
    commands.add_parser("build").add_argument("--sim", action="store_true", help="只构建现有仿真配置")
    commands.add_parser("verify").add_argument("directory", type=Path, nargs="?", default=ROOT / "build")
    args = parser.parse_args()
    if args.command == "doctor":
        print(json.dumps(doctor(), ensure_ascii=False, indent=2))
    elif args.command == "list":
        new_play.show()
    elif args.command in ("init", "select"):
        new_play.choose(args.name, create=args.command == "init")
    elif args.command == "reset":
        new_play.select(new_play.DEFAULT)
    elif args.command == "build":
        build(args.sim)
    elif args.command == "test":
        run_tests()
    elif args.command == "verify":
        verify_selected(args.directory)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        sys.exit(f"FAIL · {exc}")
