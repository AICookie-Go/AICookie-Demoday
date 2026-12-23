#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
: "${M1_KIT:?Select the local M1 SDK}" "${M1_PANEL:?Select s3_simulator.py}" "${M1_RUNTIME:?Select the browser runtime}"
[[ $# = 2 ]] || { echo 'Usage: create.sh --source play.c OR create.sh "TITLE" "0011011010100101"' >&2; exit 2; }
if [[ "$1" = "--source" ]]; then
    inputs=(--source "$2")
else
    inputs=(--title "$1" --chart "$2")
fi
parent="${M1_OUTPUT:-$HOME/.aicookie/plays}"
mkdir -p "$parent"
out="$(mktemp -d "$parent/play.XXXXXXXX")/project"
echo "Project: $out"
args=(--port "${M1_PREVIEW_PORT:-56997}")
if [[ "${M1_REUSE_TAB:-0}" != 1 ]]; then args+=(--open); fi
python3 "$here/flow.py" "$out" preview --kit "$M1_KIT" --panel "$M1_PANEL" \
  --runtime "$M1_RUNTIME" "${inputs[@]}" "${args[@]}"
