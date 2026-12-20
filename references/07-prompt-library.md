# 07 · Prompt Library

Copy-ready prompts for AI-assisted development. Prompts are starting points, not excuses to skip art direction. Always attach the approved character sheet, palette strip, and style frame when a tool supports reference images. Never name a living artist, a studio, a franchise, or a reference channel in a prompt.

## 0. The Consistency Stack

Use this order every time:

1. **Style contract** (global look) → 2. **Lane modifier** (fable or horror) → 3. **Character DNA** (from the model sheet) → 4. **Action and framing** → 5. **Lighting and mood** → 6. **Negative prompt**.

Keep a prompt log with tool, model, seed, reference images, date, and human edits. If a tool supports seeds, reuse the seed for a background family; do not rely on a seed to keep a character consistent across different scenes.

## 1. Global Style Contract

```
Original 2D storybook animation still, flat vector shapes, clean readable silhouettes, minimal dark outlines, two-to-three tone cel shading, soft painterly atmosphere, layered foreground / midground / background with atmospheric depth, expressive large eyes, restrained paper grain, rural Bengal village, cinematic 16:9 composition, 1920x1080, no text, no logos, no watermark.
```

**Fable lane modifier**

```
Warm daylight, saturated monsoon greens, clear blue sky, mango-gold accents, terracotta earth, family-friendly wonder, gentle humour, lush storybook warmth.
```

**Folk-horror lane modifier**

```
Midnight indigo night, low-key moonlight, amber lantern pools, wet reflective surfaces, drifting mist, deep navy shadows, pale cyan ghost light, quiet folk dread, no gore.
```

**Universal negative prompt**

```
text, watermark, logo, signature, photorealistic, 3D render, plastic skin, glossy AI finish, anime speed lines, extra limbs, extra fingers, deformed hands, melted eyes, inconsistent character design, blurry, low resolution, oversaturated neon, gore, blood, monster, distorted script.
```

## 2. Character Model Sheet Prompt

```
Create a character model sheet for an original 2D storybook animation character.
[CHARACTER DNA: name, species/age, role, silhouette, head-to-body ratio, eye shape/colour, beak/snout/face, costume, signature prop, 4-6 hex colours with body-part mapping.]
Layout: front view, three-quarter view, side view, back view at the same scale; six expression heads (neutral, joy, fear, determination, sadness, surprise); four full-body poses (idle, walk/run, action, signature gesture); mouth chart with closed, small open, wide open, round, smile, frown; colour swatches with hex labels.
Style: flat vector storybook, clean silhouettes, minimal dark outlines, two-to-three tone cel shading, expressive large eyes, no text besides labels, plain light cream background, 16:9 sheet.
Negative: photorealistic, 3D render, extra limbs, inconsistent proportions, changing costume, watermark, logo.
```

### Example — fable lead (original)

```
Create a character model sheet for "Tuntuni", a tiny tailor bird heroine for a Bengali moral fable. Small round teardrop body, olive-green back, warm yellow breast, orange cheek patch, bright black eyes with two highlights, short needle-sharp beak, upright tail like a sewing needle, a tiny red thread spool tied to her waist. Head-to-body ratio 1:2.2. Palette: #6B8E3D olive, #F2C14E yellow, #E07A3F orange cheek, #2B2B2B beak/eyes, #C8453D thread, #FFF3D6 highlights. Front, 3/4, side, back; six expressions; four poses; mouth chart; swatches. Flat vector storybook style, clean silhouettes, minimal outlines, two-to-three tone shading, plain cream sheet, no text besides labels.
```

### Example — horror lead (original)

```
Create a character model sheet for "Moyna", a gentle village schoolteacher who appears as a ghost in a Bengali folk-horror story. Adult Bengali woman, late twenties, soft oval face, large tired eyes, dark hair in a loose bun, plain white cotton saree with a thin ash-red border, holding a small brass lantern. Ghost palette: #CFE9E4 pale cyan skin/rim light, #F4E8C1 cream saree, #7FA6B8 fog-blue folds, #B83B3B saree border, #FFB347 lantern glow, #0E2461 shadow. She should look human and kind, not monstrous. Front, 3/4, side, back; six expressions (calm, worried, gentle smile, sorrow, urgency, farewell); four poses; swatches. Flat vector storybook style, minimal outlines, soft translucent edge, plain dark-neutral sheet, no text besides labels.
```

## 3. Background Plate Prompts

Generate backgrounds **without characters** so they can be layered and animated. Ask for a clean playfield in the lower third and no text.

### 3.1 Fable — mango grove morning

```
Wide establishing background plate, original 2D storybook animation, rural Bengal mango grove in early morning. A huge old mango tree with a dark hollow and hanging green-gold fruit dominates the right third; a winding red-earth path and paddy fields stretch to the left; a distant village with tin roofs and palm trees sits under a soft blue sky with painterly clouds. Layered depth: foreground leaves at frame edge, midground tree and path, hazy far tree line, clear playfield in lower third. Warm sunlight, dappled shadows, saturated monsoon greens (#2E7D4F, #6DB36B), sky blue (#6FB7E8), mango gold (#F4B942), terracotta (#B45F3F). Flat vector shapes, minimal outlines, two-to-three tone shading, subtle paper grain, 16:9, 1920x1080, no characters, no text, no watermark.
```

### 3.2 Fable — kalbaishakhi storm

```
Same Bengali village mango grove as reference, now hit by a sudden kalbaishakhi storm. Dark slate-indigo sky (#33415C, #1D2A44), bending trees, flying leaves, rain sheets in three depths, puddles with splashes, a single warm window light in the distance. Foreground branches whip inward from the top left; the playfield is wet and reflective. Dramatic, family-friendly peril, no characters, flat vector storybook style, layered depth, 16:9, no text.
```

### 3.3 Horror — midnight bridge

```
Wide background plate, original 2D storybook animation, rural Bengal at midnight. An old wooden footbridge with cross-braced timber railings crosses a slow dark river; a full moon in a deep navy sky casts a broken reflection; reeds and water lilies frame the lower corners; faint mist drifts over the water; four unlit lantern posts line the bridge; a single lit kerosene lantern hangs on the near post. Palette: midnight navy #0E2461, river blue #325BAD, ink blue #17378B, moon cream #F4E8C1, lantern amber #FFB347, wet timber #3A3B3C. Layered foreground reeds, midground bridge, far bank with palm silhouettes, hazy moonlit sky. Quiet dread, no characters, no ghost, no text, flat vector shapes, minimal outlines, soft atmospheric depth, 16:9.
```

### 3.4 Horror — warm interior

```
Interior background plate, original 2D storybook animation, a modest Bengali village hut at night during a storm. Clay walls in warm terracotta, a wooden bed with a red quilt, a small kerosene lamp on a shelf, a closed blue wooden door, a window showing rain streaks and indigo night outside, hanging pots and a wicker basket. The lamp casts a warm amber pool (#FFB347, #E8893A); shadows fall in deep brown, not black. Safe, intimate, lived-in, no characters, no text, flat vector shapes, minimal outlines, 16:9.
```

### 3.5 Horror — dawn resolution

```
Wide background plate, same old wooden bridge at dawn after a storm, original 2D storybook animation. Soft peach and pale gold sky, mist rising from a calm river, wet planks reflecting the first light, one lantern still glowing amber on the near post, fresh green reeds, a distant village waking up. Palette shifts from navy to peach (#F2B880), cream (#FFF3D6), soft green (#6DB36B), gentle blue (#6FA8C9). Hopeful, quiet, no characters, no text, flat vector storybook style, layered depth, 16:9.
```

### 3.6 Environment variant prompt

```
Create a [TIME/WEATHER] variant of the attached background plate. Keep the exact composition, camera position, architecture, tree shapes, and horizon. Change only: sky, light direction, shadow shapes, colour palette, weather layers, practical lights, and surface wetness. Do not add characters or text. Match the flat vector storybook style and 16:9 framing.
```

## 4. Storyboard / Style Frame Prompt

```
Storyboard style frame for shot [SH_ID] of an original Bengali [LANE] animated film. [SHOT SIZE] from [CAMERA ANGLE]. [CHARACTER(S) + POSE + EXPRESSION] in [LOCATION]. Action: [ACTION]. Key light: [LIGHT]. Palette: [3 HEX CODES + LANE]. Composition: [RULE OF THIRDS / FOREGROUND FRAME / NEGATIVE SPACE]. Include a clear playfield and readable silhouette. Flat vector storybook animation, minimal outlines, two-to-three tone shading, cinematic 16:9, no text, no watermark.
```

## 5. Image-to-Video Prompts

Use image-to-video for 2–4 second atmospheric or hero inserts. Keep the first frame locked to an approved image. Do not ask the model to invent dialogue or complex character acting.

### 5.1 Slow push-in

```
Slow, smooth cinematic push-in toward [SUBJECT], 3 seconds, 24 fps, subtle parallax between foreground leaves and background, gentle wind moving foliage, [LANE ATMOSPHERE: drifting dust motes / light rain / mist], no camera shake, no character morphing, preserve exact character design and colours from the first frame.
```

### 5.2 Parallax truck

```
Slow lateral camera truck to the right across a layered 2.5D storybook scene, 4 seconds. Foreground reeds move fastest, midground [OBJECT] moves moderately, far bank and moon move slowly. Ambient motion: water shimmer, lantern flicker, fireflies. Keep all shapes flat and clean, no morphing, no text.
```

### 5.3 Rain and lantern

```
Locked-off 3-second atmospheric insert of an old wooden bridge at midnight in heavy monsoon rain. Rain falls in two depths, puddles ripple, the hanging lantern sways slightly and its amber flame flickers, mist drifts across the river. No characters, no camera shake, no text, flat vector storybook style, deep navy palette.
```

### 5.4 Ghost reflection reveal

```
3-second shot: a young man looks into a small round mirror on a bicycle van; in the mirror, a soft pale-cyan woman in a white saree with a brass lantern appears behind him. Slow push-in on the mirror, rack focus from his shoulder to her reflection, rain streaks in the background, lantern glow flickers. Her expression is calm and tired, not monstrous. Preserve exact faces, no morphing, no extra limbs, no gore.
```

### 5.5 Storm transformation

```
5-second hero shot: the sky over a Bengali village turns from warm afternoon gold to dark slate-indigo as a kalbaishakhi storm rolls in. Clouds surge across the frame, trees bend, leaves and dust fly, rain sheets sweep from right to left, a single tin-roof house glows with warm window light. Flat vector storybook animation, layered depth, dramatic but family-friendly, no characters, no text.
```

## 6. Thumbnail Prompt

Generate a clean art plate, then add Bengali typography manually in a design tool. AI-generated Bengali text is often wrong.

```
YouTube thumbnail art, 16:9, high-contrast poster composition, original 2D storybook animation style. [LANE: Fable bright saturated greens and sky blue / Folk horror deep navy and lantern amber]. Hero: [CHARACTER + EXPRESSION + ACTION] on the right third, looking toward [THREAT/CLUE] on the left third. Foreground framing [LEAF/REED/BRIDGE], strong rim light, readable silhouette, one clear emotion ([FEAR/HOPE/DETERMINATION]). Leave clean dark space in the upper left for a two-line Bengali title and a small circular inset area in the lower left. No text, no letters, no logo, no watermark. 1280x720.
```

### Example — fable thumbnail art plate

```
YouTube thumbnail art, 16:9, original 2D storybook animation. A tiny olive-green tailor bird with a yellow breast and orange cheek stands bravely at the bow of a giant leaf umbrella-boat, holding a glowing needle like a mast, riding a rushing flood. Three frightened baby birds and a small girl huddle under the umbrella. Dark storm clouds and a bending mango tree in the background, warm golden light breaking through the rain. Bright saturated greens, gold, and slate blue. Hero on the right, threat on the left, clean upper-left space for a two-line Bengali title, no text, no logo, 1280x720.
```

## 7. Voice Direction Prompts (TTS or Voice Actor)

### Narrator brief

```
Voice: warm Bengali storyteller, mid-40s, intimate and slightly wry, like an elder telling a story by lantern light. Pace: [FABLE 80 / HORROR 55] Bengali words per minute. Delivery: conversational, clear consonants, natural breath, slow down before reveals. Avoid: newsreader brightness, theatrical shouting, monotone, heavy gravitas. Language: standard Bangla with light rural colour. Do not mispronounce names; follow the pronunciation glossary.
```

### Character brief template

```
Character: [NAME], [ROLE]. Voice age: [AGE]. Pitch: [LOW/MID/HIGH]. Tempo: [SLOW/MEASURED/QUICK]. Texture: [WARM/BRIGHT/BREATHY/SMOOTH/GRAVEL]. Personality: [2-3 TRAITS]. Verbal habit: [HABIT]. Relationship to listener: [INTIMATE/DISTANT/FORMAL]. Avoid: [2 THINGS]. Read the following lines with [EMOTION] and pause [WHERE].
```

### Ghost brief

```
Voice: a tired, gentle Bengali woman in her late twenties, speaking very close to the listener's ear, almost a whisper, no monster growl, no pitch-shift. Slow, breathy, human, warm. Slight room reverb. She is asking for help, not trying to scare. Lines: [LINES]. Pause 400 ms before the final word.
```

## 8. Music and SFX Briefs

### Music brief

```
Original score for a [RUNTIME]-minute Bengali [LANE] animated film. Instrumentation: [BANSURI, HARMONIUM, DOTARA, EKTARA, LIGHT TABLA, STRINGS / LOW DRONE, BOWED METAL, FRAME DRUM, LOW FLUTE]. Tempo: [70-90 BPM / 50-65 BPM]. Structure: 20-40 second loops with intro, bed, lift, and button; stems for music editor. Motifs: [HERO THEME], [THREAT OSTINATO], [GHOST/MYSTERY MOTIF]. No vocals unless specified; no named artist or film references. Deliver 48 kHz WAV stems.
```

### SFX list template

```
Build a 5-layer sound bed for [SCENE]: ambience ([3 ELEMENTS]), foley ([5 ACTIONS]), music ([MOOD + CUE]), accents ([2-3 MOMENTS]). Keep voice clear; no dead air; target -14 LUFS integrated, -1 dBTP, LRA 5-7 LU.
```

## 9. Vision QA Prompt

Use a vision-capable model on a contact sheet or a single frame.

```
You are a strict animation art director. Review this frame/contact sheet for a Bengali 2D storybook animated film. Check and report: (1) character consistency with the described model sheet, (2) extra/missing limbs or fingers, (3) warped or melted faces/eyes, (4) Bengali text errors, (5) palette drift, (6) composition/silhouette readability at thumbnail size, (7) generic AI gloss or plastic rendering, (8) accidental watermark/logo, (9) whether the frame belongs to the same film as the others. Return a bullet list of concrete defects with frame numbers and a PASS/FAIL verdict. Do not be polite; be specific.
```

## 10. Metadata Draft Prompt

```
Draft YouTube metadata for an original Bengali [LANE] animated film titled "[TITLE]". Logline: [LOGLINE]. Promise: [PROMISE]. Characters: [LIST]. Moral/twist: [ONE LINE]. Audience: [AUDIENCE]. Provide: 6 title variants (hook in first 40 characters, no misleading claims), a 3-paragraph description in Bengali with hook, stakes, character list, moral/question, subscribe CTA, 3 hashtags, 20 tags mixing Bengali and transliterated/English search terms, 6 chapter titles with timings, a pinned comment question, and 3 Shorts concepts. Keep the tone honest and family-safe.
```

## 11. Prompt Anti-Patterns

| Anti-pattern | Why it fails | Fix |
|---|---|---|
| Naming a studio, film, or living artist | Legal risk and generic imitation | Describe visual properties directly |
| Asking for Bengali title text inside an image | Models misspell Bengali matras | Generate art plate, set type manually |
| One prompt for a whole scene | No layer control, no consistency | Separate background, character, prop, FX prompts |
| Changing seed only | Does not preserve character design | Use model sheet + reference images + continuity check |
| Generating dialogue shots with AI video | Faces and mouths morph | Rig/animate dialogue; use AI only for inserts |
| Overloading the negative prompt with 100 terms | Dilutes the important constraints | Keep 10–15 high-value negatives |
| Using reference frames as image prompts | Copies protected art and designs | Use text descriptions and original model sheets |
