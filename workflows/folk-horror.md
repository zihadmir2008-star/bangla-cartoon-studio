# Workflow · Folk Horror

Use this recipe for a 15–22 minute Bengali rural folk-horror story with an indigo night palette, a local rule, a fair-play mystery, a sympathetic ghost, and a twist that turns dread into emotion. Default runtime: 16 minutes; default cut rhythm: 8–10 cuts/min; default narration density: 50–65 Bengali words/min.

## 0. Inputs

- Original haunting premise and emotional wound.
- Target runtime (15, 16, 18, or 20 minutes).
- Language: Bengali (standard, natural, light rural flavour).
- Tool tier: indie, studio, or agentic.
- Audience: teens/adults and brave families; suggestive dread, no gore.

## 1. Build the Story Bible

| Field | Guidance |
|---|---|
| Title | Time/place + eerie event; e.g. “মধ্যরাতের খেয়া” |
| Logline | 25 words max; ordinary protagonist + rule + breach + hidden need |
| Setting | One road, one bridge/ghat/house, one village; map it clearly |
| Rule sheet | One primary rule + two supporting rules; each has a surface and hidden meaning |
| Protagonist | Ordinary job, practical goal, family wound, rational skepticism |
| Witness / authority | Knows part of the truth; warns or withholds |
| Ghost | Human first, ghost second; a specific unfinished promise or task |
| Clue ledger | Six clues, each readable two ways; four must be explained by the reveal |
| POV flip | Threat frame → human detail → compassionate reframe |
| Clock | Storm, flood, birth, dawn, festival, or a deadline that forces action |
| Final echo | The opening rule repeated with new meaning |

### Beat template for 16 minutes

| Beat | Time | Target content |
|---|---|---|
| Cold open omen | 0:00–0:14 | Liminal place, a rule, a breach or warning, one sensory detail |
| Title card | 0:14–0:24 | Title over the omen location, animated; 6–10 s hold |
| Rule and world | 0:24–2:00 | One road, one bridge/ghat, one rule, one skeptic; daytime normal |
| Ordinary protagonist | 2:00–3:30 | Job, family wound, practical goal, deadline |
| Breach | 3:30–5:00 | A sympathetic reason to break the rule; first clue; witness panics |
| Clue trail and fear | 5:00–7:30 | Three clues, a witness story, a dream/omen, the ghost's human detail |
| Investigation and flashback | 7:30–10:00 | Mirror/flashback; the past mistake; the ghost's identity and need |
| Sympathetic reveal and race | 10:00–13:00 | The ghost is trying to finish a promise; clock tightens; hero chooses to help |
| Atonement and resolution | 13:00–15:10 | The task is completed; truth is told; the ghost is released; a name is honored |
| Poignant echo and CTA | 15:10–16:00 | Rule repeated with new meaning; final living image; “সমাপ্ত” + subscribe |

For 20 minutes, expand the world, clue trail, and flashback, not the number of jump scares.

## 2. Write the Script

- Budget 800–1,040 Bengali words for 16 minutes; 1,000–1,300 for 20 minutes. The pace is slower than fable: allow 2–4 s of pure sound/visual atmosphere between narration paragraphs.
- Use first-person or close-third narration for intimacy. Keep sentences short in suspense, longer in reflection.
- The ghost speaks in short, soft, human phrases. No villain monologue.
- Mark the script for `script_to_voice_cues.py`:

```markdown
## SCENE 04 — THE THIRD BELL
[NARRATOR] (low, measured) The rule was simple. When the third bell rings after midnight, row. Do not ask who is sitting behind you.
[SFX] single brass bell; water laps; oar creaks.
[GHOST] (soft, close, almost a whisper) শ্যামলদা, ঘাটটা আর কত দূর?
[PROTAGONIST] (startled, quiet) কে... কে ওখানে?
```

- Plant clues in dialogue, props, and sound; never hide a clue only in a line of narration.
- Keep geography clear: the audience should be able to draw the road, bridge, house, and river after one viewing.
- Read aloud with a timer; check 50–65 words/min plus atmospheric pauses.

## 3. Design Pass

1. **Style frames:** night bridge/ghat, daytime village, warm interior, ghost reveal, dawn resolution.
2. **Palette:** midnight navy, river blue, moon cream, lantern amber, pale cyan-white ghost, one ash-red accent.
3. **Character sheets:** protagonist, family member with secret, witness, ghost, 2–3 community voices.
4. **Ghost design:** human, tired, specific; white saree with one warm/red human detail; soft translucent edge; no gore.
5. **Environment kit:** bridge/ghat with lit/unlit/storm/flood/dawn variants; house interior; village path; river bank; school/hut.
6. **Clue props:** betel quid, coin, bell, mirror, lantern, bag, letter, footprint, photograph, key. Draw at high detail; plan close-ups.

## 4. Animatic Pass

- 120–160 shots for 16 minutes (about 8–9 cuts/min).
- First minute: 10–12 cuts; hook in 14 s; title at 14 s.
- Use longer holds (4–7 s) for atmosphere but keep camera drift, rain, lantern flicker, or mist alive.
- Cut to close-ups on clues; cut to reaction close-ups after each clue.
- Build the animatic with temp rain/ambience/music. If it is not tense with rough art, fix the edit before animation.

## 5. Asset and Audio Pass

- Build layered night backgrounds with 5+ layers; moon halo, mist, wet reflections, practical lantern pools.
- Rig the ghost with delayed motion and cloth trail; avoid fast jump-scare motion.
- Record/TTS voices: warm narrator, ordinary protagonist, dry witness, soft close ghost; light reverb on ghost only.
- Music: low drone, sparse flute/dotara, bowed metal, frame drum; ghost motif unresolved until the reveal.
- Ambience/foley: frogs, water, rain, thunder, wood creak, brass bell, lantern hiss, wet footsteps, oar, door.

## 6. Animation and Edit Pass

- Keep the night alive: rain in 2–3 depths, mist drift, lantern flicker, water shimmer, fireflies.
- Use slow push-ins, rack focus, mirror/water reflections, and foreground occlusion for reveals.
- Hero shots: ghost in mirror, storm crossing, lantern-lit rescue, final farewell.
- Mix: target −14 LUFS, −1.0 dBTP, LRA 5–7 LU; keep a continuous bed; use quiet pockets inside music, never dead air.
- End card: “সমাপ্ত” over the living final location, subscribe card, no tonal whiplash.

## 7. Packaging Pass

- Title: time/place + eerie event + rule/question + horror tag.
- Thumbnail: navy/amber, ghost/rule image, one glowing focal point, two-line Bengali hook, one red accent.
- Description: cold-open promise, raise stakes, “answer at the end”, engagement question, subscribe CTA, fictional disclaimer, AI disclosure, credits, hashtags.
- Chapters, SRT, 3 Shorts (cold open, clue sequence, final line), end screen with same-lane suggestion.
- Run the packaging gate in `references/08-youtube-packaging.md`.

## 8. Folk-Horror-Specific Checks

- [ ] The rule is stated clearly before it is broken.
- [ ] The breach is sympathetic, not stupid.
- [ ] Six clues are visible on first viewing; the reveal explains at least four.
- [ ] The ghost has a specific human need and a clear reason for every eerie action.
- [ ] The twist flips fear into compassion without contradicting earlier scenes.
- [ ] The clock is visible and tightens in the final act.
- [ ] No gore, no cruelty to children/animals, no sexual violence, no cheap final jump scare that erases the emotion.
- [ ] The final line reframes the opening rule.
- [ ] The ending image is quiet and lingering, with a living background.

## 9. Worked Mini Example

See [`examples/horror-mini-kit/`](../examples/horror-mini-kit/) for an original 16-minute folk-horror story, “মধ্যরাতের খেয়া” (The Midnight Ferry): story bible, 12-shot opening sequence, audio cue sheet, and metadata. Use it as a structural model, not a script to copy.
