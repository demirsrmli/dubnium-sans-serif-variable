#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1798243200
mkdir -p ../fonts/{ttf,variable,webfonts}
python design.py
fontmake -m DubniumSerif.designspace -o variable --keep-direction --keep-overlaps \
  --no-production-names --output-path '../fonts/variable/DubniumSerif[wght].ttf'
python finish.py
