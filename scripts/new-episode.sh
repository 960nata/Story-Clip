#!/usr/bin/env bash
# Scaffold a new episode (clip-studio skill). Run from the project root.
# usage: bash new-episode.sh <NN> "<Judul>" [slug]
#   -> storyboard/ep<NN>-<slug>-naskah.md, out-ep<NN>-<slug>/{voice,sfx,music,stills}, plan.json, judul_deskripsi
# Existing files are never overwritten.
set -euo pipefail
SKILL="$(cd "$(dirname "$0")/.." && pwd)"
NN="${1:?episode number}"; TITLE="${2:?title}"
SLUG="${3:-$(echo "$TITLE" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g; s/^-|-$//g' | cut -c1-30)}"
OUT="out-ep${NN}-${SLUG}"; NASKAH="storyboard/ep${NN}-${SLUG}-naskah.md"
mkdir -p storyboard edit-notes "$OUT"/{voice,sfx,music,stills}
put() { if [ -e "$2" ]; then echo "keep   $2 (exists)"; else sed "s/Ep\.NN/Ep.${NN}/g; s/<Judul hook>/${TITLE//\//\\/}/" "$1" > "$2"; echo "create $2"; fi; }
put "$SKILL/templates/naskah.md" "$NASKAH"
put "$SKILL/templates/plan.example.json" "$OUT/plan.json"
put "$SKILL/templates/judul_deskripsi.md" "edit-notes/ep${NN}_judul_deskripsi.md"
put "$SKILL/templates/brief.md" "$OUT/BRIEF.md"
put "$SKILL/templates/casting.md" "$OUT/casting.md"
put "$SKILL/templates/cast.example.json" "$OUT/cast.json"
echo "Next: write $NASKAH -> fact check -> casting ($OUT/casting.md + cast.json) -> user approval -> audio into $OUT/voice -> python3 $SKILL/scripts/mix.py $OUT/plan.json"
