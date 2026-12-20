# 06 · Production Pipeline

A 15–26 minute animated film is a small studio project, not a single prompt. The pipeline below is designed for a solo creator or small team using a hybrid of hand-crafted 2.5D animation and AI-assisted asset development. It keeps the reference channel's speed while adding gates that prevent the most expensive failures: a weak hook, character drift, a boring middle act, and a flat mix.

## 1. Operating Model

| Phase | Share of effort | Core question | Exit artifact |
|---|---:|---|---|
| 0. Intake | 2% | What exactly are we making, for whom, in which lane? | Project brief |
| 1. Story | 12% | Is the engine simple, emotional, and escalating? | Story bible |
| 2. Script | 8% | Does it read aloud and fit the runtime? | Script + voice cues |
| 3. Visual development | 12% | Does the film have an original, consistent look? | Style frame + model sheets + colour script |
| 4. Animatic | 8% | Does the edit work before we spend on art? | Locked animatic + shot list |
| 5. Asset production | 18% | Are all backgrounds, rigs, props, voices, music, and SFX ready? | Versioned asset library |
| 6. Animation & compositing | 22% | Is every shot alive, consistent, and polished? | Picture-locked scenes |
| 7. Edit & sound | 8% | Does it hold attention and sound like a film? | Picture lock + audio master |
| 8. QC | 4% | Does it pass the Stellar Scorecard? | QA report |
| 9. Packaging | 4% | Will the right viewer click and stay? | Metadata + thumbnails + Shorts |
| 10. Publish & learn | 2% | What will we improve next time? | Post-mortem |

These percentages are a guide. Story and animatic are non-negotiable; if they are weak, no amount of compositing polish will save the film.

### Minimum viable team

- **Showrunner / director:** owns story, tone, and final call.
- **Storyboard / animatic artist:** turns script into shots and timing.
- **Character / background artist:** model sheets, layered sets, props.
- **Animator / compositor:** rigs, animation, camera, lighting, FX.
- **Voice director / editor:** casting, Bengali delivery, music, SFX, mix.
- **Packaging designer:** thumbnail, title, metadata, end screen.

A solo creator can cover several roles, but should still produce the same artifacts. An agentic workflow can draft, scaffold, generate prompts, build contact sheets, and run QA; a human must approve story, cultural accuracy, final picture, and mix.

## 2. Phase Details

### Phase 0 — Intake

**Inputs:** idea or client brief, lane, runtime, audience, language, deadline, budget/tool tier.
**Actions:** choose Fable or Folk Horror; write the one-sentence engine; define the promise; select target runtime; list constraints; check originality.
**Output:** `templates/project-brief.md`.
**Gate:** lane, runtime, promise, and tool tier are explicit; the idea is not a copy of a reference.

### Phase 1 — Story

**Inputs:** project brief.
**Actions:** build the 8-beat or 9-beat spine; design three escalating trials; build the clue-payoff ledger; write the moral/twist; choose a working title; test the logline.
**Output:** `templates/story-bible.yaml`.
**Gate:** story gate in `references/02-narrative-engine.md` passes.

### Phase 2 — Script

**Inputs:** story bible.
**Actions:** write narration and dialogue in Bengali; mark speaker, emotion, and sound cues; read aloud; measure words/min; trim filler; verify clue visibility; check runtime against word budget; create voice cue sheet.
**Output:** `script.md`, `audio-cue-sheet.csv`.
**Gate:** read-aloud gate passes; runtime estimate is within ±10% of target; no line is unfilmable.

### Phase 3 — Visual Development

**Inputs:** story bible and script.
**Actions:** lock style contract; build palette and colour script per act; design leads, supporting cast, and ghost; create model sheets and scale line-up; build 3–5 key style frames (one per act); define environment kit and prop kit; test at thumbnail size.
**Output:** `character-bible.yaml`, model sheets, style frames, colour script, prop sheets.
**Gate:** every lead reads in silhouette and colour; style frames look like one film; no generic AI gloss; no copied character designs.

### Phase 4 — Animatic

**Inputs:** script, voice cues, style frames.
**Actions:** create `shot-list.csv`; record/TTS scratch voices; assemble rough boards with temp music and key SFX; time every shot; verify 14-second hook, title at 12–15 s, 8–10 cuts/min, median shot 4–5 s, no dead stretch; screen for a fresh viewer.
**Output:** locked animatic, final shot list.
**Gate:** a viewer can follow the story with sound off; the animatic is engaging with rough art; all timings are locked.

### Phase 5 — Asset Production

**Inputs:** locked animatic, model sheets, colour script.
**Actions:** produce layered backgrounds (5+ layers, 108–115% overscan); build character rigs; draw props; generate/record voices; compose/license music; build SFX/ambience library; prepare title/end cards; maintain naming and versioning.
**Output:** asset library under `assets/` with manifests.
**Gate:** every asset matches the model sheet/palette; layers and pivots are named; audio specs pass; no missing shot assets.

### Phase 6 — Animation & Compositing

**Inputs:** assets, animatic.
**Actions:** block key poses per shot; animate body, face, secondary motion; add camera moves and parallax; add atmosphere and FX; light and grade each shot; lip-sync dialogue; polish hero shots; render scene masters.
**Output:** picture-locked scenes.
**Gate:** animation QC checklist passes; no drift, morphing, static holds, or mismatched colour.

### Phase 7 — Edit & Sound

**Inputs:** scene masters, voice/music/SFX.
**Actions:** assemble full cut; trim for retention; add transitions; build the five-layer mix; automate music under voice; check loudness/true peak/dead air; add title, watermark, “সমাপ্ত”, subscribe end card; export stems and masters.
**Output:** picture lock, audio master, stems, caption file.
**Gate:** audio QC checklist passes; final watch-through has no technical or continuity errors.

### Phase 8 — QC

**Inputs:** final cut, metadata drafts.
**Actions:** run `scripts/qa_video.py`; build contact sheet; review 10-minute chunks; check story, art, animation, sound, edit, packaging; score the Stellar Scorecard; write a fix list with owners and priorities; re-run QA after fixes.
**Output:** `qc-report.md`, QA JSON, updated master.
**Gate:** score ≥ 80 and zero hard fails.

### Phase 9 — Packaging

**Inputs:** final cut, key art, title options.
**Actions:** write 5–8 title variants; design 3 thumbnails; test at 168×94 px; write description, tags, chapters, pinned comment, end screen, Shorts cutdowns; verify honest promise; check spelling of Bengali names.
**Output:** `youtube-metadata.md`, thumbnails, Shorts, SRT.
**Gate:** mobile thumbnail test passes; title and thumbnail match the film; metadata complete.

### Phase 10 — Publish & Learn

**Inputs:** final package.
**Actions:** schedule upload; add to playlist; pin comment; check 24-hour and 7-day metrics (CTR, 30-second retention, average view duration, top drop-off points); write a post-mortem with one improvement for the next film.
**Output:** post-mortem note in the project folder.
**Gate:** learnings are folded into the next project's brief.

## 3. Project Folder Structure

`scripts/new_project.py` creates this structure. Keep it consistent across films.

```
<project-slug>/
├── 00_admin/
│   ├── project-brief.md
│   ├── schedule.md
│   └── licenses/
├── 01_story/
│   ├── story-bible.yaml
│   ├── script.md
│   ├── clue-payoff-ledger.csv
│   └── pronunciation-glossary.md
├── 02_design/
│   ├── character-bible.yaml
│   ├── style-frame.png
│   ├── color-script.md
│   └── model-sheets/
├── 03_animatic/
│   ├── shot-list.csv
│   ├── animatic.mp4
│   └── boards/
├── 04_assets/
│   ├── backgrounds/
│   ├── characters/
│   ├── props/
│   ├── fx/
│   ├── fonts/
│   └── manifest.csv
├── 05_audio/
│   ├── voice/
│   ├── music/
│   ├── sfx/
│   ├── ambience/
│   ├── stems/
│   └── audio-cue-sheet.csv
├── 06_scenes/
├── 07_edit/
│   ├── cut_v01.mp4
│   ├── cut_v02.mp4
│   ├── final_master.mp4
│   └── captions_bn.srt
├── 08_packaging/
│   ├── thumbnails/
│   ├── youtube-metadata.md
│   └── shorts/
└── 09_qa/
    ├── qa_report.md
    ├── qa_report.json
    └── contact_sheet.jpg
```

## 4. Naming Conventions

| Type | Pattern | Example |
|---|---|---|
| Background PSD/layers | `BG_[LOCATION]_[TIME]_v##` | `BG_BRIDGE_NIGHT_v03` |
| Background layer | `BG_[LOC]_[TIME]_L#_[NAME]` | `BG_BRIDGE_NIGHT_L4_REEDS` |
| Character rig | `CH_[NAME]_RIG_v##` | `CH_TUNTUNI_RIG_v02` |
| Character part | `CH_[NAME]_[PART]_[VIEW]` | `CH_TUNTUNI_HEAD_3Q` |
| Prop | `PR_[NAME]_v##` | `PR_UMBRELLA_CLOSED_v01` |
| FX | `FX_[TYPE]_v##` | `FX_RAIN_NEAR_v01` |
| Shot | `SH_[SEQ]_[SHOT]_v##` | `SH_0405_v03` |
| Voice | `VO_[CHAR]_[CUE]_take##` | `VO_THUKU_C042_take02` |
| Music | `MUS_[THEME]_[MOOD]_v##` | `MUS_GHOST_REVEAL_v02` |
| Final | `[SLUG]_[LANE]_[RUNTIME]_master_v##` | `TUNTUNIR_CHHATA_FABLE_22m_master_v04` |

Rules: lowercase or uppercase consistently, no spaces, two-digit versions, never overwrite an approved asset. Keep a `manifest.csv` with owner, date, source/license, and approval status.

## 5. Tool Matrix

| Job | Free / indie | Professional | AI-accelerated |
|---|---|---|---|
| Story / script | This skill + any text editor | Writer's room, Final Draft | LLM for outlines and variants; human final pass |
| Character / set design | Krita, Inkscape, GIMP | Illustrator, Photoshop, Procreate | Image generation from model sheets and style contract |
| Animation / compositing | DaVinci Resolve, Blender, CapCut | After Effects, Toon Boom Harmony, Cavalry | AI video for ambient/hero inserts only |
| Voice | Audacity, free TTS | Pro Tools, Reaper, studio cast | TTS with locked voices and human direction |
| Music | Free library, BandLab | Composer, licensed library | AI music with license review |
| SFX | Freesound (check licenses), BBC library | Commercial library, foley studio | AI SFX for textures; always audition |
| QC | `scripts/qa_video.py`, ffmpeg | Broadcast QC tools | Vision model for contact-sheet review |
| Packaging | Canva, GIMP, Photopea | Photoshop, Illustrator | Image generation + manual typography |

## 6. AI-Assisted Shot Workflow

1. **Write the shot first.** Shot ID, duration, camera, action, audio cue.
2. **Lock references.** Character sheet, palette strip, style contract, location sheet.
3. **Generate backgrounds without characters.** Keep the playfield clean for compositing.
4. **Generate character poses on flat/transparent backgrounds.** Match eye colour, proportions, costume, and accent colour.
5. **Clean and cut layers.** Remove artifacts, redraw hands/eyes, vectorise edges, separate limbs/props.
6. **Composite in 2.5D.** Add parallax, shadows, lighting, FX, grain.
7. **Use AI video only for atmosphere or hero inserts.** Maximum 2–4 s per clip; check frame by frame.
8. **Record the source and license.** Note model/tool, prompt version, seed, and human edits in `manifest.csv`.

### What AI is good at vs. bad at

| Good | Bad |
|---|---|
| Background plates, foliage, textures, clouds | Consistent character acting across shots |
| Concept art and storyboard frames | Dialogue lip-sync |
| Prop variations and environment variants | Bengali text rendering |
| Short atmospheric loops (rain, mist, fireflies) | Complex hand/eye/finger details |
| Thumbnail composition ideas | Final typography (set type manually) |

## 7. Risk Register

| Risk | Early warning | Mitigation |
|---|---|---|
| Character drift | Eyes, beak, or costume change between shots | Model sheet lock; reference discipline; continuity check every shot |
| AI morphing | Face or limbs shift within a shot | Limit AI video to <4 s; use for FX only; hand-fix or re-rig |
| Weak middle | Animatic drags between 8 and 14 min | Escalation ladder; 90-second test; add a new tactic or clock |
| Uncleared assets | Music/art/font source unknown | License log; original or licensed assets only; no named-artist prompts |
| Loudness/clipping | True peak near 0 dBTP; flat RMS | Master to −14 LUFS, −1 dBTP, 5–7 LU range |
| Uncanny Bengali | TTS mispronounces names; unnatural phrasing | Pronunciation glossary; native speaker review; natural colloquial script |
| Schedule creep | Story changes after animation starts | Lock animatic; change control; park new ideas for the next film |
| Thumbnail underperformance | CTR below channel norm; unreadable on mobile | Three variants; 168×94 test; honest hook; iterate |
| Cultural insensitivity | Village life feels like mockery or fantasy | Research, sensitivity read, avoid stereotypes, show specific lived detail |
| Platform policy strike | Undisclosed synthetic media, reused content | Disclose AI as required; original script/assets; keep licenses and prompts |

## 8. Handoff Checklist

- [ ] Story bible, script, shot list, and audio cue sheet are in the project folder.
- [ ] Model sheets and colour script are approved.
- [ ] Every background has 5+ named layers and 108–115% overscan.
- [ ] Every rig has named pivots, mouth set, eye rig, and prop attach.
- [ ] Voice takes are 48 kHz/24-bit with room tone; pronunciation approved.
- [ ] Music and SFX licenses are logged.
- [ ] Animatic is locked; all departments work from the same version.
- [ ] Final master, stems, SRT, thumbnails, metadata, and QA report are delivered.
