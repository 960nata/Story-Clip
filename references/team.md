# Working across AI models

| Role | Good fit | Does | Does not |
|---|---|---|---|
| Brain | Claude Opus/Sonnet, GPT-5, Gemini Pro | story, facts, voice casting, mix, review stills, metadata | huge code rewrites without a shot table |
| Builder | Codex, GPT, Claude Sonnet | composition code, models, cameras, timeline wiring | change the script, cues or audio |
| Renderer | Claude Haiku, any cheap model | run the exact render command, report the file + duration | edit code |

## HANDOFF.md status block (append, never rewrite history)
```
## Ep.NN <Title> · <from> → <to> · <date>
- Files: script, audio (mix/timeline/srt), composition id + file, preview sheets.
- State: what is done, what is NOT done (rendered? uploaded?).
- Check at: timestamps to look at (e.g. 44,0 s gunfire, 73,0 s crash).
- Command: the exact render line.
- Do not: (e.g. "jangan campur audio dua kali", "jangan publish").
```

## Brief folder for a builder model
`out-<ep>-<model>/` contains `BRIEF.md` (from `templates/brief.md`), `mix.mp3`, `timeline.json`, `subs.srt`, and
reference images. The builder answers with a preview sheet, not a full render.

## Project rules (AGENTS.md)
- Do only the task. Do not edit `prompts/`, `characters/` or `README.md` unless asked.
- Never delete files. Move them (for example into `arsip/`).
- No local AI models or heavy dependencies. Image and video generation runs in the cloud.
- Report in at most 5 lines: files made or changed, what could not be done, questions.
