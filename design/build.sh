#!/usr/bin/env bash
# Redraws everything in assets/. Needs uv.
set -euo pipefail
cd "$(dirname "$0")"
uv run -q --no-project --python 3.13 --with uharfbuzz python build.py
