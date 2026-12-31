#!/bin/bash
cd -- "$(dirname -- "$0")" || exit 1
if ! command -v python3 >/dev/null 2>&1 || ! python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' 2>/dev/null; then
  printf '\nFast Ramp AI needs Python 3.10 or later.\nInstall Python from https://www.python.org/downloads/ then open this launcher again.\n'
  read -r -p "Press Return to close."
  exit 1
fi
python3 fastramp_app.py
result=$?
if [ "$result" -ne 0 ]; then
  read -r -p "Press Return to close."
fi
exit "$result"
