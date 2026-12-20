# 03 · Visual Bible

The references look like a **Bengali storybook brought to life**: flat vector shapes, saturated natural colour, clean silhouettes, large expressive eyes, and rural Bengal rendered with affection rather than postcard clichés. The horror lane keeps the same graphic language but drops the sun: indigo night, lantern pools, wet reflections, mist, and a single white figure moving through the dark.

This bible defines that look precisely enough to reproduce across hundreds of shots without character drift or palette mush. It is original art direction, not a copy of any reference frame.

## 1. Style Thesis

**Name:** Bengali Storybook Cinema — *layered flat-vector 2.5D with graphic silhouettes, painterly light, and continuous atmosphere.*

| Property | Rule |
|---|---|
| Medium look | Clean vector shapes with minimal or coloured outlines; no sketchy linework, no photoreal 3D, no glossy plastic |
| Shape language | Rounded, readable silhouettes; one dominant shape per character (round, wedge, teardrop, tall oval) |
| Shading | Two-to-three tone cel shading plus a soft gradient or multiply layer for mood; no noisy rendering |
| Texture | Subtle paper grain, dry-brush foliage, stippled wood, watercolour cloud edges; texture stays below 10% contrast |
| Eyes | Large, dark, with two highlights; eyebrows carry most of the emotion |
| Depth | Minimum five layers per background; atmospheric perspective; foreground framing elements |
| Light | One clear key light per scene, coloured ambient fill, practical light sources (lantern, window, moon, fireflies) |
| Motion | Everything alive: parallax drift, breathing, blinking, rain, leaves, water shimmer, lantern flicker |
| Forbidden | Generic AI gloss, over-rendered 3D, photorealism, anime speed lines, Western fairy-tale castles, neon cyberpunk, inconsistent outlines |

### Style contract (paste into every image prompt)

> Original 2D storybook animation still, flat vector shapes with clean readable silhouettes, minimal dark outlines, two-to-three tone cel shading, soft painterly atmosphere, layered foreground/midground/background with depth haze, rural Bengal village setting, expressive large eyes, restrained paper grain, cinematic 16:9 composition, no text, no logos, no watermark.

Add the lane modifier:

- **Fable:** `warm daylight, lush monsoon greens, clear blue sky, golden accents, family-friendly storybook mood`
- **Folk horror:** `midnight indigo palette, low-key moonlight, amber lantern pools, wet reflections, drifting mist, quiet dread, no gore`

## 2. Colour Scripts

Use the 60-30-10 rule: 60% dominant field, 30% supporting field, 10% accent. Keep character palettes inside the scene's 10–30% ranges so they separate from the background.

### Fable palette

| Role | Colour | Hex | Use |
|---|---|---|---|
| Dominant green | Mango leaf | `#2E7D4F` | Tree canopies, paddy fields |
| Green light | New leaf | `#6DB36B` | Sunlit foliage, grass highlights |
| Green deep | Jamun shade | `#1B4D3E` | Forest depth, night foliage |
| Sky | Monsoon blue | `#6FB7E8` | Daylight sky, water highlights |
| Sky deep | River blue | `#2F6FB0` | River bodies, storm edges |
| Warm neutral | Sunlit earth | `#D9A15B` | Paths, clay walls, dry bamboo |
| Earth deep | Terracotta | `#B45F3F` | Roof tiles, pots, wood |
| Accent | Mango gold | `#F4B942` | Hero accents, lanterns, ripe fruit, joy |
| Alert | Sindoor red | `#D6453D` | Danger, hero plume, warning |
| Storm slate | Kaalboishakhi | `#33415C` | Storm clouds, danger skies |
| Storm indigo | Deep rain | `#1D2A44` | Night storm, silhouettes |
| Warm white | Rice light | `#FFF3D6` | Highlights, text, clouds |

**Fable colour journey**

1. **Morning / home:** 70% greens and sky blue, 20% warm earth, 10% mango gold and red. Feels safe and abundant.
2. **Disruption / storm:** shift to 60% slate and indigo, 25% desaturated green, 15% cold white lightning. Keep character accents saturated so they remain readable.
3. **Separation / night:** deep blue-green base, 10% warm amber lantern pools and firefly gold. Warm lights equal hope.
4. **Climax / dawn:** slate lifts to peach and gold; greens return more saturated than Act 1. The palette itself resolves the story.
5. **Finale:** full golden-hour greens and sky blue, with hero accents at their brightest.

### Folk-horror palette

| Role | Colour | Hex | Use |
|---|---|---|---|
| Dominant night | Midnight navy | `#0E2461` | Sky, river depth, shadow mass |
| Night mid | River blue | `#325BAD` | Moonlit water, mid-distance haze |
| Night deep | Ink blue | `#17378B` | Cloud masses, deep shadow |
| Shadow green | Night foliage | `#1F4A44` | Trees, bamboo, reeds |
| Warm anchor | Lantern amber | `#FFB347` | Lanterns, windows, hope |
| Warm interior | Clay lamp | `#E8893A` | Hut interiors, skin warmth |
| Moonlight | Rice cream | `#F4E8C1` | Moon, highlights, title text |
| Ghost | Pale cyan-white | `#CFE9E4` | Ghost saree, rim light, mist |
| Ghost shadow | Fog blue | `#7FA6B8` | Ghost folds, mist depth |
| Alert | Ash red | `#B83B3B` | Danger, bindis, border of saree, one prop only |
| Wet earth | Monsoon mud | `#3A3B3C` | Bridge timber, storm ground |

**Folk-horror colour journey**

1. **Omen / night bridge:** 80% navy and river blue, 10% cream moonlight, 10% lantern amber. The ghost is a pale cyan-white accent.
2. **Daytime village:** desaturated warm greens and dusty gold; slightly faded so it feels like a memory. This makes the night scenes hit harder.
3. **Home interior:** amber and terracotta dominate. This is the emotional safe zone; shoot it warm even during the storm.
4. **Flood / climax:** navy rises to 85%, lantern amber shrinks to small pools, wet highlights double. The ghost carries the only cool-white light.
5. **Dawn:** peach, pale gold, soft green, and a single lingering lantern. The night palette dissolves; the bridge is finally safe.

### Palette discipline

- Every scene gets a colour script row before boards: dominant, support, accent, practical light, forbidden colour.
- Do not use pure black `#000000` for shadows; use lane-specific deeps (`#1D2A44` or `#0E2461`).
- Do not use pure white `#FFFFFF` for large areas; use rice light or moon cream.
- Keep the ghost's cyan-white unique to the ghost; never use it on furniture or clothing of living characters.
- Check thumbnails in grayscale: the hero must still separate from the background by value, not only hue.

## 3. Character Design System

### Proportions and silhouettes

| Type | Head-to-body | Eye size | Silhouette key |
|---|---|---|---|
| Small bird hero | 1:2 to 1:2.5 | Large, 18–22% of head | Round body + one signature tail/crest/beak shape |
| Medium animal | 1:2.5 to 1:3 | Large, 14–18% of head | Wedge or teardrop body + distinct ears/snout/tail |
| Large animal / threat | 1:3 to 1:3.5 | Medium, 10–14% of head | Heavy chest, long limbs, clear jaw/teeth silhouette |
| Human adult | 1:4.5 to 1:5.5 | Medium-large, 8–12% of face | One shape (tall oval, pear, wedge) + signature garment |
| Human elder | 1:4.5 to 1:5.5 | Slightly smaller, deeper lids | Rounded back, shawl/stick/lantern, white hair shape |
| Child | 1:3.5 to 1:4 | Large, 15–18% of face | Round head, short limbs, simple clothing |

### Cast colour coding

Give each recurring character a **signature accent** that appears in every shot, even at night:

- Hero: one warm accent (mango gold, leaf green, or terracotta).
- Emotional partner: one soft accent (cream, pale blue, or pink).
- Trickster / comic ally: high-contrast accent (orange, bright teal, or yellow).
- Antagonist: cold or dark accent plus one alert colour used sparingly (red eye, red scarf).
- Ghost: pale cyan-white plus one warm human detail (a red saree border, a brass bell, a tiffin box) so the audience reads the person, not only the spectre.

### Character DNA Card

Complete this card before generating a model sheet. Full template: [`templates/character-bible.yaml`](../templates/character-bible.yaml).

| Field | What to specify |
|---|---|
| Names | Bengali name, English transliteration, pronunciation note |
| Role | Story function and relationship to hero |
| Silhouette | One sentence: “small teardrop bird with an upright needle-like tail and a red cheek spot” |
| Proportions | Head-to-body ratio, eye size, limb length, hand/paw style |
| Face | Eye shape and colour, brow style, beak/snout shape, mouth shapes, blush/freckles |
| Palette | 4–6 hex codes with body-part mapping |
| Wardrobe / props | Only what the story uses; one signature prop per lead |
| Expressions | Six required: neutral, joy, fear, determination, sadness, surprise |
| Poses | Four required: idle, action, reaction, signature gesture |
| Animation notes | Rig pivots, mouth set, blink cycle, secondary motion parts |
| Do-not list | What must never change (eye colour, missing tooth, shawl side, tail length) |

### Model sheet contents

One sheet per lead and one line-up sheet for the whole cast:

1. Front, 3/4, side, and back views at the same scale.
2. Six expression heads.
3. Four full-body poses: idle, walk/run, action, emotional beat.
4. Mouth chart: closed, small open, wide open, “O”, “E”, smile, frown.
5. Colour swatches with hex codes.
6. Scale line-up with the tallest and shortest character.
7. Props drawn separately at the same scale.

Approve the sheet before generating a single background or shot. If the model sheet is inconsistent, every downstream asset will be inconsistent.

### Expression and acting notes

- **Brows do 60% of the work.** Raise both for surprise, one for suspicion, inward for worry, flat for deadpan.
- **Eyes lead the head.** Move the pupils first, then the head, then the body.
- **Hands and wings need a default gesture.** Give each lead one signature pose that reveals character.
- **Avoid the “dead-eyed stare.”** Even neutral faces need a slight brow angle, a catchlight, or a small smile/sadness asymmetry.
- **Villains are not ugly by default.** Give them charm, posture, or comic vanity; let their actions make them threatening.
- **Children and animals are never grotesque.** Peril is shown through framing, shadow, and off-screen sound, not graphic distortion.

## 4. Bengali Environment Kit

Build a reusable library of at least 12 locations, each with day / night / weather / damaged variants. This is what makes the world feel lived-in while keeping production manageable.

### Core locations

1. **Mango grove** — big twisted tree, hanging fruit, dappled light, exposed roots.
2. **River ghat** — wooden steps, moored boats, reeds, water hyacinth, mist at dawn.
3. **Paddy fields** — patchwork greens, narrow bunds, a lone egret, power lines in the distance.
4. **Village path** — red-earth lane, banana grove, betel vines, tin-roof houses, cycle van.
5. **Pond** — still water, lotuses, bathing steps, reflections of palms.
6. **Bamboo grove** — vertical rhythm, filtered light, creaking stalks, fireflies at night.
7. **Tin-roof house** — veranda, clay stove, hanging pots, quilt, kerosene lamp, courtyard.
8. **Schoolroom / veranda** — wooden benches, slate, blackboard, rain leaking through the roof.
9. **Old wooden bridge** — cross-braced timbers, lantern posts, river below, frogs and water lilies.
10. **Market / village square** — tea stall, hanging lanterns, sacks of grain, cycle bells.
11. **Forest edge / char land** — tall grass, date palms, wide sky, sandbars.
12. **Hollow tree / nest interior** — warm wood grain, soft circular framing, small window to the world.

### Layer stack for every background

| Layer | Contents | Parallax factor | Notes |
|---|---|---:|---|
| L0 Sky / far | Sky gradient, moon/sun, stars, far hills, cloud banks | 0.02–0.04 | Extend 15% beyond frame for camera moves |
| L1 Back | Distant tree line, river bend, far fields, village silhouettes | 0.06–0.08 | Lower contrast, cooler, hazy |
| L2 Mid | Main location, house, big tree, bridge, playfield boundary | 0.12–0.18 | Where most action happens; keep contrast readable |
| L3 Playfield | Ground plane, path, foreground water, floor | 0.18–0.25 | Character shadows and contact points live here |
| L4 Foreground | Leaves, branches, grass, reeds, doorframe, curtain | 0.30–0.45 | Slightly darker and softer; used for framing |
| L5 Atmosphere / FX | Rain, mist, light shafts, fireflies, dust, lantern glow, reflections, vignette, grain | 0.05–0.60 | Animate continuously; never flatten the layers beneath |

**Atmospheric perspective:** far layers lose saturation, shift toward the ambient sky colour, and lose fine detail. Playfield layers stay crisp and saturated.

### Time-of-day and weather variants

For each major location, produce at least:

- **Day clear** — full palette, crisp shadows.
- **Golden hour / dawn** — warm rim light, long shadows, peach sky.
- **Night clear** — navy/indigo, moon rim light, practical lanterns, fireflies.
- **Storm / rain** — desaturated sky, wet specular highlights, rain sheets, mist, swaying foliage.
- **Aftermath / damaged** — puddles, broken branches, fallen leaves, muted colour.

Do not simply darken a daytime background to make night. Repaint the value structure, add practical lights, and change the shadow shapes.

### Prop kit

List every prop that the plot touches, and give each one a fixed design sheet: nest, doorway, drum trunk, lantern, betel quid, coin, mirror, bell, midwife's bag, umbrella, needle, thread spool, clay pot, school slate, medicine box, boat oar, bicycle-van bell. Props that pay off in the climax must be drawn at higher detail and shown in close-up at least twice before.

## 5. Composition and Camera Language

### Frame rules

- **Aspect:** 16:9, 1920×1080 master. Protect title-safe and action-safe areas; keep key faces out of the bottom 12% where YouTube UI and captions sit.
- **Horizon:** place at upper third for small/vulnerable characters, lower third for dominance or landscape awe.
- **Rule of thirds:** place eyes and key props on intersections. Centre only for title cards, symmetry, or a deliberate confrontation.
- **Foreground framing:** use a leaf, branch, doorway, or reed cluster in the foreground on at least half of exterior shots. It creates depth for free.
- **Negative space:** leave 25–40% of the frame calm so the eye knows where to look. Do not fill every corner with detail.
- **Eye-line:** keep consistent screen direction within a scene. If the hero looks right, the threat usually enters from frame left.
- **Blocking:** arrange characters in triangles, not straight lines. Vary heights and distances.

### Shot sizes

| Shot | Use | Frequency guide |
|---|---|---|
| Establishing vista | Place the world, show scale, breathe | 1 per new location/act, 4–8 s |
| Wide two-shot | Relationship, confrontation, comedy | Workhorse |
| Medium single | Dialogue, decision, reaction setup | Workhorse |
| Close-up | Emotion, clue, realization | 1–2 per scene |
| Extreme close-up / insert | Prop, eye, hand, footprint, coin, doorway | 1 per clue or payoff |
| Over-the-shoulder / POV | Subjectivity, suspense, reveal | Horror: frequent; fable: occasional |
| Low angle | Threat, awe, power shift | 1–2 per act |
| High angle / aerial | Vulnerability, geography, “all is lost” | Opening, act breaks, finale |

### Camera moves

| Move | Emotional meaning | Recipe |
|---|---|---|
| Slow push-in | Intimacy, realization, rising tension | 2–5% scale over 3–6 s, ease-in-out |
| Slow pull-out | Loneliness, reveal of scale, aftermath | Start 108–112%, end 100%, 4–8 s |
| Lateral truck / parallax drift | Travel, unease, “something is out there” | Move layers at different speeds; 1–3% frame travel per second |
| Tilt up / crane | Awe, reveal, hope | Ease out at the top; hold 1 s on the reveal |
| Rack focus | Shift attention between foreground and background | Blur one layer 8–12 px, shift over 0.6–1.2 s |
| Handheld drift | Unease, chaos, storm | Very subtle 0.2–0.5% sinusoidal drift; never shaky-cam |
| Whip pan / match cut | Comic beat, time jump, energy | 4–8 frames blur, land on a matching shape/colour |

**The 4-second rule:** no shot should sit without either a camera move, a character action, or a significant ambient change for more than 2 seconds. Long holds are allowed only for title cards, songs, and finales, and even then the background must live.

## 6. Typography, Title Cards, and On-Screen Text

### Title card

- **Font:** bold Bengali display lettering with thick strokes and clear matras; pair with a clean Bengali sans for subtitles/metadata if needed.
- **Treatment:** warm cream or golden fill, dark indigo/brown outline, subtle drop shadow, optional 3D extrusion or inner gradient. Never use thin display weights that disappear on mobile.
- **Layout:** title in the upper-middle or lower-left third, never covering the hero's eyes. One to three words per line. Keep it readable at 320 px wide.
- **Timing:** cut in at 12–15 s, hold 5–8 s. Animate a slow push, light bloom, leaf fall, rain, or drifting fireflies behind it.
- **Sound:** a short musical motif or title sting that resolves into the main theme; no dead air.

### Watermark

Small, semi-transparent channel handle in a lower corner, 35–50% opacity, never over a face or a clue. Use the same position for the entire film.

### End card

- “সমাপ্ত” in cream display lettering over a living version of the final location, 2–4 s.
- Subscribe card with avatar/handle, 5–8 s, plus one suggested-video thumbnail.
- Keep the final music/ambience playing underneath; do not cut to silence.
- Fable: optional short moral line on screen. Horror: no moral lecture; let the final narration carry it.

### Captions

The references ship no caption track. Ship a clean Bengali SRT (and English if budget allows). Use 1–2 lines, max 42 characters per line for Bengali, 2–5 s per cue, no speaker labels unless multiple voices overlap. Do not burn captions into the master unless the platform requires it.

## 7. Visual Quality Checklist

Before a background or character is approved:

- [ ] Does the silhouette read at 160×90 px?
- [ ] Is the hero separable from the background in grayscale?
- [ ] Does the scene obey its colour-script row (dominant / support / accent / practical)?
- [ ] Are at least five depth layers present, with atmospheric perspective?
- [ ] Is there one clear key light and one practical light source?
- [ ] Are character proportions, eye colour, costume, and props identical to the model sheet?
- [ ] Is there any generic AI gloss, plastic 3D, extra fingers, melted lines, or warped text? Reject and regenerate.
- [ ] Does the frame still work with the bottom 12% covered by platform UI?
- [ ] Is there a calm area for the eye, or is every corner competing for attention?
- [ ] Does the image feel like it belongs to the same film as the previous shot?

## 8. Style Prompt Blocks

Use these as the visual foundation in `references/07-prompt-library.md`.

**Global style block**

> Original 2D storybook animation, flat vector shapes, clean silhouettes, minimal dark outlines, two-to-three tone cel shading, soft atmospheric depth, five-layer parallax composition, expressive large eyes, subtle paper grain, rural Bengal village, 16:9 cinematic framing, no text, no logo, no watermark.

**Fable modifier**

> Warm daylight, saturated monsoon greens, clear blue sky, mango-gold accents, terracotta earth, family-friendly wonder, gentle humour, storybook warmth.

**Folk-horror modifier**

> Midnight indigo night, low-key moonlight, amber lantern pools, wet reflective surfaces, drifting mist, deep navy shadows, pale cyan ghost light, quiet folk dread, no gore, no jump-scare imagery.

**Negative block**

> text, watermark, logo, signature, photorealistic, 3D render, plastic skin, glossy AI finish, anime speed lines, extra limbs, extra fingers, deformed hands, melted eyes, inconsistent character design, blurry, low resolution, oversaturated neon, gore, blood, horror monster, distorted Bengali script.
