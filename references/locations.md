# Casting: locations (sets)

Pick every location from this library first. Build new only what is missing, and write it as a reusable `build*`
function in its own file so the next episode can import it. All code is in the Remotion project `src/videos/diorama/`.

## Library (built and approved in earlier episodes)
| Location | Where | Notes |
|---|---|---|
| Open sea, realistic GLSL ocean, wakes, foam | `zimSea.ts` `makeOcean` · `hormuzAssets.ts` `makeRealisticOcean` | low camera at sea level |
| WW1 cruiser, merchant, U-boat | `zimSea.ts` `buildCruiser/Merchant/Uboat` | |
| Battleship / fleet, bridge, gunhouse, stokehold | `zimNavy.ts` `buildWarship`, `zimNavySets.ts` | Jutland, Singapore |
| Pacific + carrier deck | `Pearl14.tsx` `buildPacific`, `Doolittle11.tsx` `buildCarrier` | |
| Sky, clouds, night stars | `Doolittle11.tsx` `makeSky`, `brestLook.ts` `skyEnvironment` | |
| Planes: B-25, Zero, Stuka, Spitfire/Bf109, Sopwith Pup/Albatros, F-16, Su-35 | `Doolittle11.tsx`, `brestLook.ts`, `Britain27.tsx`, `bloody/BloodyApril.tsx` `buildPlane`, `hormuzAssets.ts` | |
| Cockpit POV | `cockpit.ts` `makeCockpit`, `Doolittle11.tsx` `buildCockpit` | |
| Tokyo 1942 machiya town | `Doolittle11.tsx` `buildTokyo` | |
| London rainy street, telegraph office, Room 40, White House, Congress, press | `zimSets.ts` | Ep.10 |
| Sarajevo 1914 street, cobblestone, cafe, classic car | `sarTex.ts`, `sarProps.ts`, `sarMap.ts` | |
| Brick fortress, river, trees (oak/poplar/willow), fields | `brestLook.ts`, `Brest20.tsx` | ink outline pass |
| Concrete fort + domes, gliders | `Eben21.tsx` | |
| Dover cliffs, grass airfield + hangar, Thames + Tower Bridge | `Britain27.tsx` | |
| WW1 trenches, no-man's land, wire, sandbags | `Truce9.tsx`, `Verdun13.tsx`, `War5.tsx`, `sarProps.ts` | fog |
| Wheat steppe + tanks, wrecks, dust | `Kursk18.tsx` | |
| Ruined city (Stalingrad), winter city + trench (Leningrad) | `Stalingrad17.tsx`, `Leningrad19.tsx` | |
| Desert, horses, Jerusalem walls | `hattin.ts`, `War6.tsx` | |
| Medieval courtyard, palace | `world.ts`, `Medieval*.tsx` | |
| Modern Gulf: refinery, tanker, drone boat, news phone | `hormuzAssets.ts` | |
| Singapore: coastal guns, causeway, shophouse street, surrender room, paper map | `Singapore28.tsx` | |
| KRL station + train interior | `LampuTerakhir.tsx` | |
| Indonesian village/neighbourhood | `Tetangga.tsx` | |
| Warung kopi | `KopiPakDarmo.tsx` | |
| Jakarta night street, coffee shop (three.js HTML) | `jakarta-malam/index.html`, `coffeeshop.html` | |
| Paper map (Natural Earth coast, stamps, arrows) | `Singapore28.tsx`, `sarMap.ts` | |
Index of exported builders: `assets/models-3d/README.md`. Update it when you add one.

## Location sheet (in `templates/casting.md`)
`| ID | Place + year | Shots | Library source / NEW | Time of day | Weather | Key props | Reference URL |`
- Research 2-3 real photos or paintings per place (museum, archive, Wikimedia Commons). Write what must be right:
  architecture, vehicles, signage, vegetation.
- Time of day and weather follow the story beat (colour script: cold, then hot, then cold).
- One "hero" element per location that sells it in 1 s (Tower Bridge, the guns facing the sea, the KRL door).

## Building a new location
1. Block it out with boxes and the camera paths from the shot table. Check the framing in 9:16 stills.
2. Replace the blocks with library pieces. Model only what is missing, to `references/world-quality.md` standards.
3. Run stills + `flicker_scan.py` (no glitches) before you add characters.
