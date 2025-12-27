#!/usr/bin/env bash
set -euo pipefail
python3 -m pip install -r requirements.txt
if ! command -v npm >/dev/null 2>&1; then
  echo "npm is required to install KaTeX (npm install katex)." >&2
  exit 1
fi
npm install
python3 -m mkdocs serve
