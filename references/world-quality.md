# World quality: 3D that does not disappoint (planes, ships, water, grass, trees, sky)

**Gold standard:** Ep.27 *Battle of Britain* (`src/videos/diorama/Britain27.tsx`) and *Bloody April 1917*
(`src/videos/bloody/BloodyApril.tsx`). Before building any world, open those two files and copy their recipes.
Do not invent a new pipeline. Reference stills: render 16 frames of `clips/Britain27-1080p-v2.mp4` and
`out-bloody-april-1917/BloodyApril-v3-1080p.mp4` and keep the sheet open next to the new episode's sheet.

## 1. The gold recipe (what makes those two look good)
| Layer | Recipe (from the code) |
|---|---|
| Renderer | `antialias: true`, `toneMapping: NoToneMapping` on the renderer and **ACES Filmic in the composer**. `EffectComposer({frameBufferType: HalfFloatType})` + `BloomEffect({mipmapBlur: true})`. Render with `--gl=angle` and check one still with post on. |
| Shadows | `shadowMap.enabled`, `PCFShadowMap`, one sun. Clouds/sky never cast or receive. |
| Sky | One sky-dome `ShaderMaterial` that follows the camera (`clouds.position.copy(eye)`, `renderOrder = -5`). Noise clouds, sun direction, dusk factor, and **a distant landscape painted into the dome** (tree lines on the horizon, fields below, fading into haze). The horizon never shows an empty edge. |
| Atmosphere | `scene.fog = new FogExp2("#b6c9d5", 0.0009–0.0015)`, the same haze colour in the sky shader. Fog matches the sky = no seam. |
| Ground | Big terrain with a grass material patched in `onBeforeCompile`: field patchwork, hedge lines, soil tint and mown stripes in world space. `detail(mat, {amt, big: 1/30, fine: 1/2})` adds two-scale noise to every surface (grass, concrete, chalk, brick). |
| Grass up close | Instanced grass cards (`grassCard()`, ~12 000) **only near the camera** (`visible = eye.y < 20 && near`). Far grass = texture. Under an ink/outline pass grass cards read as black blocks: use the meadow texture there. |
| Trees | Instanced trees with varied scale/rotation/tint, in clumps and hedgerows, not a grid. Three species minimum (oak, poplar, willow in `brestLook.ts`). Dark blobs = add a lighter top tint and a sun-facing rim. |
| Buildings/cities | `InstancedMesh` for thousands of facades, roofs and chimney stacks. **Windows stay a constant world size** (never stretched with the box). A dark base under slabs so no grass shows through joints. |
| Planes | Period silhouette first (gull wing, biplane struts, radial vs inline engine). Then the details that sell it: rigging wires, struts, roundels/Balkenkreuz decals, wood or metal propeller with a motion-blur disc, exhausts, a canopy with reflection, landing gear with tyres, panel lines, and an exhaust/smoke trail. Bank into turns. The nose leads the path. |
| Ships | Hull with sheer and flare (not a box), waterline boot-top stripe, superstructure layers, funnels with smoke, guns, rails, lifeboats, flags. A bow wave + wake foam + a hull-contact foam ring. A ship sits **in** the water: the waterline is hidden by foam, never a hard plane cut. |
| Water | GLSL ocean (`makeOcean`, `makeRealisticOcean`): several wave octaves, fresnel sky reflection, foam on crests, a horizon fade into fog. Normals/detail fade out with distance (see the aliasing rule below). |
| Effects | Fire = additive sprites + smoke particles with soft round alpha. **Never cube particles** (Britain f1800 flak looked cheap). Flak = a black puff sprite that grows and fades. Debris = few, tumbling. Camera shake 4–6 px for 0.3 s. |
| Grade | Warm sun (≈1.0, 0.86, 0.68), cool shadows, slight bloom on the sky and fire, vignette + grain. The colour script per shot (cold, hot, cold). |
| Static meshes | Merge or instance static props (the code auto-instances repeated meshes: `!(o instanceof InstancedMesh)` → `new InstancedMesh`). Keeps 60 k objects fast. |

## 2. Anti-glitch rules (every one of these was seen in our renders)
| Glitch | Cause | Fix |
|---|---|---|
| Moiré/shimmer on the sea or a far field (Ep.28 f552–602) | high-frequency waves or texture lines smaller than a pixel | Fade the wave/detail amplitude by camera distance (`smoothstep(near, far, dist)`), mipmaps + `anisotropy = 8–16` on textures, fewer fine octaves when the camera is high |
| Noisy far grass (Bloody April f3360) | grass texture repeat too dense at grazing angles | anisotropy, lower repeat at distance, blend to flat field colour with fog |
| Coloured bar or blob covering part of the frame (Bloody April f1320) | an object crossing the camera's near plane | `near` 0.07 only in cockpit/face shots, else 0.5–1. Check camera paths against geometry. Hide props closer than 0.3 m |
| Flicker between two surfaces (z-fighting) | two faces at the same depth (Sarajevo double building, decals, road on ground) | offset 1–2 cm, or `polygonOffset` on decals; never place two buildings at one spot |
| Shadow acne / striped shadows | shadow bias | `shadow.bias = -0.0005`, `normalBias = 0.02`, a tight shadow camera around the action |
| Shadows popping / swimming | shadow camera follows the camera with no snapping | snap the shadow camera to texel steps, or fix it per shot |
| Stray line across a map (Ep.28 map f0–452) | a leftover graticule or edge mesh | hide debug or graticule meshes; check the map at 3 zoom levels |
| Floating feet, gaps under props | card or prop base above the ground | the contact shadow (`fxContact`) and the base on the terrain height |
| Things visible outside their scene | props left visible | `visible` driven by the shot table (`is("cliffs", ...)`) |
| Flat, empty horizon | no distant layer | the sky-dome landscape + fog, or a far tree line |
| Unreadable close-up (Bloody April f2040, gauges + a hand blob) | camera too close, no subject | a close-up needs a clear subject, a face or one readable instrument, and must be in focus |
| Head cut at the top (Britain f600, Ep.28 f1405) | card too big for the frame | framing rules in `characters.md` |
| Cheap cube particles | box geometry for flak/debris | sprites or low-poly irregular shards |

## 3. The quality gate (before a full render)
1. Stills: 50 evenly spaced (`stills.mjs`) → contact sheets. Compare them **side by side with the gold sheet**.
2. Flicker scan: `stills.mjs --pairs` renders frames f and f+1 at each point. `python3 $SKILL/scripts/flicker_scan.py <dir>`
   flags shimmering or z-fighting regions (pixels that change a lot between neighbouring frames while the camera
   barely moves) and writes heat maps.
3. Score each shot 1–10 on: model detail, ground/water, sky/atmosphere, light/grade, framing, cleanliness
   (glitches). **Anything below 8 gets fixed before rendering.**
4. Spot-check the riskiest moments at full resolution: near-plane flybys, water close-ups, explosions, cockpit.

## 4. When code models are not enough (connectors)
- **Concept and matte art** via Comfy Cloud `generate-image` (or any image model): a reference frame per location
  before building, so the target is clear. Background plates for the far distance can be an image on the sky dome.
- **Textures** (grass, chalk, hull rust, brick) via Comfy Cloud or Poly Haven (CC0). Always tile-checked + mipmapped.
- **3D models** via Comfy Cloud `generate-3d` (GLB) for a hero prop when procedural looks wrong. Check era accuracy, scale,
  and triangle count (< 150 k for a hero). Poly Haven / Kenney / Quaternius (CC0) for generic props. No modern models
  in a period scene.
- Details: `references/connectors.md`.
