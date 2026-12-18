#!/usr/bin/env python3
"""Find shimmer / moire / z-fighting / shadow flicker in rendered frames (Clip Studio quality gate).

usage: python3 flicker_scan.py <dir> [--tile 24] [--thresh 0.035] [--min-tiles 3]
  <dir> holds triples t_<f>_0.png, t_<f>_1.png, t_<f>_2.png (frames f, f+1, f+2), made by:
      node scripts/cs/stills.mjs --comp <Id> --out <dir> --count 30 --triples
How it works: real motion changes a pixel once or smoothly (A->B->C), glitches flip it back and forth
(A->B->A). Per pixel: alt = max(0, min(|a-b|, |b-c|) - |a-c|/2). Tiles whose mean alt is above --thresh
are flagged. A heat map is written to <dir>/flicker_<f>.jpg for every flagged frame, and a report to
<dir>/flicker_report.md. Exit code 1 if any frame is flagged.
"""
import argparse, glob, os, re, sys
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("dir"); ap.add_argument("--tile", type=int, default=24)
ap.add_argument("--thresh", type=float, default=0.035); ap.add_argument("--min-tiles", type=int, default=3)
a = ap.parse_args()

load = lambda p: np.asarray(Image.open(p).convert("L"), np.float32) / 255.0
frames = sorted({int(m.group(1)) for p in glob.glob(os.path.join(a.dir, "t_*_0.*"))
                 if (m := re.search(r"t_(\d+)_0\.", p))})
if not frames:
    sys.exit("no triples t_<f>_0/1/2 found: render them with stills.mjs --triples")
rows, flagged = [], 0
for f in frames:
    ps = [glob.glob(os.path.join(a.dir, f"t_{f}_{k}.*"))[0] for k in range(3)]
    A, B, C = (load(p) for p in ps)
    alt = np.maximum(0, np.minimum(abs(A - B), abs(B - C)) - abs(A - C) / 2)
    T = a.tile; h, w = (alt.shape[0] // T) * T, (alt.shape[1] // T) * T
    tiles = alt[:h, :w].reshape(h // T, T, w // T, T).mean((1, 3))
    bad = tiles > a.thresh
    n = int(bad.sum()); worst = float(tiles.max())
    motion = float(abs(A - C).mean())
    status = "FLICKER" if n >= a.min_tiles else "ok"
    if status != "ok":
        flagged += 1
        rgb = np.stack([B * 255] * 3, -1).astype(np.uint8)
        heat = np.kron(np.clip(tiles / (a.thresh * 3), 0, 1), np.ones((T, T)))
        rgb[:h, :w, 0] = np.clip(rgb[:h, :w, 0] * (1 - heat) + 255 * heat, 0, 255).astype(np.uint8)
        ys, xs = np.nonzero(bad)
        for y, x in zip(ys, xs):  # outline flagged tiles
            rgb[y * T:(y + 1) * T, [x * T, (x + 1) * T - 1], :] = (255, 230, 0)
            rgb[[y * T, (y + 1) * T - 1], x * T:(x + 1) * T, :] = (255, 230, 0)
        Image.fromarray(rgb).save(os.path.join(a.dir, f"flicker_{f}.jpg"), quality=85)
        ys_pct = f"rows {ys.min() * T * 100 // alt.shape[0]}-{(ys.max() + 1) * T * 100 // alt.shape[0]} % from top"
    else:
        ys_pct = ""
    rows.append(f"| {f} | {status} | {n} | {worst:.3f} | {motion:.3f} | {ys_pct} |")
    print(f"frame {f:6d}  {status:7s}  flagged tiles {n:4d}  worst {worst:.3f}  motion {motion:.3f}  {ys_pct}")
rep = ["# Flicker scan", "", f"tile {a.tile}px, threshold {a.thresh}, min tiles {a.min_tiles}", "",
       "| frame | status | tiles | worst | motion | where |", "|---|---|---|---|---|---|", *rows, "",
       f"**{flagged} of {len(frames)} frames flagged.** Fixes: references/world-quality.md, section 2."]
open(os.path.join(a.dir, "flicker_report.md"), "w").write("\n".join(rep))
print(f"{flagged}/{len(frames)} flagged -> {os.path.join(a.dir, 'flicker_report.md')}")
sys.exit(1 if flagged else 0)
