#!/bin/sh
# Worldwide bake, then GO Kitchener rail shapes that actually enter this city.
# The worldwide shapes step keeps the most-used trip of each route; on the
# Kitchener line those trips often stay in Toronto, so the local line is missing.
# GO buses 30 and 31 share short names with GRT routes and are filled the same way.
set -e
: "${ROOT:?run this with: npm run bake}"
cd "$ROOT"
sh tools/bake/world.sh
PY=$ROOT/.geo/venv-world/bin/python
"$PY" cities/kitchener-waterloo/bake/go_lines.py "$G" "$OUT"
