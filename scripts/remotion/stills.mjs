// Evenly spaced stills of any composition for a defect check (clip-studio skill).
// usage (from the Remotion project root):
//   node scripts/cs/stills.mjs --comp Singapore28 [--out out/stills] [--count 50] [--scale 0.5]
//                              [--frames 0,450,1200] [--entry src/index.tsx] [--props '{"lang":"id"}']
//                              [--triples]  also frames f+1, f+2 as PNG t_<f>_0/1/2 for flicker_scan.py
// Writes <out>/x_<frame>.jpg. Then: python3 contact_sheet.py <out> 16 8
import fs from "node:fs";
import path from "node:path";
import { bundle } from "./lib/bundle.mjs";
import { renderStill, selectComposition } from "@remotion/renderer";
import { browserExecutable, chromiumOptions } from "./lib/chrome.mjs";

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const comp = opt("--comp");
if (!comp) { console.error("missing --comp <CompositionId>"); process.exit(1); }
const out = opt("--out", `out/stills_${comp}`);
const count = Number(opt("--count", "50"));
const scale = Number(opt("--scale", "0.5"));
const entry = opt("--entry", fs.existsSync("src/index.tsx") ? "src/index.tsx" : "src/index.ts");
const inputProps = JSON.parse(opt("--props", "{}"));
fs.mkdirSync(out, { recursive: true });

const serveUrl = await bundle({ entryPoint: path.resolve(entry), publicDir: path.resolve("public") });
const composition = await selectComposition({ serveUrl, id: comp, inputProps, browserExecutable, chromiumOptions, timeoutInMilliseconds: 240000 });
const total = composition.durationInFrames;
const frames = opt("--frames")
  ? opt("--frames").split(",").map(Number)
  : [...new Set(Array.from({ length: count }, (_, i) => Math.round((i * (total - 1)) / Math.max(count - 1, 1))))];
console.log(`${comp}: ${total} frames, rendering ${frames.length} stills -> ${out}`);
const triples = args.includes("--triples");
for (const f0 of frames) {
  const set = triples ? [0, 1, 2].map((k) => [Math.min(f0 + k, total - 1), path.join(out, `t_${f0}_${k}.png`)])
                      : [[f0, path.join(out, `x_${f0}.jpg`)]];
  for (const [f, file] of set) {
    const t0 = Date.now();
    await renderStill({ composition, serveUrl, frame: f, output: file, inputProps, ...(triples ? { imageFormat: "png" } : { imageFormat: "jpeg", jpegQuality: 90 }), scale, browserExecutable, chromiumOptions, timeoutInMilliseconds: 240000 });
    console.log(`frame ${f} -> ${file} (${((Date.now() - t0) / 1000).toFixed(1)} s)`);
  }
}
console.log("ALLDONE", frames.length);
