#!/usr/bin/env bash
# Assemble a working video project from the repo's artwork: ./setup.sh <new empty folder>
# Then: write your script in voice.py, make the voice, adapt anime/render_anime.py, mix, encode. See README.md.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; LIB="$(dirname "$HERE")"; ROOT="$(cd "$LIB/../../.." && pwd)"; OUT="$1"
mkdir -p "$OUT/anime" "$OUT/fonts/fraunces" "$OUT/fonts/ibm-plex-sans" "$OUT/fonts/dejavu"
cp "$HERE"/*.py "$HERE"/timings.json "$OUT/"; cp "$HERE"/anime/*.py "$OUT/anime/"
python3 - "$LIB" "$ROOT" "$OUT" <<'PY'
import sys
from PIL import Image
lib, root, out = sys.argv[1:]
for a, b in (("reference/story-reference.webp", "anime/story.png"), ("reference/clients-reference.webp", "anime/clients.png"), ("reference/poses-reference.webp", "anime/poses.png")):
    Image.open(f"{lib}/{a}").save(f"{out}/{b}")
Image.open(f"{root}/assets/aicoachalex-mark.png").convert("RGBA").save(f"{out}/mark.png")
PY
echo "Still needed in $OUT: hero.webp (the article cover), anime/marketingskills.png, open-seo.png, n8n.png"
echo "(or the cards for your own topic: https://opengraph.githubassets.com/1/<owner>/<repo>), and the fonts listed in README.md."
