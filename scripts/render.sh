#!/usr/bin/env bash
# Chunked, resumable Remotion render (clip-studio skill).
# usage (from the Remotion project root):
#   bash render.sh <CompositionId> <out.mp4> [--chunks 8] [--scale 1] [--concurrency 1] [--props '{"lang":"id"}']
# Each chunk goes to <out>_chunks/cNN.mp4. Finished chunks are skipped on re-run. Then they are joined
# without re-encoding, and <out>_chunks/done.txt is written. Never overwrites an existing <out.mp4>.
set -euo pipefail
COMP="${1:?composition id}"; OUT="${2:?output mp4}"; shift 2
CHUNKS=8; SCALE=1; CONC=1; PROPS='{}'
while [ $# -gt 0 ]; do case "$1" in
  --chunks) CHUNKS="$2"; shift 2;; --scale) SCALE="$2"; shift 2;;
  --concurrency) CONC="$2"; shift 2;; --props) PROPS="$2"; shift 2;;
  *) echo "unknown option $1"; exit 1;; esac; done
[ -e "$OUT" ] && { echo "$OUT already exists: bump the version (_v2, _v3) instead of overwriting"; exit 1; }
CLI=node_modules/@remotion/cli/remotion-cli.js
[ -f "$CLI" ] || { echo "run this from the Remotion project root (no $CLI)"; exit 1; }
ENTRY=src/index.tsx; [ -f "$ENTRY" ] || ENTRY=src/index.ts
FF="ffmpeg"; command -v ffmpeg >/dev/null || FF="node $CLI ffmpeg"

# total frames from the composition list
TOTAL=$(node "$CLI" compositions "$ENTRY" --props="$PROPS" 2>/dev/null | awk -v c="$COMP" '$1==c {print $4; exit}')
[ -n "${TOTAL:-}" ] || { echo "composition $COMP not found (check: node $CLI compositions $ENTRY)"; exit 1; }
echo "$COMP: $TOTAL frames in $CHUNKS chunks"
DIR="${OUT%.mp4}_chunks"; mkdir -p "$DIR"; : > "$DIR/list.txt"
SIZE=$(( (TOTAL + CHUNKS - 1) / CHUNKS ))
for ((k=0; k<CHUNKS; k++)); do
  A=$(( k * SIZE )); B=$(( A + SIZE - 1 )); [ $B -ge $TOTAL ] && B=$(( TOTAL - 1 )); [ $A -gt $B ] && break
  F=$(printf "%s/c%02d.mp4" "$DIR" "$k")
  echo "file '$(basename "$F")'" >> "$DIR/list.txt"
  if [ -s "$F.ok" ]; then echo "chunk $k ($A-$B) done, skipping"; continue; fi
  echo "chunk $k: frames $A-$B"
  node "$CLI" render "$ENTRY" "$COMP" "$F" --frames="$A-$B" --props="$PROPS" --codec=h264 --crf=16 \
    --image-format=jpeg --jpeg-quality=95 --gl=angle --concurrency="$CONC" --timeout=180000 --scale="$SCALE"
  echo ok > "$F.ok"
done
( cd "$DIR" && $FF -hide_banner -loglevel error -f concat -safe 0 -i list.txt -c copy "../$(basename "$OUT")" )
echo "end ok=1 $(date)" > "$DIR/done.txt"
echo "DONE -> $OUT   (QA: python3 short_qa.py $OUT <qa dir>)"
