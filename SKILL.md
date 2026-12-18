---
name: clip-studio
description: Clip Studio - make a 45-100 s vertical (9:16) animated short end to end for YouTube Shorts / Reels / TikTok, in history/war, everyday-drama twist, science or emotional-story genres. Covers casting (characters, ElevenLabs voices, locations), hook script + fact check, voice/SFX/music, one-pass mix with timeline.json + SRT, a Remotion + three.js composition at the Battle of Britain / Bloody April quality bar (realistic planes, ships, water, grass, trees; cartoon paper-cut cast), still + flicker QA, chunked render and metadata. Use for "bikin episode", "bikin video short", "clip studio", war/history/drama/science short, or any new animated short in this project.
license: MIT
---

# Clip Studio (9:16 animated shorts, Remotion + three.js)

Update/extension of `cartoon-3d-short` by Fahni (github.com/fahniazz/claude-shorts-skills), itself based on Mr omi's
claude-animated-shorts (MIT). Credit them when you share work built on this skill. Distilled from 28+ produced shorts. Reference pipeline: Ep.28 Singapore 1942. **Visual gold standard: Ep.27
Battle of Britain + Bloody April 1917.** Best-performing format: Indonesian everyday drama with a twist.
Works in any agent that reads Agent Skills (Claude Code, Codex, Gemini CLI, Cursor). Chat-only models: paste `PROMPT.md`.
`$SKILL` = this folder. In the Remotion project the helpers live in `scripts/cs/`.

## Golden rules (never break)
1. **Hook in second 0–1**, no logo. Re-hook every ~10 s. The ending loops back to the opening image.
2. **45–60 s by default** (drama up to ~100 s if it keeps re-hooking). Indonesian first, English second cut.
3. **Casting is approved before paid audio:** cast, voices, locations (`templates/casting.md`).
4. **Facts are checked before audio** (history and science): Confirmed / Changed / Unverified with sources.
5. **Human voice only** (ElevenLabs / SaydiVoice). One narrator per series. Voice is louder than SFX and music.
6. **World at the gold standard:** realistic and period-correct planes, ships, water, grass, trees, sky. Cartoon
   paper-cut cast. Below 8/10 in the quality gate = fix before render.
7. **No glitches:** no moiré/shimmer, z-fighting, near-plane blobs, stray lines, floating feet, cut-off heads or
   limbs, characters half outside the frame, cube particles.
8. **Text safe zone:** subtitles centred at 68–74 % of the height, never in the bottom 25 % (Shorts UI). All text
   stays inside left 4 % / right 16 %.
9. **Audio is mixed once.** The composition plays one master mix + SRT.
10. **Never overwrite, delete or publish** without the user (`_v2`, `arsip/`, explicit yes for upload).
11. **Metadata language = video language.**

## Pipeline (in order; save after each step; ⛔ = user approval)
| # | Step | Output | Read |
|---|------|--------|------|
| 0 | `bash $SKILL/scripts/doctor.sh` | green checklist | `INSTALL.md` |
| 1 | Genre + topic + 3 hooks ⛔ | – | `references/genres.md`, `references/story.md` |
| 2 | `bash $SKILL/scripts/new-episode.sh NN "Title"` | script, casting, plan, cast.json, brief | – |
| 3 | Script table + fact pass ⛔ | `storyboard/epNN-…-naskah.md` | `references/story.md` |
| 4 | **Casting** ⛔: characters (outfits, silhouettes), voices (2 candidates each, previews), locations (library first) | `casting.md`, `cast.json` | `references/characters.md`, `voices.md`, `locations.md` |
| 5 | Concept frame per new location (optional, Comfy Cloud) ⛔ cost | `assets/concept/` | `references/connectors.md` |
| 6 | Voice: `eleven.py tts plan.json --cast cast.json` (estimate) ⛔ → `--yes`. SFX + music likewise | `voice/ sfx/ music/` | `references/voices.md`, `audio.md` |
| 7 | `python3 $SKILL/scripts/mix.py plan.json` | `mix.mp3`, `timeline.json`, `subs.srt` | `references/audio.md` |
| 8 | Build the world (gold recipes), then the cast, then the cameras | `<Name><NN>.tsx` | `references/world-quality.md`, `visual.md` |
| 9 | **Quality gate:** 50 stills + sheets beside the gold sheet, `--triples` + `flicker_scan.py`, score ≥ 8 per shot | `out-…/stills/`, `flicker_report.md` | `references/world-quality.md`, `render-qa.md` |
| 10 | Render chunked + `short_qa.py`, watch once | `clips/<Name>-1080p-v1.mp4` | `references/render-qa.md` |
| 11 | Title / description / thumbnail frame ⛔ before upload | `edit-notes/…` | `references/upload.md` |
| 12 | Append a status block to `HANDOFF.md` | – | `references/team.md` |

## Commands
```bash
bash    $SKILL/scripts/doctor.sh
bash    $SKILL/scripts/new-episode.sh 29 "Jatuhnya Batavia"
python3 $SKILL/scripts/eleven.py voices --lang id --search storyteller          # free
python3 $SKILL/scripts/eleven.py tts out-ep29-…/plan.json --cast out-ep29-…/cast.json   # estimate, then --yes
python3 $SKILL/scripts/mix.py out-ep29-…/plan.json
node    scripts/cs/stills.mjs --comp Batavia29 --out ../out-ep29-…/stills --count 50      # from the Remotion root
python3 $SKILL/scripts/contact_sheet.py ../out-ep29-…/stills 16 8
node    scripts/cs/stills.mjs --comp Batavia29 --out ../out-ep29-…/flick --count 20 --triples
python3 $SKILL/scripts/flicker_scan.py ../out-ep29-…/flick
bash    $SKILL/scripts/render.sh Batavia29 ../clips/Batavia29-1080p-v1.mp4 --chunks 8
python3 $SKILL/scripts/short_qa.py ../clips/Batavia29-1080p-v1.mp4 ../out-ep29-…/qa
```

## Team split (several AIs)
Brain (Claude / GPT-5 / Gemini Pro): story, casting, facts, audio, review. Builder (Codex / GPT / Sonnet): world +
composition from the shot table and casting sheet. Renderer (Haiku / cheap model): runs commands, reports. Handoff
via `HANDOFF.md` + `out-<ep>-<model>/BRIEF.md` (`references/team.md`).

## Lessons that cost a whole render
- Sea moiré (Ep.28): fade wave detail with distance and use anisotropic mipmaps. `flicker_scan` catches it.
- An object crossing the near plane paints a coloured bar (Bloody April f1320). Use near 0.07 only in cockpit shots.
- Cube particles look cheap (Britain flak). Use sprites.
- Headless post-processing: HalfFloat composer + `--gl=angle` works (Britain27). Still, check one still with post
  on. `--concurrency=1` for big worlds.
- `bundle()` leaks ~290 MB per call. Use `scripts/cs/lib/bundle.mjs`.
- Placeholder tests are not visual checks.
- SaydiVoice: check the voice name per block, and resample 24 kHz to 48 kHz. TTS blips under 0.3 s become
  subtitle-only.
- Paid generations: estimate → approve → generate once. Never retry blindly.
- Expected flicker (not a bug): spinning propellers, scribbling hands, muzzle flash, fire. Look at the heat map
  before you "fix" these.
