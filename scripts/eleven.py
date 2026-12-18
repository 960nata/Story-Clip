#!/usr/bin/env python3
"""ElevenLabs for Clip Studio: voices, voice-over per line, SFX, music. Nothing is paid without --yes.

usage:
  python3 eleven.py voices [--lang id] [--search TEXT] [--gender male] [--n 20]     free: library search
  python3 eleven.py quota                                                         free: characters used / left
  python3 eleven.py tts PLAN.json --cast cast.json [--only n03,n07] [--redo] [--yes]
        one file per line of plan.json (line "file"), voice by line "speaker" (default "narrator") from cast.json.
        Without --yes: prints the characters, voices and cost estimate only. Existing files are skipped
        unless --redo. The previous/next line text is sent as context so the read flows.
  python3 eleven.py sfx "PROMPT" --dur 4 --out sfx/name.mp3 [--yes]
  python3 eleven.py music "PROMPT" --dur 82 --out music/score.mp3 [--yes]

API key: ELEVENLABS_API_KEY in the environment or a .env file in the current folder or its parents (never commit it).
Claude with the claude.ai ElevenLabs connector can use the connector instead (creative_* tools). Same gate applies.
"""
import argparse, json, os, sys, urllib.request, urllib.error, urllib.parse
from pathlib import Path

API = "https://api.elevenlabs.io"


def key():
    k = os.environ.get("ELEVENLABS_API_KEY")
    if k:
        return k
    for d in [Path.cwd(), *Path.cwd().parents]:
        env = d / ".env"
        if env.exists():
            for line in env.read_text().splitlines():
                if line.strip().startswith("ELEVENLABS_API_KEY="):
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit("ELEVENLABS_API_KEY not set (environment or .env)")


def call(method, path, body=None, raw=False, query=None):
    url = API + path + ("?" + urllib.parse.urlencode(query) if query else "")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={"xi-api-key": key(), "Content-Type": "application/json", "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            out = r.read()
            return out if raw else json.loads(out)
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs {e.code}: {e.read().decode()[:400]}")


def save(path, blob):
    p = Path(path); p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(blob)
    print(f"saved {p} ({len(blob) // 1024} KB)")


def cmd_voices(a):
    q = {"page_size": a.n}
    if a.lang: q["language"] = a.lang
    if a.search: q["search"] = a.search
    if a.gender: q["gender"] = a.gender
    res = call("GET", "/v1/shared-voices", query=q)
    for v in res.get("voices", []):
        print(f"{v.get('voice_id')}  {v.get('name','')[:40]:40}  {v.get('gender','')}/{v.get('age','')}/{v.get('accent','')}  "
              f"{(v.get('descriptive') or '')}  {v.get('preview_url','')[:60]}")
    mine = call("GET", "/v1/voices")
    print("\nIn your account:")
    for v in mine.get("voices", []):
        print(f"{v['voice_id']}  {v['name']}")


def cmd_quota(a):
    s = call("GET", "/v1/user/subscription")
    print(f"plan {s.get('tier')}: {s.get('character_count')} / {s.get('character_limit')} characters used, "
          f"resets {s.get('next_character_count_reset_unix')}")


def cmd_tts(a):
    plan_path = Path(a.plan).resolve()
    P = json.loads(plan_path.read_text(encoding="utf-8"))
    base = (plan_path.parent / P.get("base", ".")).resolve()
    C = json.loads(Path(a.cast).read_text(encoding="utf-8"))
    model = C.get("model", "eleven_multilingual_v2")
    lines = [L for L in P["lines"] if not L.get("subtitle_only")]
    only = set(a.only.split(",")) if a.only else None
    todo = []
    for i, L in enumerate(lines):
        if only and L["id"] not in only:
            continue
        out = base / L["file"]
        if out.exists() and not a.redo:
            continue
        spk = L.get("speaker", "narrator")
        if spk not in C["speakers"]:
            sys.exit(f"line {L['id']}: speaker '{spk}' not in cast.json")
        text = L.get("say", L.get("text", ""))  # "say" = spoken form (numbers as words) if it differs from the subtitle
        todo.append((i, L, spk, text, out))
    chars = sum(len(t) for *_, t, _ in todo)
    print(f"{len(todo)} lines to generate, {chars} characters, model {model}")
    for i, L, spk, text, out in todo:
        print(f"  {L['id']:>6} {spk:>18} ({C['speakers'][spk].get('name', '')}): {text[:70]}")
    if not a.yes:
        print("\nNothing spent. Show this to the user; run again with --yes after they approve.")
        return
    for i, L, spk, text, out in todo:
        S = C["speakers"][spk]
        body = {"text": text, "model_id": S.get("model", model),
                "voice_settings": {**C.get("default_settings", {}), **S.get("settings", {})},
                "previous_text": lines[i - 1].get("text", "") if i else "",
                "next_text": lines[i + 1].get("text", "") if i + 1 < len(lines) else ""}
        if "seed" in S:
            body["seed"] = S["seed"]
        save(out, call("POST", f"/v1/text-to-speech/{S['voice_id']}", body, raw=True,
                       query={"output_format": "mp3_44100_192"}))


def cmd_sfx(a):
    print(f"SFX {a.dur}s: {a.prompt}")
    if not a.yes:
        print("Nothing spent. Run again with --yes after approval."); return
    save(a.out, call("POST", "/v1/sound-generation", {"text": a.prompt, "duration_seconds": a.dur}, raw=True))


def cmd_music(a):
    print(f"Music {a.dur}s: {a.prompt}")
    if not a.yes:
        print("Nothing spent. Run again with --yes after approval."); return
    save(a.out, call("POST", "/v1/music", {"prompt": a.prompt, "music_length_ms": int(a.dur * 1000)}, raw=True))


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest="cmd", required=True)
v = sub.add_parser("voices"); v.add_argument("--lang"); v.add_argument("--search"); v.add_argument("--gender"); v.add_argument("--n", type=int, default=20)
sub.add_parser("quota")
t = sub.add_parser("tts"); t.add_argument("plan"); t.add_argument("--cast", required=True); t.add_argument("--only"); t.add_argument("--redo", action="store_true"); t.add_argument("--yes", action="store_true")
for name in ("sfx", "music"):
    s = sub.add_parser(name); s.add_argument("prompt"); s.add_argument("--dur", type=float, required=True); s.add_argument("--out", required=True); s.add_argument("--yes", action="store_true")
a = ap.parse_args()
{"voices": cmd_voices, "quota": cmd_quota, "tts": cmd_tts, "sfx": cmd_sfx, "music": cmd_music}[a.cmd](a)
