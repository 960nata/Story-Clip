# 🎬 Clip Studio

[![Instagram @storyclip960](https://img.shields.io/badge/Instagram-@storyclip960-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/storyclip960/)
[![Instagram @clipstory960](https://img.shields.io/badge/Instagram-@clipstory960-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/clipstory960/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

> 🙏 **Built on other people's work.** Clip Studio is an update and extension of the
> [`cartoon-3d-short`](https://github.com/fahniazz/claude-shorts-skills/tree/main/skills/cartoon-3d-short) skill by
> **Fahni** ([fahniazz/claude-shorts-skills](https://github.com/fahniazz/claude-shorts-skills)), which itself started from
> **Mr omi**'s [claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts). It is not an original
> invention from scratch. See [Credits](#-credits--origin).

> 📲 **See what it makes:** finished shorts are posted on Instagram
> [@storyclip960](https://www.instagram.com/storyclip960/) and [@clipstory960](https://www.instagram.com/clipstory960/).

**An AI agent skill that makes 45–100 s vertical animated shorts end to end.** It covers the script, casting,
voice, the 3D world, QA, render and metadata. Built for YouTube Shorts, Reels and TikTok.

Works with **Claude Code, OpenAI Codex, Gemini CLI, Cursor**, and any agent that reads the open
[Agent Skills](https://agentskills.io) format. Chat-only models (ChatGPT, Gemini web, DeepSeek…) get a single paste-in
prompt.

> Realistic 3D world + 2D cartoon paper-cut characters, built in code with **Remotion + three.js**.
> No video generator is needed for the main look.

---

## What it does

| Stage | What the agent does |
|---|---|
| 🎯 Hook & script | Genre pick (history/war, everyday-drama twist, science, emotional story), 3 hook options, a shot table with timing, music cues and SFX |
| 🔎 Fact check | Confirmed / Changed / Unverified table with sources, plus era traps (aircraft, units, dates) |
| 🎭 Casting | Characters (outfits, silhouettes, expressions), **ElevenLabs voices with real voice IDs**, locations from a reusable set library |
| 🎙️ Audio | Voice per line, SFX, music, then **one-pass mix** (ducking, -16 LUFS) that outputs `timeline.json` + SRT |
| 🌍 3D world | Gold-standard recipes for planes, ships, ocean, grass, trees, sky, fog, cities and effects |
| 🧪 Quality gate | 50-still contact sheets, an **automatic flicker/moiré/z-fighting detector**, and a per-shot score of at least 8/10 |
| 🎞️ Render | Chunked, resumable Remotion render, then frame-by-frame QA (black, frozen and pop frames, loudness) |
| 📤 Publish | Title, description and hashtags in the video's language. Nothing is uploaded without your yes |

Every paid step (voice, SFX, music, image/3D generation) shows an estimate first and runs only after you approve it.

## Install

```bash
git clone https://github.com/<you>/clip-studio.git
cd clip-studio
bash install.sh                                   # deps check + link the skill into every agent found
bash install.sh --project ~/my-shorts --new        # optional: create a Remotion + three.js starter project
bash scripts/doctor.sh ~/my-shorts                 # all green?
```

The installer:
- checks Node 18+, Python 3 (+ pillow, numpy, requests) and ffmpeg (it falls back to the ffmpeg bundled with Remotion)
- links the skill into `~/.agents/skills`, `~/.claude/skills`, `~/.codex/skills`, `~/.gemini/skills`, `~/.cursor/skills`
- `--copy` copies the files instead of linking them, and `--uninstall` removes the links

## Use

| Agent | How |
|---|---|
| Claude Code | `use the clip-studio skill to make a short about the Fall of Singapore 1942` |
| Codex / Gemini CLI | the same prompt; the skill is read from `~/.agents/skills` |
| Cursor / Copilot / Windsurf | add `PROMPT.md` to the project rules |
| ChatGPT / Gemini web / any chat model | paste [`PROMPT.md`](PROMPT.md) as the first message, Custom Instructions or a Project |

Quick path for one episode:
```bash
bash    scripts/new-episode.sh 29 "Fall of Batavia"              # script, casting, plan.json, cast.json, brief
python3 scripts/eleven.py voices --lang id --search storyteller  # free voice search
python3 scripts/eleven.py tts out-ep29-…/plan.json --cast out-ep29-…/cast.json   # estimate → --yes
python3 scripts/mix.py out-ep29-…/plan.json                      # mix.mp3 + timeline.json + subs.srt
node    scripts/cs/stills.mjs --comp Batavia29 --count 50        # (in the Remotion project)
node    scripts/cs/stills.mjs --comp Batavia29 --count 20 --triples && python3 scripts/flicker_scan.py <dir>
bash    scripts/render.sh Batavia29 out/Batavia29-v1.mp4 --chunks 8
```

## What's inside

```
SKILL.md          the skill: golden rules, 12-step pipeline, commands, lessons
PROMPT.md         self-contained prompt for chat-only models
INSTALL.md        install & usage guide (Bahasa Indonesia)
install.sh        installer (deps + agent links + Remotion helpers)
references/       story · genres · characters · voices · locations · world-quality · connectors · audio · visual · render-qa · upload · team
templates/        script, casting sheet, cast.json, plan.json, brief, title/description, Remotion starter
scripts/          eleven.py · mix.py · flicker_scan.py · render.sh · new-episode.sh · doctor.sh · contact_sheet.py · short_qa.py · remotion/
```

## Connectable services
ElevenLabs (voice, SFX, music, voice design) · Comfy Cloud (concept frames, textures, GLB models) · Poly Haven /
Kenney / Quaternius (CC0 assets) · Natural Earth (maps) · Figma (thumbnails) · YouTube Data API (scheduled upload).
API keys go in a local `.env` (git-ignored) and never in the repo.

## Note on the 3D model library
The references point to a library of procedural three.js models (ocean, warships, WW1/WW2 aircraft, cities, trenches, the
*Battle of Britain* and *Bloody April* worlds) that lives in the author's Remotion project and is **not included here yet**.
The recipes in `references/world-quality.md` describe how to rebuild them. `templates/remotion/` is a minimal starter.

## Requirements
Node 18+, Python 3.9+, Chrome (recommended for GPU rendering), and an ElevenLabs account for voice generation (optional).

## Bahasa Indonesia
Skill buat AI agent yang bikin video animasi vertikal 45–100 detik dari nol sampai jadi: naskah, casting, suara,
dunia 3D, cek kualitas, render, dan judul/deskripsi. Bisa dipakai di Claude Code, Codex, Gemini CLI dan Cursor.
Buat ChatGPT/Gemini web, cukup paste `PROMPT.md`. Panduan lengkapnya ada di [INSTALL.md](INSTALL.md).
Skill ini adalah **update/pengembangan** dari skill `cartoon-3d-short` karya **Fahni** (fahniazz), yang aslinya dari **Mr omi**. Kredit lengkapnya ada di bagian Credits.
Hasil videonya bisa dilihat di Instagram [@storyclip960](https://www.instagram.com/storyclip960/) dan [@clipstory960](https://www.instagram.com/clipstory960/). Follow ya! 🙌

## 📲 Follow the shorts
Animated shorts made with this skill (history, everyday drama with a twist, science) are posted on Instagram:
- **[@storyclip960](https://www.instagram.com/storyclip960/)**
- **[@clipstory960](https://www.instagram.com/clipstory960/)**

Made something with Clip Studio? Tag us, and we may repost it. ⭐ Star this repo if it helped you.

## 🙏 Credits & origin
Clip Studio does not claim the ideas below as its own. They come from these projects (all MIT-licensed):

| Project | Author | What Clip Studio uses from it |
|---|---|---|
| [claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) | **Mr omi** (mromidev) | The original idea: a Claude skill for cartoon 3D shorts in Remotion + three.js, the stills → contact sheet → QA workflow, and the render helpers |
| [claude-shorts-skills](https://github.com/fahniazz/claude-shorts-skills) · `cartoon-3d-short` | **Fahni** (fahniazz) | The extended skill this is an update of: the diorama/paper-cut card style, toon character system, Shorts safe zone, an ElevenLabs request → approve → generate gate, the bundle temp cleanup. **Copied unchanged:** `scripts/short_qa.py`, `scripts/contact_sheet.py`, `scripts/remotion/lib/bundle.mjs`, `scripts/remotion/lib/chrome.mjs` |
| Shorts animados 3D con Claude (Spanish adaptation) | **Crea con LuisPa** | Studied as a reference. No files are copied |

**What Clip Studio adds on top:** the casting step (characters, a voice catalogue with real ElevenLabs IDs,
a location library); four genres including the everyday-drama twist format; a one-pass mixer (`mix.py`) that writes
`timeline.json` + SRT and runs on Remotion's minimal ffmpeg; `eleven.py` for voice, SFX and music with a cost gate;
the A→B→A flicker detector (`flicker_scan.py`); the world-quality bar distilled from *Battle of Britain* and *Bloody
April*; a multi-agent installer (Claude, Codex, Gemini CLI, Cursor); and a paste-in prompt for chat models.

Built with [Remotion](https://www.remotion.dev) and [three.js](https://threejs.org). **Remotion has its own license:** it is
free for individuals and small teams, while companies above the limit need a Remotion company license
([remotion.dev/license](https://www.remotion.dev/license)). Voices come from the [ElevenLabs](https://elevenlabs.io) voice library under
ElevenLabs' terms.

## License
MIT, see [LICENSE](LICENSE). Third-party files and their licenses (© 2026 Mr omi, © 2026 Fahni) are listed in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
