# Casting: characters

Characters are 2D paper-cut toon cards drawn by `toon.ts` (Remotion project `src/videos/diorama/`), placed in the
3D world by `chars.ts` (`Card`, paper edge, cast shadow; `SU` = 0.00216 m per design unit, 1000 u = 2.16 m).

## 1. Cast sheet first (before any code)
Fill `templates/casting.md` → section Cast. One row per speaking or story character:
`| ID | Name | Role in story | Age/build | Silhouette hook | Outfit (toon.ts) | Default expr | Voice |`
- **Silhouette hook:** each lead must be recognisable as a black shape alone: a different hat, build or prop.
  Never two leads with the same hat + jacket colour.
- **Max 3 speaking leads** in a 60 s short. Everyone else is an extra (`soldier(v)`, `townsfolk(v)`, silhouettes).
- Real people (Percival, Yamashita, Churchill): recognise them by uniform, rank details, moustache or glasses and
  a prop, never a caricature that mocks them. Write "dramatization" in the description.

## 2. Outfit options (`Outfit` type in toon.ts)
| Part | Options |
|---|---|
| `build` | `adult` · `stout` (officers, bosses) · `kid` · `tall` |
| `hat` | `army` `helm` `shako` `shako_tall` `dixie41` (US sailor) `police` `rail` (railway) `cap` `bowler` `tophat` `straw` `caping` (Asian farmer) `blangkon` (Javanese) `turban` `hijab` `bonnet` `crown` `diadem` `dome` `mop` (messy hair + band) `hair` (+ `hairdo: braid/bun`) |
| Era/front | `front42: "su"/"de"/"be"` (WW2 Soviet/German/Belgian) · `kursk43` · `cold42` (winter) · `navy: sailor/officer` · `camo` + `gun: ak/ar` + `goggles` (modern) · `mail` + `cross` (crusades) · `rifle` `sword` `spear` `keris` |
| Regional | `kimono`/`hanten` + `obi` (1940s Japan) · `jarik` `jarikShort` `beskap` `batik` `shirtBatik` (Java) · `hijab` |
| Face/body | `skin` (`SKINS[0..4]`) `moustache` `beard` `bigBeard` `chops` `glasses` `monocle` `mole` `unibrow` `longNose` `curl` `hairTop` |
| Details | `sash` `belt` `hbelt` `buttons` `tie` `bowtie` `scarf` `fur` `pearls` `watch` `stetho` `headMirror` `gloves` `skirt` `dress` `lace` `armband` |
Presets: `RIFLEMAN` `OFFICER` `KID` `PARENT` `soldier(v, extra)` `townsfolk(v)` (toon.ts) and
`COMMANDER` `WORKER` `ELARA` `DAREN` `EDRIC` `KING` `STRANGER` (chars.ts). Start from a preset and override.

## 3. Acting
- **Expressions** (`expr`, blend with `{from, to, k}` so faces never snap):
  calm `neutral smile smile_closed content cool unbothered thinking` · tense `stern worried nervous nervous_ring
  alarmed fear terror shock` · negative `sad cry gloom tired pained angry furious rage annoyed vexed disgust` ·
  positive `joy delighted grin laugh laugh_xd relief awe idea aha` · comic `smug sly slygrin plotting sheepish
  awkward cringe deadpan unamused pout blush wink dazed crosseyed` · speech `yell shout_xd`.
- **Body modes:** `stand stroll march sit fall` (front), plus side `aim draw pull push swing`.
- **Arm poses:** `point up cheer fist reach shrug fold hips chest hug`, `wave`, `lean`, `headTilt`, `drag`
  (hat/hair follow-through), `armK` eases pose changes.
- **Props in hand:** `letter scroll newspaper phone camera mic cup mug lantern pocketwatch magnifier box parcel
  receipt card cig choc ball spoon ...`. A carried prop is drawn in front of the body.
- Rules: idle breathing + blinking always. Eyes move first, then head, then body. A walk cycle's steps match the
  ground speed. One gesture per line of dialogue, on the stressed word.

## 4. Framing the cast (the Ep.28 failures)
- A close-up shows head + shoulders with **≥ 6 % margin above the head**. Never crop through the head top or cut the
  body at the knees/hips at the frame edge (Ep.28 f1405).
- A character half outside the frame edge reads as a glitch (Ep.28 f1606, Yamashita). Either fully in, or clearly
  out with a deliberate over-shoulder.
- Feet stay above the bottom 25 % safe line in wides, and the card base must touch its shadow (no floating).

## 5. Consistency across shots
Define each lead once (`const PERCIVAL: Outfit = {...}`) and import it everywhere. Never re-type the colours per shot.
Keep a `cast.json` (id → outfit name, voice_id) so audio and visuals use the same IDs.
