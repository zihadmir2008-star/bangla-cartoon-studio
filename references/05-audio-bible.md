# 05 · Audio Bible

Audio is half the film and, in this genre, the half that keeps viewers from leaving. The references are effectively **wall-to-wall**: narration, dialogue, ambience, foley, and music overlap from the first second to the last. Measurement found no silence of 0.8 s or longer at −38 dB in either film, loudness ranges of only 3.1–3.7 LU, and integrated loudness around −16.3 to −16.4 LUFS.

That proves the value of continuous sound. It also reveals the weakness: the reference mix is loud and flat, with true peaks touching 0 dBTP. This bible keeps the continuity and raises the craft: a living, layered mix with clear voices, real dynamics, and a safe master.

## 1. The Five-Layer Mix

| Layer | Job | Typical level | Notes |
|---|---|---:|---|
| 1. Narration / dialogue | Tell the story, carry emotion | −16 to −12 LUFS short-term when speaking | Always intelligible; the anchor of the mix |
| 2. Ambience | Place the scene and keep the bed alive | −30 to −22 LUFS | River, rain, insects, birds, wind, village hum, room tone |
| 3. Foley | Make actions physical | −24 to −14 LUFS, transient peaks higher | Footsteps, cloth, wood, pots, paper, bicycle, oars, doors |
| 4. Music | Emotional architecture and transitions | −26 to −18 LUFS under voice; −16 to −12 LUFS in montage | Duck 3–6 dB under dialogue with smooth 150–300 ms release |
| 5. Accents / FX | Punctuation and wonder | Peak −8 to −3 dBFS | Thunder, bell, drum hit, splash, reveal sting, ghost whisper, title hit |

**Rule:** every moment has at least three layers. A quiet dialogue scene still has room tone, distant river/insects, and a low music pad. A loud storm still has a clear voice on top.

## 2. Reference Measurements vs. Target

| Metric | Fable reference | Horror reference | Target for new films |
|---|---:|---:|---:|
| Integrated loudness | −16.4 LUFS | −16.3 LUFS | **−14.0 LUFS ± 0.7** |
| Loudness range (LRA) | 3.7 LU | 3.1 LU | **5–7 LU** |
| True peak | −0.2 dBTP | +0.1 dBTP | **≤ −1.0 dBTP** |
| 1-second RMS mean | −19.7 dBFS | −18.8 dBFS | −18 to −15 dBFS under voice |
| 1-second RMS stdev | 0.4 dB | 0.2 dB | 1.5–3.5 dB (more life) |
| Silence ≥0.8 s at −38 dB | 0 | 0 | **0** |
| Max dead-air gap | <0.8 s | <0.8 s | **≤ 1.2 s**, always with room tone/ambience |

**Why target −14 LUFS?** YouTube and most streaming platforms normalise playback toward approximately −14 LUFS. Mastering at −14 with a safe true peak avoids the platform turning a hot −16 master down while preserving its flat, clipped character. If a client asks to match the references exactly, deliver −16 LUFS as a separate master; keep −14 as the default.

## 3. Voice Direction

### Narrator

The narrator is the viewer's companion, not a newsreader.

- **Tone:** warm, intimate, slightly wry, confident. Think a village elder telling a story by a lantern, not a commercial announcer.
- **Pace:** fable 75–85 Bengali words/min; horror 50–65. Slow down 10–15% before a reveal or emotional line.
- **Dynamics:** conversational, with real lifts and drops. Do not read every sentence at the same energy.
- **Breath:** audible but clean; never mouth-noise heavy. Leave 250–500 ms between paragraphs for music/ambience to breathe.
- **POV:** in the fable, the narrator is an affectionate observer; in horror, a restrained witness who knows more than they say.

### Character voices

Cast for contrast, not realism. A single performer can play multiple roles if each has a distinct pitch, tempo, and mouth shape.

| Archetype | Pitch | Tempo | Texture | Verbal habit |
|---|---|---|---|---|
| Small hero | Mid-high | Quick, earnest | Bright, slightly breathless | Blurts questions; repeats a key phrase |
| Emotional partner (mother/father) | Warm mid | Measured | Soft, rounded | Short comforting sentences |
| Comic ally | High or nasal | Fast, elastic | Playful | Exaggerated boasts, sudden squeaks |
| Trickster / mid-villain | Mid, sliding | Leisurely | Smooth, smug | Honeyed words, little laughs |
| Main threat | Low | Slow | Gravel or silk | Short commands; never over-explains |
| Elder / witness | Low-mid | Slow | Dry, breathy | Pauses; speaks in proverbs or half-sentences |
| Child | High | Quick | Clear, bright | Simple words; questions |
| Ghost | Soft, close, mid-low | Very slow | Breathy, almost whispered, little vibrato | Short phrases; no monster growl; light room reverb |

### Ghost voice rules

- Record close-mic and soft, as if speaking from just behind the listener's shoulder.
- Use a gentle 0.6–1.2 s plate/hall reverb and a subtle high-shelf roll-off; no pitch-shifting down into a demon voice.
- Keep the ghost's lines short and human: a question, a name, a warning, a promise.
- In the reveal, let the ghost sound like a tired mother, not a villain. The emotion should come from the performance, not from effects.

### Bengali delivery notes

- Use natural contemporary standard Bangla. Avoid archaic literary forms unless a character is deliberately old-fashioned or comic.
- Keep regional flavour light: an occasional word or rhythm, not a phonetic caricature.
- Confirm pronunciation of every character and place name with a native speaker or a pronunciation glossary before recording. Record the glossary into the project folder.
- Avoid code-mixing unless it is characterful and consistent. Do not insert English words just to sound “modern”.
- Keep names distinct in sound. If two names are similar, add a title or relationship (মামা, খালা, ভাই) to disambiguate.
- Read the moral once, slowly, without triumphalism. Let it land, then pause before the CTA.

### Recording specs

- 48 kHz, 24-bit WAV, mono for individual voices, stereo room/ambience.
- Peak around −12 to −6 dBFS; average around −18 dBFS; noise floor below −60 dBFS.
- Record 10 s of room tone per session.
- Keep raw takes and a clean comp; label takes by script line/cue ID.
- For TTS: generate per line, keep consistent voice IDs, adjust rate/pitch per character, and never clone a real person's voice without written consent.

## 4. Music

### Role

Music is the emotional glue that makes limited animation feel cinematic. It should tell the viewer how to feel before the dialogue does, and it should never stop the bed.

### Original instrumentation palette

Use these as colours, not a mandatory ensemble. They evoke rural Bengal without sounding like a tourist postcard.

- **Fable:** bansuri/flute, harmonium, dotara, ektara, light tabla/dhol, pizzicato strings, glockenspiel/marimba, warm pads.
- **Folk horror:** low tanpura/drone, bowed strings, harmonium, sparse dotara, bamboo flute in a low register, frame drum, waterphone/bowed metal, breathy pads, distant choir textures.
- **Comedy/trickster:** bassoon or clarinet-like woodwind, plucked strings, tabla ticks, small percussion.
- **Ghost theme:** solo female voice (wordless) or low flute over a suspended string cluster; use sparingly.

### Theme architecture

Give the film 3–4 recurring motifs:

1. **Hero / home theme:** warm, simple, 4–8 bars; returns in the finale with fuller orchestration.
2. **Threat motif:** two-note ostinato or low pulse; speeds up as the escalation ladder rises.
3. **Ghost / mystery motif:** unresolved interval, breathy pad, bell or flute fragment; resolves only at the reveal.
4. **Moral / title motif:** the melody that plays under the title card and returns in the final 30 s.

### Structure and transitions

- Write in 20–40 s loops with intro, bed, lift, and button so the editor can cut on musical phrases.
- **Transition at every act break:** a 2–4 s swell, a dropped instrument, or a key change. Never let a cue end in silence; hand off to ambience.
- **Duck under voice:** −3 to −6 dB with 150–300 ms attack/release; do not pump.
- **Final song (fable):** 20–45 s, simple refrain that repeats the hero's sound motif; lyrics on screen optional, captions recommended.
- **Horror ending:** no triumphant fanfare; return to the opening motif, thinner and warmer, then let ambience carry the final line.

### Music sourcing

Commission an original score, license a library with clear YouTube rights, or generate with an AI music tool and disclose as required. Do not use copyrighted film/song melodies or “in the style of” prompts naming artists or films. Keep the license file in the project.

## 5. Ambience and Foley

### Ambience kit

| Setting | Day | Night | Weather / special |
|---|---|---|---|
| Mango grove | Birds, cicadas, leaf rustle, distant cowbell | Crickets, owl, soft wind, creaking branch | Storm wind, heavy rain, branch cracks |
| River ghat | Water lap, oars, distant ferry bell, kingfisher | Frogs, water lap, night insects, creaking wood | Flood rush, rain on water, thunder |
| Village path | Cycle bell, children, hens, radio from a house | Dogs, crickets, distant harmonium, wind | Rain on tin roof, puddles, mud squelch |
| Home interior | Stove crackle, pots, sweeping, sparrows outside | Lamp hiss, clock, rain on roof, quilt rustle | Leaking roof drips, wind through window |
| Bridge | River below, wind in reeds, timber creak | Frog chorus, water under planks, lantern swing | Storm surge, wood groan, chain rattle |
| Bamboo grove | Hollow knocks, leaves, myna calls | Creaks, fireflies’ silence, distant flute | Wind roar, snapping stalks |

### Foley priority list

Footsteps by surface (earth, grass, wood, mud, water), cloth movement, wings flapping, beak taps, tail swishes, door open/close, latch, pots, ladle, slate, paper, coin, bell, lantern handle, oar, rope, bicycle bell, van/rickshaw bell, splash, mud, leaves, branch snap, roof drip. Record or source clean, dry, close sounds; layer a low thump under heavy actions.

### Sound-first writing

Write sound cues into the script: the tap of a woodpecker, the third bell, the hiss of a lantern, the tear of cloth, the scrape of a pedal. A sound planted early becomes a motif that can carry emotion later without dialogue.

## 6. Mix Workflow

### Bus structure

```
VOICE bus (dialogue + narration)
  → EQ: high-pass 80 Hz, gentle 2–5 kHz presence, de-esser
  → Compressor: 2:1–3:1, slow attack, 3–5 dB gain reduction max
  → De-noise if needed; keep breaths natural

AMBIENCE bus
  → stereo width; high-pass 60 Hz; low-pass 12 kHz on distant beds
  → duck 2–4 dB under voice if masking occurs

FOLEY bus
  → transient shaping; light compression; pan to picture

MUSIC bus
  → sidechain/volume automation under voice; EQ notch 1–4 kHz if needed
  → keep low end mono below 120 Hz

FX bus
  → limit peaks; protect true peak

MASTER
  → gentle bus compression (1–2 dB), tonal balance, limiter ceiling −1.0 dBTP
  → target −14 LUFS integrated, LRA 5–7 LU
```

### Mix rules

1. **Dialogue first.** If a line is hard to understand on a phone speaker, fix the voice before adding music.
2. **Never let music and ambience fight the voice in 1–4 kHz.** Carve a gentle pocket with EQ or ducking.
3. **Keep a continuous bed.** When music ends, ambience rises by 1–2 dB within 300 ms. No accidental holes.
4. **Earn the loud moments.** If the storm is at −10 LUFS short-term, the quiet before it should be around −22 to −18, not −14.
5. **Check mono.** Sum to mono and confirm dialogue and key SFX survive.
6. **Check phone speaker.** Listen on a small speaker; if the ghost whisper or narration disappears, adjust.
7. **Protect true peak.** The references hit 0 dBTP; do not copy that. Ceiling at −1.0 dBTP.
8. **Fade the tail.** End on the final ambience/music tail with a 1–2 s fade, not an abrupt cut.

### Deliverables

- **Master:** stereo 48 kHz, 24-bit WAV or AAC 320 kbps, −14 LUFS integrated, ≤ −1.0 dBTP.
- **Stems:** voice, music, ambience, foley/FX (for re-edits, Shorts, dubs).
- **M&E mix:** music and effects without voice (for future dubbing).
- **Loudness report:** screenshot or JSON from `scripts/qa_video.py`.

## 7. Audio QC Checklist

- [ ] Integrated loudness −14.0 ± 0.7 LUFS (or client-specified target).
- [ ] True peak ≤ −1.0 dBTP; no clipping.
- [ ] LRA 5–7 LU; not flat like a commercial, not wildly dynamic.
- [ ] No dead air > 1.2 s; ambience bed present under every transition.
- [ ] Every line intelligible on phone speaker and in mono.
- [ ] Narrator and each character are distinguishable with eyes closed.
- [ ] Ghost voice is soft and human, not a monster growl.
- [ ] Every plant/payoff sound (tap, bell, coin, drum) is clearly audible.
- [ ] Music transitions at act breaks; no cue ends in accidental silence.
- [ ] Title hit, final moral, and CTA are balanced with the rest of the mix.
- [ ] Song lyrics (if any) are captioned.
- [ ] Audio ends with a clean tail; no abrupt cut or trailing noise.
