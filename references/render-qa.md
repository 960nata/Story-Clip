# Stills QA and render

## Before any full render
1. `node scripts/cs/stills.mjs --comp <Id> --out <dir> --count 50 --scale 0.5` gives evenly spaced stills
   (~1.5 s each on GPU).
2. `python3 $SKILL/scripts/contact_sheet.py <dir> 16 8` makes numbered sheets. Look at every tile for:
   - cut-off limbs or props, characters inside benches or walls, floating feet
   - wrong-era models, duplicated buildings, props visible outside their shot
   - text in the bottom 25 %, blank or black frames, post-processing missing
3. Fix, render the stills again (`stills_v2`), and compare.
4. Mid-shot spot checks: put the timestamps you worry about in the HANDOFF ("cek 44,0 dtk senapan").

## Render
- Always `--gl=angle`. Big worlds use `--concurrency=1` (else GPU out-of-memory) and `--timeout=180000`.
- `bash $SKILL/scripts/render.sh <Id> <out.mp4> --chunks 8` renders frame ranges into `<out>_chunks/`. It **resumes**
  (skips finished chunks), concatenates without re-encoding, and writes `<out>_chunks/done.txt`.
- Optional supersample: `--scale 1.5` and then a downscale to 1080x1920 (Ep.11). 2K delivery: `--scale 1.3333`.
- Direct CLI (small comps):
  `npx remotion render src/index.tsx <Id> ../clips/<Id>-1080p-v1.mp4 --codec=h264 --image-format=jpeg --jpeg-quality=95 --gl=angle --concurrency=1 --timeout=180000`

## Known traps
- Headless + EffectComposer (AO, lens, bloom) can render **blank**. Things tried without success: angle,
  swangle, egl, vulkan, real Chrome, dpr 0.5. The workaround is to render without the composer or to bake the
  look into materials. Always check one still.
- `bundle()` leaks ~290 MB per call into temp. A day of drafts filled a 36 GB disk. Use `lib/bundle.mjs`
  (it cleans up on exit).
- A test with placeholder canvas or vegetation proves timing only. It does not prove shaders or pixels.
- Never render over an old file. Bump `_vN`.

## After render
`python3 $SKILL/scripts/short_qa.py <mp4> <qa dir>` reports specs, loudness, silences, black/white/frozen/pop frames
and 2 s contact sheets. It needs a full ffmpeg + ffprobe on PATH (Remotion's bundled ffmpeg lacks `ebur128`):
macOS without Homebrew: download ffmpeg + ffprobe from https://evermeet.cx/ffmpeg/ into `~/.local/bin`. Play it once at normal speed to check walk smoothness, lip sync and SFX hits.
