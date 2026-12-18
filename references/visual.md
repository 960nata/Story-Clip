# Visual: realistic world, cartoon cast

Approved look: Ep.10 Zimmermann preview ("ini dia yang papa cari cari"). Rejected looks: tabletop/toy map,
a map without water, an unrealistic sea, modern downloaded models, blocky planes, Quaternius 3D people.

## World (realistic)
- GLSL ocean with low cameras at sea level, wakes, coal smoke and fog banks (Ep.7 Hormuz, Ep.9 Truce).
- Darker wartime light. Sun direction, sky, fog and shadow map follow the story time.
- Period-correct procedural models are **three.js code, not .glb**. Reuse them before building new ones:
  | Need | Source (remotion project `src/videos/diorama/`) |
  |---|---|
  | Ocean, cruiser, merchant, U-boat | `zimSea.ts` (`makeOcean`, `buildCruiser`, `buildMerchant`, `buildUboat`) |
  | Battleships, fleets | `zimNavy.ts`, `zimNavySets.ts` |
  | Rooms, offices | `zimSets.ts` |
  | Carrier, B-25, Zero, Tokyo, sky | `Doolittle11.tsx` |
  | Bricks, limestone, trees, Stuka, ink outline | `brestLook.ts` |
  | Cobblestone, facades, classic car, tank Mark IV, guns, sandbags | `sarTex.ts`, `sarProps.ts` |
  | Desert, horses, bows, Jerusalem | `hattin.ts` |
  | Tanks (Tiger/Panther/T-34), wheat, wrecks | `Kursk18.tsx` |
  Index and backups: `assets/models-3d/README.md`.
- Maps: an old paper map with a **painted sea**, Natural Earth coastlines, location dots and animated arrows.
  Red stamps with "thunk" scale 1.2 -> 1.0 and a 4 px shake. Maps are a 2D layer above or under the 3D scene.
- Effects: 2D fireball sprite + smoke particles, camera shake 6 px for 0.3 s, film grain + vignette everywhere.
  Colour script: cold opening, hot middle, cold ending.

## Cast (cartoon)
- 2D paper-cut toon cards (`toon.ts`, `chars.ts`, Britain27 / Lampu Terakhir style). Real people are recognisable
  by their uniform and props, not an exact face.
- Vary hats, hair, moustaches and costumes per person. Crowds and soldiers can be silhouettes or instanced cards.
- **No cut-offs:** long props (rifles, bows, spears, swords, flags) are 3D scene objects, never drawn past the
  card canvas. A hand carrying an object is drawn in front of the body. Check limbs at the card edge.
- **Nobody frozen:** idle breathing, walk/run cycles where steps match the travel, arm swing, gestures, eyes
  first. Mouth moves from voice amplitude for speaking lines.
- Chibi proportions (Lampu Terakhir): a longer torso, shorter legs, the torso planted on the thighs when seated (no floating).

## Camera + framing
- 1080x1920, 30 fps. Shorts safe zone: top 8 %, right 16 %, bottom 25 %, left 4 %. Feet and wheels stay inside it.
- Eased moves (no linear zooms), no hard cut inside one place. Meetings get one clear two-shot and a silent beat
  before dialogue.
- Big numbers and dates are on-screen cards (serif bold, 0.4 s fade).
- **Subtitles centred at 68–74 % of the height** (Ep.27/28 put them at ~85 %, under the Shorts UI). Max 2 lines, ≤ 32 characters per line.
- World-building standards, the gold recipes and the anti-glitch table: `world-quality.md`. Cast: `characters.md`. Sets: `locations.md`.

## Composition contract
- The composition id is `<Name><NN>` (for example `Singapore28`), registered in `src/index.tsx`. Duration =
  `timeline.json.frames`.
- Read `timeline.json` for shot start/end and `subs.srt` for captions. Play the single `mix.mp3` with
  `<Audio src={staticFile(...)} />` once.
- One `shot(t)` function maps time -> {camera, set, actors}. Assets outside their shot are `visible=false`.
- Demo/debug props (`demoNN`) are off for the final.
