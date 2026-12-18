# Voice, SFX, music, mix

## Voice
- **Providers:** ElevenLabs (English narrator "George - Seasoned Calm & Resonant" in Ep.11-28) or SaydiVoice
  (voice.saydi.ai) for Indonesian voices. Rejected as robotic: edge-tts (Ardi/Gadis), browser TTS, Damayanti.
- **One narrator per series.** Same voice clone for the ID and EN versions when possible.
- **Casting rule (Indonesian cut):** officials and foreigners (US/UK officers, Churchill) get a foreign voice. Ordinary
  people, pilots and locals get an Indonesian voice. Say numbers the way a speaker reads them ("F-16" -> "F enam belas").
- Voices used so far (SaydiVoice): Mizan, Putra, Pratama, Anjani, Dakocan, Tri Nugraha, Bram, Jessica, Hale (EN
  officials). Japanese lines: ElevenLabs Takuto.
- **One file per shot** (`narr_n01.mp3` ...). Keep the long version in `narasi_v1_panjang/`. Do not delete it.
- SaydiVoice multi-speaker: import as "Name: text", generate one file, then cut per line at the pauses. Check the
  voice name in **every block** before Generate (it sometimes picks the wrong voice, for example "Alexei").
  Dialogue WAV is 48 kHz, a single voice is 24 kHz: resample to 48 kHz.
- ElevenLabs: list voices for free, then **request -> show the cost -> user approves -> generate**. Pass
  previous/next text so the read flows. A dropped connection may still have charged: check before retrying.
- A blip under 0.3 s (bad TTS take): drop the audio, keep the line as a subtitle only.
- Speed: 1.05-1.12x is fine to fit a window. Above that, rewrite the line shorter.

## SFX + music
- ElevenLabs: SFX `eleven_text_to_sound_v3` (4-30 s each). Music `eleven_music_v2_5` at the exact length
  (`music_backsound_82s.mp3`). Free CC0 recordings are fine too.
- Name SFX by what they are (`sfx_causeway_blast.mp3`) and tie each one to a shot ID, not a fixed second.
- Signature tricks: paper/static intro, a stamp "thunk" per city, a clock tick under tension, 2 s of total silence
  before the big number, typewriter for quotes, 1 s ear ringing after a blast.

## Mix (`scripts/mix.py plan.json`)
- Voice 1.0. SFX 0.30-0.45. Music 0.18-0.25, **sidechain-ducked** under the voice. Master -16 LUFS, true peak
  ≤ -1.5 dBTP (Ep.28: -15.98 LUFS, -2.6 dBTP).
- Gaps: 0.35-0.6 s between lines, 1.5 s tail. Lines are placed back to back from the gaps, so changing one take
  shifts everything after it automatically.
- Outputs: `mix.mp3`, `timeline.json` (shots with start/end seconds and frames, total frames), `subs.srt`.
  The composition reads these. **It never adds voice or music on top.**
- Speaker labels in the SRT: `[RFC pilot]`, `[Japanese officer]`.
- Check: `ffmpeg -i mix.mp3 -af ebur128=peak=true -f null -`. mix.py prints this. The sound-off test: the
  video must still make sense with subtitles only.
