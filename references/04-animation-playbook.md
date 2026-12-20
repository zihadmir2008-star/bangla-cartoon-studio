# 04 · Animation Playbook

The references are not full frame-by-frame animation. They are **limited character animation inside a constantly moving 2.5D world**: layered backgrounds, slow virtual-camera moves, ambient rain/fireflies/water, and small rig performances. Measurement shows 84% of sampled frames contain active motion and fewer than 0.5% are near-static. That is the lesson: *limited animation, unlimited life.*

This playbook explains how to match that rhythm and then exceed it with better acting, weight, secondary motion, and 3–5 genuinely stunning hero shots per film.

## 1. The Motion Hierarchy

Every shot should have at least three levels of motion running at once. If one level is missing, the shot feels dead; if all levels are loud, the shot feels chaotic.

| Priority | Layer | Examples | Typical amplitude |
|---|---|---|---|
| 1 | **Camera** | Slow push, pull, truck, tilt, handheld drift | 2–8% over the shot |
| 2 | **Character body** | Breathing, weight shift, head turn, step, gesture | 1–10% of body size |
| 3 | **Face** | Blink, brow, pupil, mouth shape, swallow | Small but readable |
| 4 | **Secondary** | Feathers, tail, scarf, saree hem, hair, leaves, lantern swing | Lag 2–5 frames behind the body |
| 5 | **Atmosphere** | Rain, mist, fireflies, dust motes, water shimmer, smoke, light flicker | Continuous, looped |
| 6 | **FX accents** | Splash, impact, lightning, spark, tear, wind gust | Short, 3–12 frames |

**Rule:** camera drift alone is not enough for an emotional close-up. Add breath, blink, and brow. **Rule:** ambient rain alone is not enough for a dialogue scene. Add gesture and eye-led acting.

## 2. The Twelve Motion Rules

1. **Never freeze.** Hold poses only with a living hold: breath, blink, hair/feather drift, or a tiny camera drift.
2. **Anticipate.** Before a reach, jump, turn, or strike, move 3–5 frames in the opposite direction.
3. **Overshoot and settle.** Move slightly past the target, then settle back in 3–6 frames.
4. **Use arcs.** Heads, hands, wings, and tails travel on curves, not straight lines.
5. **Lead with the eyes.** Pupils move first, then head, then torso, then limbs.
6. **Sell weight.** A heavy body takes longer to start and stop; a light body moves faster and floats. Add a small squash on contact and stretch on launch.
7. **Stagger the parts.** Head reaches the pose first, torso follows 2–3 frames later, tail/cloth 4–6 frames later.
8. **Blink on emotion changes.** Blink before a realization, after a reveal, or to break a stare. Every 3–5 seconds in dialogue; less in awe.
9. **Mouths hit stressed syllables.** Use 4–6 visemes (closed, small, wide, round, teeth, frown) and accent the vowel on the stressed word, not every syllable equally.
10. **Silhouette the pose.** If the audience cannot read the action as a black shape, exaggerate the line of action.
11. **Use negative acting.** A small stillness before a decision is more powerful than constant fidgeting, as long as the camera and atmosphere keep moving.
12. **Cut on action.** Cut in the first third of a movement, not after it finishes; the viewer's eye carries the motion across the cut.

## 3. Rig Architecture

### Animal rig (8–12 parts)

```
ROOT
├── body (breath scale, squash/stretch)
│   ├── chest / wing_L / wing_R
│   ├── tail (2–3 segments, lag)
│   ├── leg_L / leg_R (2 segments each)
│   └── neck
│       └── head (tilt, turn, nod)
│           ├── eye_L / eye_R (pupil, lid, brow)
│           ├── beak_upper / beak_lower (or snout + jaw)
│           └── crest / ear / cheek (secondary)
└── prop_attach (nest, needle, lantern, drumstick)
```

### Human rig (12–16 parts)

```
ROOT
├── hips
│   ├── torso (bend, twist, breath)
│   │   ├── chest
│   │   ├── arm_L / arm_R (upper, forearm, hand)
│   │   └── neck → head (tilt, turn, nod)
│   │       ├── eyes, brows, lids
│   │       ├── mouth set
│   │       └── hair / turban / veil / shawl
│   ├── leg_L / leg_R (thigh, shin, foot)
│   └── garment (saree, lungi, shawl) with 2–4 lag chains
└── prop_attach (bag, lantern, oar, slate)
```

### Rig rules

- **Pivots:** place joints at the visual centre of rotation, not at the bounding-box corner.
- **3/4 view is the default.** Build front and 3/4 as replacement heads/torsos; avoid warping a flat front view into a profile.
- **Mouth set:** 5–7 mouth shapes per character; swap, do not stretch a single mouth into mush.
- **Eye rig:** separate pupil, iris, lid, and brow layers; keep catchlights locked to the light direction.
- **Hands:** mitten-style hands for animals and children, four-finger plus thumb for adult humans. If a hand is not the focus, keep it in silhouette or behind the body.
- **Mesh warp:** use sparingly for head turns, cloth billow, and squash/stretch. Over-warping flat vector art looks rubbery.
- **Layer naming:** `CH_[NAME]_[PART]_[VIEW]_v01`. No unnamed layers in a handoff.

## 4. Shot Recipes

Each recipe lists the minimum layers, the motion loop, and the camera. Use these as building blocks; every shot in the film should map to one of them or a deliberate combination.

### 4.1 Establishing Vista

- **Layers:** sky, far hills, back tree line, mid location, playfield, foreground branch/reeds, atmosphere.
- **Motion:** clouds drift 1–2 px/s, foliage sways 1–2°, water shimmers, birds cross, foreground leaves sway with lag.
- **Camera:** slow push-in or lateral truck with parallax; 4–8 s.
- **Use:** location intro, act break, aftermath, finale.

### 4.2 Character Reveal

- **Layers:** background (soft focus), foreground framing, character, dust/leaves/light rays.
- **Motion:** the character enters or turns to camera; one signature gesture; secondary motion settles; hold with breath.
- **Camera:** small push-in or tilt-up; 3–5 s.
- **Use:** first appearance of a lead, villain, or ghost.

### 4.3 Two-Shot Dialogue

- **Layers:** background, two characters (3/4 and 3/4 or 3/4 and back), foreground prop, atmosphere.
- **Motion:** speaker gestures on stressed syllables; listener blinks, nods, reacts; weight shifts; cloth/feathers lag. Cut to singles for long exchanges.
- **Camera:** very slow push or drift; 3–6 s; alternate singles every 2–4 s.
- **Use:** negotiation, confrontation, comic banter, confession.

### 4.4 Insert / Clue Close-Up

- **Layers:** clean background, prop at large scale, hand/character edge, light pool, dust.
- **Motion:** slow push-in, hand enters or withdraws, prop glints or shifts, light flickers.
- **Camera:** 2–4 s; hold long enough to read the clue.
- **Use:** betel quid, coin, key, doorway, footprint, letter, ring.

### 4.5 Reaction Close-Up

- **Layers:** character head/shoulders, soft background, foreground blur, atmosphere.
- **Motion:** eyes widen or narrow, brows move, breath catches, small head recoil, blink, swallow.
- **Camera:** subtle push-in; 2–3 s.
- **Use:** after a reveal, threat, insult, or emotional line.

### 4.6 Parallax Walk / Travel

- **Layers:** full six-layer stack, often as a long horizontal strip or looped corridor.
- **Motion:** 8-frame or 12-frame walk/run cycle; body bob; limb swing; cloth/feather lag; background layers scroll at different speeds; dust or rain kicked up.
- **Camera:** lateral truck with the character or locked-off with scrolling layers; 4–7 s.
- **Use:** journey, chase, escape, returning home.

### 4.7 Reveal / Turn

- **Layers:** foreground occluder (door, leaf, curtain, shoulder, cloud), reveal background, subject, light change.
- **Motion:** occluder moves or camera trucks past it; subject is revealed; a 4–8 frame hold lets the audience read; then a reaction cut.
- **Camera:** truck, tilt, or rack focus; 3–6 s.
- **Use:** ghost reveal, mirror reveal, villain entrance, hidden landscape.

### 4.8 Storm / Weather Shot

- **Layers:** storm sky, far landscape, mid location, playfield, foreground bending tree, rain sheets (2–3 depths), mist, lightning, puddle splashes.
- **Motion:** wind sway at 2–4°, leaves and debris fly across frame, rain falls at 3 speeds, lightning flickers for 2–4 frames, water surface ripples.
- **Camera:** slight handheld drift, slow push; 4–7 s.
- **Use:** disruption, climax, isolation.

### 4.9 Ghost / Supernatural Presence

- **Layers:** night background, mist, ghost figure (semi-transparent with soft edge), practical light, foreground occlusion, particles.
- **Motion:** ghost moves with a 1–2 frame delay; cloth/veil trails; light flickers; reflection or footprint appears; never use fast “jump” motion unless the story earns it.
- **Camera:** slow push, rack focus, or mirror insert; 3–6 s.
- **Use:** omen, mirror reveal, final farewell.

### 4.10 Emotional Reunion

- **Layers:** warm background, two or more characters, foreground framing, particles/light rays.
- **Motion:** run toward each other, arms/wings open, embrace, eyes close, tears, small bounce, secondary settle. Hold the embrace for 2–3 s with breath and light.
- **Camera:** wide two-shot → medium → close-up; slow push or gentle arc.
- **Use:** climax payoff, finale.

### 4.11 Montage / Song

- **Layers:** 3–7 quick shots, each with a simple action and a shared colour motif.
- **Motion:** match cuts on shape or motion (bird flying → leaf falling → cloth waving); rhythmic cuts on the beat; speed ramps.
- **Camera:** one clear move per shot; 1.5–4 s each.
- **Use:** training, journey, celebration, final song, rescue plan.

## 5. Animatic and Timing

### Shot rhythm targets

| Position | Cut rate | Median shot | Notes |
|---|---:|---:|---|
| First minute | 10–12 cuts/min | 3.5–4.5 s | Hook, title, first world image |
| Overall film | 8–10 cuts/min | 4.5 s | Vary between 2 s and 10 s |
| Dialogue scene | 8–12 cuts/min | 3–4 s | Cut on reactions, not only on speakers |
| Establishing / awe | 2–5 cuts/min | 6–10 s | Camera must move; add ambient life |
| Climax | 12–18 cuts/min | 2–3.5 s | Shorten as stakes rise; one longer breath before the turn |
| Finale / moral | 3–6 cuts/min | 5–10 s | Let the emotion land; CTA over a living final shot |

### Animatic requirements

1. Every shot in `templates/shot-list.csv` has an ID, duration, shot size, camera move, action, and audio cue.
2. Scratch narration is recorded (or TTS) at final speed; no guessing timings from a stopwatch.
3. Temp music and key SFX are in place; if the animatic is boring without final art, the edit is wrong.
4. Check the 14-second hook and the title at 12–15 s.
5. Check that every 90-second stretch passes the 90-second test from `references/02-narrative-engine.md`.
6. Lock the animatic before asset production. Changing story after animation starts is the most expensive mistake in the pipeline.

### Speed ramps and impact frames

Use them sparingly: a 2–3 frame freeze or 50% slow-motion on a leap, a splash, a reveal, or a drum hit. Add 2–3 hand-drawn impact/smear frames for a hero action. If every shot has a speed ramp, none of them feel special.

## 6. 2.5D Camera and Parallax

### Depth multipliers

For a camera truck of `D` pixels across the frame:

| Layer | Multiplier | Movement for D = 100 px |
|---|---:|---:|
| Sky / far | 0.02–0.04 | 2–4 px |
| Back | 0.06–0.08 | 6–8 px |
| Mid | 0.12–0.18 | 12–18 px |
| Playfield | 0.18–0.25 | 18–25 px |
| Foreground | 0.30–0.45 | 30–45 px |
| Atmosphere | 0.05–0.60 | Depends on element; rain near layer moves fastest |

- **Overscan:** scale backgrounds to 108–115% before camera moves so edges never show.
- **Easing:** use ease-in-out for pushes and pulls; use linear or gentle ease for drifting clouds/water. Avoid constant-velocity camera moves on emotional shots; they feel mechanical.
- **Parallax limit:** a 3–5% total frame travel is enough for most shots. Save larger moves for establishing shots and hero moments.
- **Focus:** add 2–4 px blur to far layers and 4–8 px to foreground framing when the camera is close to a character. Keep the eyes razor sharp.
- **Shadows:** attach contact shadows to the playfield, not the character, so they do not slide during camera moves. Add a soft cast shadow in the light direction.
- **Lighting overlays:** use `Screen`/`Add` for glows, `Multiply` for shadows, and 15–35% opacity for coloured atmosphere. Avoid flat global tint.

### Camera move recipes

| Move | Settings | Best for |
|---|---|---|
| Slow push | Scale 100% → 103–106%, ease-in-out, 4–6 s | Realization, intimacy, rising dread |
| Slow pull | Scale 108–112% → 100%, ease-in-out, 4–8 s | Loneliness, scale reveal, aftermath |
| Lateral truck | Move camera 3–5% of frame width, linear/ease, 4–7 s | Travel, unease, showing off a layered set |
| Tilt / crane | Move 5–10% vertically, ease-out, 3–5 s | Reveal, awe, hope |
| Drift | ±0.3% sinusoidal, 0.15–0.25 Hz | Unease, storm, “alive” hold |
| Rack focus | Blur A 8–12 px → 0, blur B 0 → 8–12 px, 0.8–1.5 s | Clue, foreground reveal, ghost |

## 7. Hero Shots: The Stun Budget

A 22-minute film needs **3–5 hero shots** that viewers remember and that thumbnails/Shorts can reuse. A hero shot gets 3–5× the normal animation time. Plan them in pre-production; do not hope they appear during compositing.

### Candidate hero shots

1. **The Storm Turns** — a 6–10 s transformation of the sky and landscape, with bending trees, flying leaves, rain sheets, and one tiny hero in the foreground.
2. **The Ghost in the Mirror / Water** — a reflection that reveals the ghost while the real character looks the wrong way; slow push, rack focus, breath on glass.
3. **The Rescue** — a physically complex action with 3–4 animated characters, props, water, and a strong silhouette (umbrella-boat, flood rescue, bridge crossing).
4. **The Flight / Journey Montage** — 5–8 quick shots with match cuts, speed ramps, and a musical lift.
5. **The Reunion** — a warm, quiet, full-performance embrace with real tears, breath, and light.
6. **The Village Reveal** — a sweeping aerial/parallax shot that establishes the whole world in one image.

### Hero-shot recipe

- Write the shot in the animatic with exact timing and music.
- Block the key poses on paper or rough thumbnails before rigging.
- Animate on ones for fast action, twos for slow action, and use holds with drift for awe.
- Add at least one bespoke FX layer (rain depth, water splash, light shaft, ghost dissolve).
- Give the shot a unique sound accent (music hit, foley detail, sudden quiet inside the bed).
- Flag it in the edit for thumbnail/Shorts extraction.

## 8. AI Video and Image Generation Guardrails

AI image tools are excellent for development, backgrounds, textures, and hero frames. AI video tools are useful for short ambient or effect shots. They are not yet reliable for 20 minutes of dialogue-driven character acting.

**Use AI images for:** concept art, colour keys, background plates, prop sheets, texture overlays, storyboard frames, thumbnail comps.
**Use AI video for:** 2–4 s atmospheric inserts (rain on a roof, lantern flame, water surface, mist, fireflies, smoke, crowd silhouettes) and hero-shot reference plates.
**Do not use AI video for:** dialogue lip-sync, complex hand acting, continuous character performances, or anything where a face changes shape across frames.

### Hybrid shot workflow

1. Lock character sheet and style contract.
2. Generate a clean background plate (no characters) at 16:9.
3. Generate/compose the character pose on a separate transparent layer; clean edges and colour-match.
4. Build the 2.5D scene and camera move.
5. Use AI video only for the atmosphere/FX layer or a hero reference, then composite it under/over the rig.
6. Check every frame for morphing, extra limbs, warped text, eye drift, and colour shift.
7. Re-rig or hand-fix anything that will be on screen for more than 2 seconds.

## 9. Tool-Agnostic Recipes

| Tool tier | Compositing / animation | Asset creation | Audio |
|---|---|---|---|
| **Indie / zero-budget** | CapCut or DaVinci Resolve (Fusion page), Krita/Inkscape layers, Blender 2D/2.5D | Krita, Inkscape, GIMP, AI image tool for development | Audacity/Reaper, free/commissioned music, TTS + human voice director |
| **Studio** | Adobe After Effects + Photoshop/Illustrator, DaVinci Resolve for grade/online | Illustrator, Photoshop, Blender for 3D props/2.5D sets | Pro Tools/Reaper, licensed library or original score |
| **Agentic / code-driven** | Remotion or HTML/CSS/Canvas with layered SVG/PNG assets, FFmpeg assembly | AI image generation + vector cleanup + Python compositing | TTS + generated music/SFX + FFmpeg loudness/QA |

### After Effects quick recipe

- Import layered PSD/AI/PNG background as composition with layer sizes.
- Put each depth layer in a precomp; add a camera or parent nulls with parallax multipliers.
- Character rig: parented shape/texture layers, Duik or native parenting, mesh warp for head turns, audio-driven mouth swaps.
- Add adjustment layers: `Curves` for lane grade, `Gaussian Blur` for depth, `Tint/Color Balance` for night, `Optical Flares`/soft glow for practicals, `Grain` at 2–4%.
- Export ProRes/DNxHD intermediate, then H.264 master for upload.

### DaVinci Resolve quick recipe

- Build the parallax stack in Fusion with `Transform` nodes and a `Camera`/merge chain; use depth multipliers on each layer.
- Use Fusion masks and `Duplicate` for mouth swaps; animate with splines.
- Grade in Color with lane-specific LUTs and shot matching; keep skin tones consistent between day and night.

### Blender quick recipe

- Use image planes at different Z depths with an orthographic camera; parent planes to an empty camera rig for parallax.
- Use Grease Pencil for hand-drawn FX and hero-shot smears; Eevee for fast renders.
- Render transparent character passes and composite in the editor for maximum control.

## 10. Animation QC Checklist

- [ ] Every shot has at least three motion levels running.
- [ ] No pose holds static for more than 2 s without camera/ambient motion.
- [ ] Character model, eye colour, costume, and props match the model sheet.
- [ ] No extra fingers, warped faces, floating feet, sliding contact shadows, or morphing limbs.
- [ ] Blink and breath cycles are present in dialogue and holds.
- [ ] Mouth shapes hit stressed syllables; no continuous flapping.
- [ ] Anticipation, overshoot, and settle exist on major actions.
- [ ] Secondary motion lags 2–6 frames behind the body.
- [ ] Cut rhythm is within 8–10 cuts/min overall and 10–12 in minute one.
- [ ] At least 3–5 hero shots are flagged and polished.
- [ ] AI-generated inserts are shorter than 4 s and show no morphing.
- [ ] Grayscale and mobile-size checks pass for every key frame.
