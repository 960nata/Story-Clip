#!/usr/bin/env python3
"""One-pass audio mix for a history short -> mix.mp3 + timeline.json + subs.srt.

usage: python3 mix.py plan.json [--dry]
  plan.json: see templates/plan.example.json. Paths are relative to plan["base"] (default: the plan's folder).
  lines  : voice clips in order. Each starts at previous_end + gap, or at a fixed "start" (seconds).
           "subtitle_only": true + "dur": N  -> no audio, subtitle cue only (for bad TTS blips).
  sfx    : {"file", "at": seconds | line id, "offset", "vol"}
  music  : {"file", "vol", "duck": true}  (sidechain-ducked under the voice)
  --dry  : print the timeline only, no ffmpeg mix.

ffmpeg: $FFMPEG, then ffmpeg on PATH, then the one bundled with Remotion (node_modules/@remotion/cli).
"""
import json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def remotion_cli():
    env = os.environ.get("HS_REMOTION")
    cands = [Path(env)] if env else []
    here = Path.cwd()
    for p in [here, *here.parents]:
        cands += [p, p / "remotion-shorts"]
    for c in cands:
        cli = c / "node_modules/@remotion/cli/remotion-cli.js"
        if cli.exists():
            return str(cli)
    return None


def tool(name):
    if os.environ.get(name.upper()):
        return [os.environ[name.upper()]]
    if shutil.which(name):
        return [name]
    cli = remotion_cli()
    if cli:
        return ["node", cli, name]
    sys.exit(f"{name} not found: install it (install.sh) or set HS_REMOTION to a Remotion project folder")


def duration(ffprobe, path):
    r = subprocess.run(ffprobe + ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        sys.exit(f"cannot read duration of {path}: {r.stderr.strip()[:200]}")


def ts(x):
    ms = int(round(x * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    plan_path = Path(sys.argv[1]).resolve()
    dry = "--dry" in sys.argv
    P = json.loads(plan_path.read_text(encoding="utf-8"))
    base = (plan_path.parent / P.get("base", ".")).resolve()
    fps = P.get("fps", 30)
    ffmpeg, ffprobe = tool("ffmpeg"), tool("ffprobe")

    # measure all clips in parallel (the bundled ffprobe starts node each time)
    for L in P["lines"]:
        if not L.get("subtitle_only") and not (base / L["file"]).exists():
            sys.exit(f"missing voice file: {base / L['file']}")
    for s in P.get("sfx", []) + ([P["music"]] if P.get("music") else []):
        if not (base / s["file"]).exists():
            sys.exit(f"missing file: {base / s['file']}")
    with ThreadPoolExecutor(8) as ex:
        durs = list(ex.map(lambda L: float(L["dur"]) if L.get("subtitle_only") else duration(ffprobe, base / L["file"]), P["lines"]))

    # place the lines
    t, placed = float(P.get("lead_in", 0.3)), []
    for i, L in enumerate(P["lines"]):
        d = durs[i]
        if "start" in L:
            s = float(L["start"])
            if placed and s < placed[-1]["end"] - 0.01:
                print(f"WARNING {L['id']}: fixed start {s:.2f} overlaps previous line (ends {placed[-1]['end']:.2f})")
        else:
            s = t + (float(L.get("gap", 0.4)) if i else 0.0)
        placed.append({**L, "start": round(s, 3), "end": round(s + d, 3), "dur": round(d, 3)})
        t = s + d
    END = round(t + float(P.get("tail", 1.5)), 3)
    if P.get("duration"):
        END = max(END, float(P["duration"]))
    idx = {p["id"]: p for p in placed}

    # timeline: visual shots are contiguous (a shot lasts until the next line starts)
    shots = []
    for k, p in enumerate(placed):
        a = 0.0 if k == 0 else p["start"]
        b = placed[k + 1]["start"] if k + 1 < len(placed) else END
        shots.append({"id": p["id"], "start": round(a, 3), "end": round(b, 3), "speech": [p["start"], p["end"]],
                      "a": round(a * fps), "b": round(b * fps), "speaker": p.get("speaker", "narrator"),
                      "text": p.get("text", ""), "visual": p.get("visual", "")})
    out_mix = base / P.get("out", "mix.mp3")
    timeline = {"fps": fps, "duration": END, "frames": int(round(END * fps)), "mix": out_mix.name, "shots": shots}
    (base / P.get("timeline", "timeline.json")).write_text(json.dumps(timeline, ensure_ascii=False, indent=2), encoding="utf-8")

    srt = []
    for n, p in enumerate([p for p in placed if p.get("text")], 1):
        label = f"[{p['speaker']}] " if p.get("speaker") else ""
        srt.append(f"{n}\n{ts(p['start'])} --> {ts(p['end'])}\n{label}{p['text']}\n")
    (base / P.get("srt", "subs.srt")).write_text("\n".join(srt), encoding="utf-8")

    for s in shots:
        print(f"{s['id']:>6}  {s['start']:7.2f} - {s['end']:7.2f}  frames {s['a']:5d}-{s['b']:5d}  {s['text'][:60]}")
    print(f"TOTAL {END:.2f} s = {timeline['frames']} frames @ {fps} fps")
    if dry:
        return

    # ffmpeg graph. Uses only filters that also exist in Remotion's minimal bundled ffmpeg
    # (adelay, aresample, atrim, asetpts, volume, amix, loudnorm): ducking and fade are volume expressions
    # computed from the known speech times, so no sidechain filter is needed.
    inputs, filt, labels = [], [], []

    def add(path):
        inputs.extend(["-i", str(base / path)])
        return len(inputs) // 2 - 1

    for p in placed:
        if p.get("subtitle_only"):
            continue
        i = add(p["file"]); ms = int(p["start"] * 1000)
        filt.append(f"[{i}:a]aresample=48000,adelay={ms}|{ms},volume={p.get('vol', 1.0)}[v{i}]"); labels.append(f"[v{i}]")
    for s in P.get("sfx", []):
        at = s.get("at", 0)
        t0 = (idx[at]["start"] if isinstance(at, str) else float(at)) + float(s.get("offset", 0))
        i = add(s["file"]); ms = int(max(t0, 0) * 1000)
        filt.append(f"[{i}:a]aresample=48000,adelay={ms}|{ms},volume={s.get('vol', 0.35)}[s{i}]"); labels.append(f"[s{i}]")
    M = P.get("music")
    if M:
        i = add(M["file"])
        vol = float(M.get("vol", 0.22))
        expr = str(vol)
        if M.get("duck", True):
            depth = float(M.get("duck_depth", 0.45))  # music drops to 55 % while someone speaks
            ramps = [f"clip((t-{p['start'] - 0.15:.3f})/0.15,0,1)*clip(({p['end'] + 0.35:.3f}-t)/0.35,0,1)"
                     for p in placed if not p.get("subtitle_only")]
            m = ramps[0] if ramps else "0"
            for r in ramps[1:]:
                m = f"max({m},{r})"
            expr = f"{vol}*(1-{depth}*{m})"
        filt.append(f"[{i}:a]aresample=48000,atrim=0:{END},asetpts=PTS-STARTPTS,volume='{expr}':eval=frame[mus]")
        labels.append("[mus]")
    tl, tp = P.get("target_lufs", -16), P.get("true_peak", -1.5)
    filt.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{END},"
                f"volume='clip(({END}-t)/1.0,0,1)':eval=frame,loudnorm=I={tl}:TP={tp}:LRA=11,aresample=48000[out]")
    cmd = ffmpeg + ["-y", "-hide_banner", "-loglevel", "error"] + inputs + [
        "-filter_complex", ";".join(filt), "-map", "[out]", "-ac", "2", "-c:a", "libmp3lame", "-b:a", "192k", str(out_mix)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit("ffmpeg failed:\n" + r.stderr[-1500:])

    # loudness report with loudnorm's analyser (present in every ffmpeg build)
    e = subprocess.run(ffmpeg + ["-hide_banner", "-i", str(out_mix), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    I = re.search(r'"input_i"\s*:\s*"(-?[\d.]+)"', e); pk = re.search(r'"input_tp"\s*:\s*"(-?[\d.]+)"', e)
    print(f"MIX {out_mix}  {duration(ffprobe, out_mix):.2f} s  "
          f"{I.group(1) if I else '?'} LUFS  true peak {pk.group(1) if pk else '?'} dBTP (target {tl} / {tp})")


if __name__ == "__main__":
    main()
