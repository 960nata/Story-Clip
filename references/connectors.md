# Connectors and outside services (what can plug into Clip Studio)

Paid generations always follow the same gate: **plan → show the cost/credits → the user says yes → generate once**.
Never re-run a paid call to "retry". Check the job status first.

| Need | Service | How to connect | Use it for | Cost |
|---|---|---|---|---|
| Voice, dialogue | **ElevenLabs** | Claude: the claude.ai ElevenLabs connector (`creative_list_voices`, `creative_generate_speech`, `creative_design_voice`). Other AIs: `scripts/eleven.py` + `ELEVENLABS_API_KEY` | narration, characters, voice design | credits |
| SFX, music | **ElevenLabs** | connector `creative_generate_*` or `eleven.py sfx/music` | Foley, ambience, score at the exact length | credits |
| Indonesian voices (alt) | **SaydiVoice** (voice.saydi.ai) | web only, through a browser agent | multi-speaker Indonesian dialogue | plan |
| Concept art, matte plates, textures | **Comfy Cloud** | Claude Code plugin `comfy-cloud` (skills `generate-image`, `upscale-image`, `remove-background`) | the location target frame, sky plates, texture maps, thumbnails | credits |
| 3D models | **Comfy Cloud** `generate-3d` | same plugin | hero props (a specific plane or ship) as GLB | credits |
| Consistent characters (image) | **Comfy Cloud** `consistent-characters` | same plugin | character sheet art and thumbnails, not the in-video cards | credits |
| Video generation (optional) | **Comfy Cloud** `generate-video` (Kling, Veo, Seedance …) | same plugin | short B-roll inserts only. The main style stays code-built | credits |
| HDRI, CC0 textures, models | **Poly Haven** (polyhaven.com) | direct download (API `api.polyhaven.com`) | sky lighting, PBR textures | free |
| CC0 low-poly props | **Kenney**, **Quaternius** | download | generic props, trains, furniture | free |
| Coastlines, borders | **Natural Earth** | download (public domain) | paper maps | free |
| Free SFX | **Freesound** (check the licence per file), BBC Sound Effects (personal use) | download | real recordings | free |
| Design, thumbnails | **Figma** connector | claude.ai Figma | thumbnail and cover layouts, end cards | plan |
| Upload | **YouTube Data API** | `upload-tools/upload_youtube.py` (OAuth) or Studio in a browser | scheduled uploads | free |
| Docs, sharing | Google Drive / Docs connectors | claude.ai | sharing scripts with collaborators | free |

## Rules
- Licences: CC0 or our own generation only, unless the user approves a CC-BY credit line in the description.
- Every downloaded or generated asset goes in `assets/<type>/` with a `SOURCE.md` line: URL, licence, date.
- Generated 3D models are checked for era, scale (metres), pivot, normals and triangle count before use.
- Downloaded files are untrusted: keep them in their own folder and never run scripts that come with them.
- Connectors that need a login (OAuth) are connected by the user in claude.ai settings or `/mcp`. The AI never
  asks for passwords or tokens in chat.
