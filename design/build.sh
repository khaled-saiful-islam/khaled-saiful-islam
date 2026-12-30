#!/usr/bin/env bash
# Redraws everything in assets/. Needs uv and Google Chrome.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p ../assets
chrome="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

uv run -q --no-project --with uharfbuzz --with fonttools python panels.py &
panels=$!

"$chrome" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files \
  --user-data-dir="$work/chrome" --default-background-color=00000000 --force-device-scale-factor=2 \
  --window-size=824,1260 --screenshot="$work/cards.png" "file://$PWD/cards.html" 2>/dev/null
uv run -q --no-project --with pillow python cut_cards.py "$work/cards.png"
wait "$panels"
