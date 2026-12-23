#!/usr/bin/env bash
# Local engineering fixture only. Never distribute its reference files.
set -euo pipefail
umask 077
ref=${M1_FIXTURE:?Provide an absolute path to the provisioned device reference}
port=${M1_PORT:?Select the physical M1 serial device}
here="$(cd "$(dirname "$0")" && pwd)"
[[ "$ref" = /* && -c "$port" && ( "$1" = "$PWD/game0/build/flight.bin" || "$1" = "$PWD/game0/build/authored_play.bin" ) ]]
python3 - "$1" "$2" "$ref" <<'PY'
import hashlib
import sys
from pathlib import Path
image, expected, ref = sys.argv[1:]
data = Path(image).read_bytes()
if not data or len(data) > 0x260000 or hashlib.sha256(data).hexdigest() != expected:
    raise SystemExit("Unapproved firmware")
ref = Path(ref)
ota = (ref / "temporary-otadata.bin").read_bytes()
if len(ota) != 8192 or int.from_bytes(ota[:4], "little") != 4 or ota[4096:] != b"\xff"*4096:
    raise SystemExit("Expected the prevalidated fourth-slot test record")
table = (ref / "partition-table.bin").read_bytes()
for kind, sub, addr, size in [(1, 0, 0xf000, 8192), (0, 19, 0xcf0000, 0x2f0000)]:
    entry = bytes([0xaa,0x50,kind,sub])+addr.to_bytes(4,"little")+size.to_bytes(4,"little")
    if not any(table[i:i+12] == entry for i in range(0,len(table),32)):
        raise SystemExit("Unsupported partition layout")
PY
mkdir private
esp() {
    local after="$1"
    shift
    esptool --chip esp32s3 -p "$port" -b 921600 --after "$after" "$@" >>private/device.log 2>&1
}
readback() {
    esp no-reset read-flash 0x8000 0x1000 "private/table$1"
    cmp "private/table$1" "$ref/partition-table.bin"
    esp no-reset read-flash 0xf000 0x2000 "private/ota$1"
    cmp "private/ota$1" "$ref/otadata.bin"
    esp hard-reset read-flash 0xcf0000 0x2f0000 "private/slot$1"
    cmp "private/slot$1" "$ref/game_3-backup.bin"
}
restore() {
    trap - EXIT
    echo RESTORING
    esp no-reset write-flash 0xf000 private/ota.orig 0xcf0000 private/slot.orig
    readback .after
    for f in table ota slot; do cmp "private/$f.orig" "private/$f.after"; done
    echo RESTORED_VERIFIED
}
trap 'esp hard-reset chip-id || true' EXIT
readback .orig
trap restore EXIT
echo BACKUP_OK
esp no-reset write-flash 0xcf0000 "$1"
esp hard-reset write-flash 0xf000 "$ref/temporary-otadata.bin"
python3 "$here/listen.py" "$port" >private/play.log
