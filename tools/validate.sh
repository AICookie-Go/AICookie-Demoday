#!/usr/bin/env bash
# Root LVGL practice checks only. WorkBuddy and device checks are independent.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
case "${1:-all}" in
  --static) exec python3 "$root/tools/aicookie.py" test ;;
  --firmware) exec python3 "$root/tools/aicookie.py" build ;;
  all|--all)
    python3 "$root/tools/aicookie.py" test
    exec python3 "$root/tools/aicookie.py" build ;;
  *) echo "用法: $0 [--static|--firmware|--all]" >&2; exit 2 ;;
esac
