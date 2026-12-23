#!/usr/bin/env python3
"""Verify ESP32-S3 practice application structure and report its purpose."""
import csv
import hashlib
import json
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "project.json").read_text(encoding="utf-8"))
MAX_SIZE = CONFIG["practice_factory_bytes"]


def verify_app(data, max_size=MAX_SIZE):
    if not 0xD0 <= len(data) <= max_size or data[0] != 0xE9:
        raise ValueError("无效的 ESP 应用镜像头或长度")
    if struct.unpack_from("<H", data, 12)[0] != 9 or struct.unpack_from("<I", data, 32)[0] != 0xABCD5432:
        raise ValueError("需要 ESP32-S3 app-only 镜像")
    if not 1 <= data[1] <= 16 or data[23] != 1:
        raise ValueError("镜像分段数或摘要标志无效")
    cursor, checksum = 24, 0xEF
    for _ in range(data[1]):
        if cursor + 8 > len(data):
            raise ValueError("分段头截断")
        _, length = struct.unpack_from("<II", data, cursor)
        cursor += 8
        if not length or length > len(data) - cursor:
            raise ValueError("分段长度无效")
        for byte in data[cursor:cursor + length]:
            checksum ^= byte
        cursor += length
    end = (cursor + 16) & ~15
    expected = end + 32
    if expected != len(data) or data[end - 1] != checksum:
        raise ValueError("镜像长度或校验和无效")
    if hashlib.sha256(data[:end]).digest() != data[end:]:
        raise ValueError("镜像 SHA-256 无效")
    return hashlib.sha256(data).hexdigest()


def check_config():
    if CONFIG["kind"] != "starter-practice" or CONFIG["m1_installable"] is not False or CONFIG["target"] != "esp32s3":
        raise ValueError("根工程只能生成 ESP32-S3 练习产物")
    lines = (ROOT / "partitions.csv").read_text(encoding="utf-8-sig").splitlines()
    rows = [[item.strip() for item in row] for row in csv.reader(lines) if row and not row[0].lstrip().startswith("#")]
    factory = [row for row in rows if row[1:3] == ["app", "factory"]]
    if len(factory) != 1 or len(factory[0]) < 5 or int(factory[0][4], 0) != MAX_SIZE:
        raise ValueError("练习分区与 project.json 的 practice_factory_bytes 不一致")
    return int(factory[0][3], 0)


def verify(build):
    offset = check_config()
    app = build / "aicookie_starter.bin"
    if app.stat().st_size > MAX_SIZE:
        raise ValueError("超过练习 factory 分区")
    data = app.read_bytes()
    digest = verify_app(data)
    if data[80:112].split(b"\0")[0] != b"aicookie_starter":
        raise ValueError("镜像内的项目名与练习工程不符")
    report = {"status": "PASS", "kind": CONFIG["kind"], "m1_installable": False,
              "target": CONFIG["target"], "file": app.name, "bytes": len(data),
              "practice_factory_bytes": MAX_SIZE, "sha256": digest}
    for name in ("s3-merged.bin", "s3-sim-merged.bin"):
        merged = build / name
        if merged.exists():
            if merged.stat().st_size != offset + len(data):
                raise ValueError(f"{name} 长度不符")
            image = merged.read_bytes()
            if image[:1] != b"\xe9" or image[12:14] != b"\x09\x00" or image[offset:] != data:
                raise ValueError(f"{name} 与应用不符")
            report["merged"] = {"file": name, "bytes": len(image), "sha256": hashlib.sha256(image).hexdigest()}
    return report


def write_report(build, report):
    text = json.dumps(report, ensure_ascii=False, indent=2)
    (build / "practice-report.json").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("用法: python3 tools/verify_firmware.py <build_dir>")
    try:
        path = Path(sys.argv[1])
        result = verify(path)
        print(json.dumps(result, ensure_ascii=False))
    except (OSError, ValueError, TypeError, KeyError) as exc:
        sys.exit(f"校验失败 {exc}")
