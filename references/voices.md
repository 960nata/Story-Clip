# Casting: voices (ElevenLabs first, SaydiVoice second)

## How to pick (any AI)
1. Write the voice need per character: language, gender, age, mood, accent. Example: "ID, male, 40s, calm,
   documentary".
2. Search the library, which is free:
   - Claude with the ElevenLabs connector: `creative_list_voices(languages=["id"], use_cases=["narrative_story"], gender=...)`
   - Any AI with a shell: `python3 $SKILL/scripts/eleven.py voices --lang id --search "storyteller"`
3. Pick 2 candidates per role. Play the free `preview_url`, or generate one test line (≈ 100 characters).
   The user chooses.
4. Write the winners into `cast.json` (`"voice_id"`) and the casting sheet. **The narrator never changes inside a
   series.**
5. If nothing fits, design a voice (connector `creative_design_voice` + `creative_save_designed_voice`), or clone
   the user's own consented voice. Never clone a celebrity or a real person without consent.

## Proven + recommended voices (IDs checked 18 Dec 2026, library may change: verify with `voices`)
| Role | Voice | voice_id | Notes |
|---|---|---|---|
| EN narrator (series) | George - Seasoned Calm & Resonant | `oylComjHJMHCmqidJk2u` | Used Ep.11–28 |
| JP officer lines | Takuto | `2X3yxuaJlhoZ9Q4YR73k` | Ep.28, short lines only, needs native check |
| EN epic alt | Odysseus - Deep, Epic | `Rpo5yqwevu9mpmLTOzyY` | history, trailers |
| EN cinematic alt | Maximus - Deep, Epic & Cinematic | `6Mji9XXj7rDk1fdwYIhZ` | |
| EN warm doc | Richard Hall | `oEFDU85ldyKkncC5oOmC` | intimate storytelling |
| EN female | Erin – Rock Radio Storyteller | `R3QJYqqioGZ3Zw1ia9En` | low, warm |
| ID narrator, history | Didik - Warm, Deep & Professional | `ieGhODKew1vq7hk7W2fU` | mature, cinematic |
| ID narrator, story | Uyuy - Indonesian Storyteller | `GsX9VmoihTLnMgL6bCGG` | mystery, history, true stories |
| ID narrator, calm | Reksa - Calm, Soothing, Warm | `YhG8p25E84IIe69ViSuj` | Lampu Terakhir narrator |
| ID narrator, essay | Bima - Warm Indonesian Storyteller | `pKKlYLBtz87xwGSx70c0` | |
| ID narrator, firm | Ari - Neutral and Clear | `rYAcXMbnSwvsIY6T4p8h` | authoritative |
| ID horror/tense | Rudi - Calm, Dark Horror | `8bR4SoLiLvLNol06vANZ` | slow, tense pauses |
| ID young male, expressive (drama) | Masfi - Relaxed Expressive | `i7MffmMHvKSkDidp3iXj` | surprised, annoyed, emotional |
| ID young male, wide range | Shaka - Expressive & Friendly | `r9EY3NKYioDJv2TnS9Fj` | |
| ID casual male | Arya - Casual Conversational | `FL4swkpmqEDckTPKFxHV` | |
| ID casual male | Dayat - Friendly Conversational | `3b2bDyQBVMK7Dfv7OpzM` | |
| ID middle-aged male | Gus Agus - Jabodetabek | `EmWzygjpSfsuwlUodV1v` | street/warung characters |
| ID Sundanese male | Aang - Natural & Friendly | `AGXF8tUBdNdTGYlJJF6D` | |
| ID Javanese male | Bimo - Casual | `z4rqvlY8PFj8cJTLFTmt` | |
| ID comic | Gdonk'z - comical | `C6vadW0PFT9T82IjJMcy` | |
| ID female, story | Celly - Storytelling & Conversations | `ml3XsQe5uepZvabhGtUa` | animation-friendly |
| ID female, soft | Syifa (Javanese accent) | `2x7LdXOmOZknKlBTgXXY` | |
| ID female, young | Ara | `PdpmT2AR9MqntVMKRiRT` | ID + EN |
| ID female, clear | Yani | `tmxG29sa0uzDELSZ0MW2` | |
| ID female, comic | Bombolong - Funny, Cheerful | `7VonTOJJIji4pYUhH8r1` | |
SaydiVoice (web, voice.saydi.ai): Mizan, Putra, Putra-Halus, Pratama, Anjani, Dakocan, Tri Nugraha, Bram (ID);
Jessica, Hale, Mark, Adam, Spuds Oxley, Elise, Bradford (EN); "My voice 1" = the user's own clone.

## Casting rules
- Indonesian cut: officials and foreigners (US/UK/JP officers) get a foreign voice. Ordinary people, pilots and locals
  get an Indonesian voice. Say numbers the way a speaker reads them ("F enam belas").
- The voice's age and energy match the card (a stout general ≠ a young casual voice).
- Two characters in one scene must differ in pitch or accent, so the listener can tell them apart with eyes closed.

## Generating
- `eleven.py tts plan.json --cast cast.json` shows the characters and an estimated cost, and spends nothing.
  `--yes` generates only the missing files.
- Settings: narration stability 0.5 / similarity 0.75. Shouting or crying lines: stability 0.3. Keep the seed
  fixed per character.
- Expressive models accept audio tags such as `[whispers]`, `[sighs]`, `[shouts]`. Read the model guide
  (`creative_get_model_guide`) before using them, since not every model supports them.
- Pass the previous and next line as context (eleven.py does this) so the delivery flows.
- SFX: `eleven.py sfx "<prompt>" --dur 4`. Music: `eleven.py music "<prompt>" --dur 82`. Both are paid: ask first.
