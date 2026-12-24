#!/usr/bin/env bash
# Run with bash even if a ZIP extraction drops executable permissions.
set -eu
tools=$(cd -- "$(dirname -- "$0")" && pwd)
guide="$tools/../docs/development/engineering/environment-setup.md"
system=$(uname -s)
if [[ "$system" = Linux && ( -n "${WSL_DISTRO_NAME:-}" || "$(uname -r)" = *[Mm]icrosoft* ) ]]; then
  system="Linux (WSL)"
fi
printf 'Host: %s %s (bash %s)\n' "$system" "$(uname -m)" "$BASH_VERSION" >&2
# Avoid launching macOS installation dialogs through a system placeholder.
skip_apple=false
if [[ "$system" = Darwin ]] && ! /usr/bin/xcode-select -p >/dev/null 2>&1; then
  skip_apple=true
  echo "Xcode developer directory not active. Check Command Line Tools." >&2
fi
for name in python3 python; do
  python=$(type -P "$name") || continue
  if [[ "$skip_apple" = true && "$python" = /usr/bin/python* ]]; then
    continue
  fi
  if "$python" -I -c 'import sys; sys.exit(sys.version_info < (3, 9))' >/dev/null 2>&1; then
    exec "$python" -I -X utf8 "$tools/creator.py" doctor
  fi
done
printf 'No usable Python 3.9+ found. Check the installation and PATH, then rerun. See %s\n' "$guide" >&2
exit 2
