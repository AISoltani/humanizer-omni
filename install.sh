#!/bin/sh
# Install Humanizer Omni into every AI tool on this computer. Options: --all --mcp --cli --list --uninstall
cd "$(dirname "$0")" || exit 1
if command -v python3 >/dev/null 2>&1; then exec python3 install.py "$@"; fi
if command -v python >/dev/null 2>&1; then exec python install.py "$@"; fi
echo "Python 3.8 or newer is required: https://www.python.org/downloads/" >&2
exit 1
