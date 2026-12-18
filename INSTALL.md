# Clip Studio — cara pasang & pakai

Satu folder berisi semuanya: skill buat AI agent, installer otomatis, script, template, dan prompt lengkap
buat AI chat biasa.

```
clip-studio/
├── SKILL.md           ← otak skill (dibaca Claude Code, Codex, Gemini CLI, Cursor)
├── PROMPT.md          ← prompt lengkap buat ChatGPT / Gemini web / DeepSeek / model apa pun
├── INSTALL.md         ← file ini
├── install.sh         ← installer otomatis
├── references/        ← story, genres, characters, voices, locations, world-quality, connectors, audio, visual, render-qa, upload, team
├── templates/         ← naskah, plan.json, brief, judul/deskripsi, starter project Remotion
└── scripts/           ← eleven.py, mix.py, flicker_scan.py, render.sh, new-episode.sh, doctor.sh, contact_sheet.py, short_qa.py, remotion/
```

## 1. Pasang (sekali aja)
```bash
cd "<folder>/clip-studio"
bash install.sh --project "../../remotion-shorts"     # di laptop ini (project Remotion yang udah ada)
# laptop baru / dari nol:
bash install.sh --project ~/clip-studios --new       # bikin project Remotion + three.js baru, npm install
bash scripts/doctor.sh ~/clip-studios                # cek semua hijau
```
Yang dikerjain installer:
- Ngecek Node 18+, Python 3 + pillow/numpy/requests, dan ffmpeg. Yang kurang dipasang otomatis kalau ada
  Homebrew. Kalau ffmpeg nggak ada, script pakai ffmpeg bawaan Remotion.
- Bikin link skill ke `~/.agents/skills`, `~/.claude/skills`, `~/.codex/skills`, `~/.gemini/skills` dan
  `~/.cursor/skills` (yang ada aja).
- `--project`: nyalin helper render (`scripts/cs/`) ke project Remotion, plus `npm install`.
- `--copy`: nyalin skill-nya, bukan nge-link. Pakai ini kalau folder skill mau dipindah atau di-zip.
- `--uninstall`: lepas link-nya. File lu nggak dihapus.

## 2. Pakai per AI
| AI | Cara |
|---|---|
| **Claude Code** | Buka sesi baru, ketik: `pakai skill clip-studio, bikin episode drama kurir dituduh maling` |
| **Codex (GPT)** | `codex` di folder project, lalu: `use the clip-studio skill to build ep 29` |
| **Gemini CLI** | Sama: sebut "clip-studio skill" di prompt (skill dibaca dari `~/.agents/skills` atau `~/.gemini/skills`) |
| **Cursor / Copilot / Windsurf** | Taruh `PROMPT.md` di rules project, atau sebut path `SKILL.md` |
| **ChatGPT web / Gemini web / DeepSeek / Grok** | Copy isi `PROMPT.md`, paste sebagai pesan pertama, atau taruh di Custom Instructions / Project / Gem |

## 3. Yang baru di Clip Studio
- **Casting** sebelum bayar apa pun: karakter (`references/characters.md`), suara ElevenLabs dengan ID asli (`voices.md`), lokasi dari library (`locations.md`). Template: `templates/casting.md` + `cast.json`.
- **Standar 3D** patokan Battle of Britain + Bloody April (`world-quality.md`): resep pesawat, kapal, air, rumput, pohon, langit, plus tabel anti-glitch.
- **Detektor glitch:** `stills.mjs --triples` + `flicker_scan.py` (moiré laut, z-fighting, bayangan kedip).
- **eleven.py:** cari suara (gratis), generate suara per baris, SFX dan musik. Selalu estimasi biaya dulu, baru jalan kalau pakai `--yes`. Butuh `ELEVENLABS_API_KEY` di `.env`.
- **Genre:** sejarah, drama twist (format terlaris channel), sains, cerita emosional (`genres.md`).
- **Koneksi lain:** Comfy Cloud, Poly Haven, Figma, YouTube API, dll (`connectors.md`).

## 4. Alur cepat satu episode
```bash
bash   scripts/new-episode.sh 29 "Jatuhnya Batavia"           # naskah, plan.json, brief, judul (dari template)
# … tulis naskah → cek fakta → setuju → bikin suara/SFX/musik ke out-ep29-…/voice sfx music
python3 scripts/mix.py out-ep29-jatuhnya-batavia/plan.json      # mix.mp3 + timeline.json + subs.srt + LUFS
# … bikin komposisi Batavia29 di Remotion (baca timeline.json)
cd remotion-shorts && node scripts/cs/stills.mjs --comp Batavia29 --out ../out-ep29-jatuhnya-batavia/stills
python3 <skill>/scripts/contact_sheet.py ../out-ep29-jatuhnya-batavia/stills 16 8
bash   <skill>/scripts/render.sh Batavia29 ../clips/Batavia29-1080p-v1.mp4 --chunks 8
python3 <skill>/scripts/short_qa.py ../clips/Batavia29-1080p-v1.mp4 ../out-ep29-jatuhnya-batavia/qa
```

## 5. Bawa ke laptop / orang lain
Zip folder `clip-studio/`, kirim, terus jalankan `bash install.sh --project <dir> --new` di laptop sana.
Model 3D andalan (kapal, pesawat, kota) ada di project `remotion-shorts/src/videos/diorama/`. Kalau mau dibawa,
ikutkan juga folder itu.

## 6. Follow
Video hasil Clip Studio: Instagram [@storyclip960](https://www.instagram.com/storyclip960/) · [@clipstory960](https://www.instagram.com/clipstory960/)

## 7. Kredit
Clip Studio adalah update dari skill `cartoon-3d-short` karya **Fahni** (github.com/fahniazz/claude-shorts-skills), yang aslinya dikembangkan dari *claude-animated-shorts* karya **Mr omi** (github.com/mromidev/claude-animated-shorts). Keduanya berlisensi MIT. Detailnya ada di README.md dan THIRD_PARTY_NOTICES.md.
