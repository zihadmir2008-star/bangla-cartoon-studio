---
name: bangla-cartoon-studio
description: Production system for creating long-form Bengali 2D animated story videos in two proven lanes - moral animal fables and rural folk horror - from premise and script through art direction, limited animation, cinematic sound, QA, and YouTube packaging. Use when planning, scripting, storyboarding, generating, animating, editing, packaging, or auditing a Bengali animated story, a 15-30 minute YouTube animation, a moral cartoon, or a Bangla bhuter golpo.
agent_created: true
---

# Bangla Cartoon Studio

Build 15–30 minute Bengali 2D animated story films that feel like a complete evening's entertainment: a cold open that hooks in 14 seconds, a story that keeps escalating, a visual world that looks deliberately art-directed, sound that never lets the room go quiet, and packaging that earns the click without lying.

The system is reverse-engineered from a 32-video Bengali animation channel and two long-form references: a 24:41 moral animal fable and a 15:54 folk-horror story. It keeps the narrative and production DNA that works, then raises the craft ceiling so the result can genuinely stun viewers.

## The Operating Principle

**Match the DNA. Exceed the craft.**

- **Keep:** the 14-second cold open, the title card at ~14s, ~9 cuts per minute, a 4.5-second median shot, a continuous sound bed, bright storybook fables, indigo folk horror, emotional mother-child stakes, fair-play twists, and poster-grade thumbnails.
- **Exceed:** limited stiff poses, repeated assets, flat loudness, generic voices, weak end screens, and branding that does not match the content.
- **Never copy:** scripts, characters, names, artwork, thumbnails, logos, music, or voices from a reference channel. Extract principles, then build an original film.

## Route by Request

| Request | Action |
|---|---|
| Create a new film from an idea | Follow the ten-phase workflow below; load `workflows/moral-animal-fable.md` or `workflows/folk-horror.md`; scaffold with `scripts/new_project.py`. |
| Write or fix a story/script | Read `references/02-narrative-engine.md`; fill `templates/story-bible.yaml`; run the script gate. |
| Design characters, sets, or color | Read `references/03-visual-bible.md`; complete `templates/character-bible.yaml`; generate model sheets before any shot. |
| Animate, rig, or composite | Read `references/04-animation-playbook.md`; build an animatic first; enforce the motion hierarchy and cut rhythm. |
| Voice, music, SFX, or mix | Read `references/05-audio-bible.md`; build the five-layer mix; measure with `scripts/qa_video.py`. |
| Generate assets with AI tools | Read `references/07-prompt-library.md`; lock a style contract and character sheets; treat AI video as a hero-shot/FX tool, not a dialogue engine. |
| Package for YouTube | Read `references/08-youtube-packaging.md`; fill `templates/youtube-metadata.md`; produce three thumbnail variants. |
| Audit an existing video | Read `references/09-quality-gates.md`; run `scripts/qa_video.py` and `scripts/build_contact_sheet.py`; score with the Stellar Scorecard. |
| Understand the evidence | Read `references/01-reference-deconstruction.md` and `docs/benchmark-data.md`. |

## The Signature Formula

These numbers come from frame-level and audio-level measurement of the two references. Treat them as defaults, not superstitions.

| Element | Reference finding | Default for new films |
|---|---|---|
| Cold open | Story hook plays before the title in both references | 10–14 seconds, no logo sting, start in the middle of trouble |
| Title card | Cuts in at 14.0s in both references | Enter at 12–15s, hold 5–8s with living background |
| Total runtime | 24:41 fable, 15:54 horror; channel long-form average 22.1 min | Fable 20–26 min; horror 15–22 min |
| Cutting rhythm | 9.3 and 8.6 cuts/min; median shot 4.5s; first minute 10–12 cuts/min | 8–10 cuts/min; median shot 4–5s; first minute 10–12 cuts/min |
| Narration density | ~79 Bengali words/min (fable), ~51 (horror) | Fable 75–85; horror 50–65; let pictures and sound breathe |
| Motion | 84% of sampled frames active; near-static under 0.5% | Never freeze: camera drift + ambient motion + character life on every shot |
| Audio | Wall-to-wall; −16.4/−16.3 LUFS; LRA 3.1–3.7 LU; true peak ≈0 dBTP | Wall-to-wall, but target −14 LUFS, LRA 5–7 LU, true peak ≤ −1.0 dBTP |
| Fable palette | Mean luma 178/255, saturation 46.6%; lush greens and sky blue | Warm daylight storybook; storm chapters shift to slate-indigo |
| Horror palette | Mean luma 127/255, saturation 52.2%; navy-dominant | Midnight navy + amber lantern pools + warm interiors + cyan-white ghost |
| On-screen text | One title card, small corner watermark, “সমাপ্ত” end card, subscribe card | Same restraint; add optional clean SRT captions |

## Two Lanes, One Studio

| | Fable Lane | Folk-Horror Lane |
|---|---|---|
| Promise | A tender, funny, clever story that ends with a moral worth repeating | A creepy village mystery that resolves into an emotional, fair-play twist |
| Protagonist | Small, kind, underestimated animal or child | Ordinary rural adult with a family wound |
| Engine | Bond under threat + escalating predators/obstacles + clever payoffs | A local rule + a breach + clue trail + sympathetic ghost |
| Tone | Warm, comic, adventurous; peril is real but never graphic | Dread, rain, night, lantern light; scary imagery is suggestive, not gory |
| Structure | 8-beat spine, three-attempt escalation, final song/moral | 9-beat spine, fair-play clues, reveal, race, poignant echo |
| Runtime | 20–26 min | 15–22 min |
| Thumbnail | Bright poster, hero + threat, 2-line Bengali hook | Dark poster, glowing eyes/ghost + 2-line Bengali hook |

Load the matching workflow for beat timings, scene recipes, and checklists.

## Ten-Phase Production Workflow

Run the phases in order. Do not skip the animatic or the gates. Each phase ends with a concrete artifact.

| Phase | Do | Produce | Gate |
|---|---|---|---|
| 0. Intake | Choose lane, runtime, audience, language register, tool tier, and deadline | `templates/project-brief.md` | One-sentence promise and lane chosen |
| 1. Story | Build the 8/9-beat spine, escalation ladder, clue-payoff ledger, moral/twist, title | `templates/story-bible.yaml` | Story gate: hook, stakes, escalation, payoff, originality |
| 2. Script | Write narration/dialogue in Bengali with sound-first verbs and clear character names; budget words by lane | `script.md` + voice cue sheet | Read-aloud gate: rhythm, clarity, no filler, runtime estimate |
| 3. Visual development | Lock style contract, palette, color script, character sheets, environment kit | `character-bible.yaml`, model sheets, style frame | Every lead is recognizable in silhouette and color |
| 4. Animatic | Build shot list, rough boards, scratch voices, temp music, exact timings | `shot-list.csv`, animatic cut | 14s hook, title at ~14s, 8–10 cuts/min, no dead stretch |
| 5. Asset production | Create/clean layered backgrounds, rigs, props, voice takes, music, SFX | Versioned asset library | Naming, layers, pivots, palette, and audio specs pass |
| 6. Animation & compositing | Animate to the animatic; add camera moves, parallax, FX, lighting, lip-sync | Picture-locked scenes | Motion hierarchy present in every shot; no drift or morphing |
| 7. Edit & sound | Cut for retention; build the five-layer mix; add music transitions and CTA | Picture lock + audio master | Loudness, true peak, dead air, intelligibility pass |
| 8. QC | Run automated QA, contact-sheet review, full watch-through, scorecard | `qc-report.md` | Stellar Scorecard ≥ 80; zero hard fails |
| 9. Packaging | Title variants, three thumbnails, description, tags, chapters, end screen, Shorts | `youtube-metadata.md` + assets | Mobile thumbnail test; metadata honest and complete |
| 10. Publish & learn | Upload, schedule, pin comment, read 24h/7d retention, iterate | Post-mortem note | Next film improves one measured weakness |

Detailed inputs, outputs, and failure modes: `references/06-production-pipeline.md`.

## Asset Consistency System

Character drift is the fastest way to look amateur. Enforce all six locks before animation:

1. **Character DNA Card** — name, role, silhouette, proportions, eye shape, palette with hex codes, costume, props, 3 signature expressions, 2 signature gestures.
2. **Model Sheet** — front, 3/4, side, back, six expressions, four poses, mouth chart, scale line-up. Approve it before generating any shot.
3. **Style Contract** — one reusable paragraph describing line, shape, shading, texture, camera, and palette. Paste it into every image prompt.
4. **Layer Contract** — every background has at least five layers: sky/far, back, mid, playfield, foreground; every character has separate body, head, eyes, brows, mouth, limbs, and props.
5. **Reference Discipline** — keep a locked character sheet and palette strip in the generation tool; use image-to-image/reference features; use seeds for backgrounds, not as a substitute for a model sheet.
6. **Continuity Check** — compare every new shot against the model sheet at thumbnail size and full size; reject color shift, proportion drift, missing props, wrong eye color, or changed costume.

## The Stellar Scorecard

Score each film out of 100 before publishing. Full anchors and hard fails live in `references/09-quality-gates.md`.

| Dimension | Points | What earns full marks |
|---|---:|---|
| Story & emotion | 25 | Hook in 14s, clear want, escalating stakes, fair clues, earned payoff, memorable moral/twist |
| Art direction | 20 | Cohesive palette, layered Bengali settings, expressive original characters, no generic AI gloss |
| Animation & camera | 20 | Continuous life, weight and anticipation, parallax, purposeful cuts, 3–5 genuinely stunning hero shots |
| Sound & voice | 15 | Distinct voices, natural Bengali, rich ambience/foley, seamless score, clean loudness |
| Edit & retention | 10 | No dead air, rhythmic shot lengths, strong act breaks, satisfying ending and CTA |
| Packaging | 10 | Honest hook title, mobile-legible thumbnail, complete description/tags/chapters |

- **90–100: Stellar** — publish and promote.
- **80–89: Broadcast-ready** — publish after fixing listed polish items.
- **70–79: Needs revision** — do not publish; fix the lowest two dimensions.
- **Below 70 or any hard fail: Hold** — rebuild before publishing.

## Tooling

Scripts use Python 3.10+, `ffmpeg`/`ffprobe`, and the packages in `scripts/requirements.txt`.

```bash
# 1. Validate the skill and repository structure
python scripts/validate_skill.py

# 2. Scaffold a new film project from the lane templates
python scripts/new_project.py --lane fable --title-bn "টুনটুনির ছাতা" --title-en "Tuntuni's Umbrella" --runtime 22 --out ./films/tuntunir-chhata

# 3. Estimate runtime, shot count, and asset load from a story bible or word count
python scripts/estimate_runtime.py --lane fable --words 1850

# 4. Turn a marked-up script into timed voice cues
python scripts/script_to_voice_cues.py --script examples/fable-mini-kit/script.md --lane fable --out ./voice-cues.csv

# 5. Audit a cut or a reference file
python scripts/qa_video.py --input ./cut_v1.mp4 --lane fable --out ./qa_report.md --json ./qa_report.json

# 6. Build a timestamped contact sheet for visual review
python scripts/build_contact_sheet.py --input ./cut_v1.mp4 --out ./contact_sheet.jpg --interval 30 --cols 5
```

## Production Guardrails

- **Originality and copyright:** Use references for analysis only. Do not reproduce their scripts, characters, names, art, thumbnails, logos, music, or voice clones. Do not prompt for named artists, studios, or franchises. Write original stories and commission or generate original assets.
- **Cultural respect:** Bengali village life is a world, not a costume. Avoid caricature, caste/religious stereotyping, and poverty porn. Use natural, contemporary standard Bangla with light regional flavor where appropriate; keep names and spellings consistent across script, captions, and metadata.
- **Horror ethics:** Aim for goosebumps, not trauma. No gore, cruelty to children or animals, sexual violence, or jump-scare audio spikes. Keep peril suggestive and resolve with emotional justice.
- **AI transparency:** Follow YouTube's current synthetic-media disclosure rules. Disclose realistic synthetic voices or AI-generated scenes where required. Never clone a real person's voice without consent.
- **Packaging honesty:** The thumbnail and title must promise exactly what the film delivers. No fake deaths, fake endings, or misleading “2027” claims beyond normal genre tagging.
- **Audio health:** Protect viewers' ears. Keep true peak ≤ −1.0 dBTP even though the references peak near 0 dBTP; avoid long passages above −12 LUFS short-term.

## Reference Map

| File | Use it for |
|---|---|
| `references/01-reference-deconstruction.md` | Evidence, story beats, channel portfolio, what to keep and what to improve |
| `references/02-narrative-engine.md` | Beat sheets, escalation, clue-payoff design, dialogue, titles |
| `references/03-visual-bible.md` | Palettes, character design, Bengali environment kit, composition, typography |
| `references/04-animation-playbook.md` | Rigging, motion rules, shot recipes, 2.5D camera, hero shots |
| `references/05-audio-bible.md` | Voice direction, Bengali delivery, music, SFX, mix specs |
| `references/06-production-pipeline.md` | Phase details, folder structure, naming, tools, risk register |
| `references/07-prompt-library.md` | Copy-ready prompts for images, video, voice, music, thumbnails, QA |
| `references/08-youtube-packaging.md` | Titles, thumbnails, descriptions, tags, chapters, Shorts, channel strategy |
| `references/09-quality-gates.md` | Checklists, hard fails, Stellar Scorecard, QA report |
| `workflows/moral-animal-fable.md` | End-to-end recipe for the fable lane |
| `workflows/folk-horror.md` | End-to-end recipe for the folk-horror lane |
| `examples/fable-mini-kit/` | Worked original fable: “টুনটুনির ছাতা” |
| `examples/horror-mini-kit/` | Worked original horror: “মধ্যরাতের খেয়া” |
| `docs/benchmark-data.md` | Measured data tables and methodology behind the defaults |
| `docs/architecture.md` | How the skill is organized and how to extend it |

## Final Response Contract

When delivering a film plan or cut, report: lane and runtime target, logline, beat timings, shot count, word budget, palette direction, audio target, Stellar Scorecard, hard fails (if any), and the next concrete action. When delivering a finished film package, include the video path, thumbnail paths, metadata file, QA report, and caption file.
