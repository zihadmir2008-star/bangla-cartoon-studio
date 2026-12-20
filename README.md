# Bangla Cartoon Studio

![Bangla Cartoon Studio — a production system for long-form Bengali 2D animated stories](docs/assets/banner.svg)

**A production-grade skill for creating 15–30 minute Bengali 2D animated story videos that look art-directed, sound cinematic, and hold attention from the first second to the last.**

Built from a frame-level and audio-level deconstruction of two long-form references and a 32-video Bengali animation channel — then raised above the reference craft with stronger story architecture, character acting, hero shots, sound design, QA, and YouTube packaging.

[![License: MIT](https://img.shields.io/badge/license-MIT-2E7D4F.svg)](LICENSE)
[![Skill version](https://img.shields.io/badge/skill-v1.0.0-F4B942.svg)](CHANGELOG.md)
[![Validate](https://img.shields.io/badge/validate-passing-2E7D4F.svg)](.github/workflows/validate.yml)
[![Lanes](https://img.shields.io/badge/lanes-moral%20fable%20%7C%20folk%20horror-0E2461.svg)](#two-lanes-one-studio)

---

## Why this exists

The reference channel's breakout videos are not technically complex animation. They win because they are **engineered**:

- A cold open hooks the viewer in **14 seconds**; the title card lands at **14.0 s** in both references.
- The edit moves at roughly **9 visual changes per minute**, with a **4.5-second median shot**.
- Sound is **wall-to-wall** — no silence of 0.8 s or longer, integrated loudness around **−16.3 LUFS**.
- The two lanes are visually unmistakable: bright, green, tender **animal fables** and indigo, lantern-lit **folk horror**.
- Every story is a simple emotional engine with escalating trials, planted clues, a clever payoff, and a final line worth repeating.

Bangla Cartoon Studio turns those principles into a repeatable production system — and adds the craft the references leave on the table: real character acting, 3–5 hero shots per film, dynamic sound, coherent branding, captions, chapters, and a scorecard that blocks weak cuts.

> **Match the DNA. Exceed the craft.** No scripts, characters, art, thumbnails, or voices are copied. Every example here is original.

## The formula in 60 seconds

| Lever | Measured reference | Studio default |
|---|---|---|
| Cold open | 14 s before title | 10–14 s, start in trouble |
| Title card | Cuts in at 14.0 s | 12–15 s, hold 5–8 s |
| Runtime | 24:41 fable · 15:54 horror | Fable 20–26 min · Horror 15–22 min |
| Cutting rhythm | 9.3 / 8.6 cuts per min · 4.5 s median | 8–10 cuts/min · 4–5 s median |
| Narration | ~79 / ~51 Bengali words per min | Fable 75–85 · Horror 50–65 |
| Motion | 84% active samples · <0.5% near-static | Never freeze: camera + character + atmosphere |
| Audio | Wall-to-wall · −16.4 / −16.3 LUFS · LRA 3.1–3.7 | Wall-to-wall · −14 LUFS · LRA 5–7 · ≤ −1.0 dBTP |
| Look | Bright greens vs navy/amber | Bengali Storybook Cinema, two lane palettes |

Full data and methodology: [`docs/benchmark-data.md`](docs/benchmark-data.md) · [`references/01-reference-deconstruction.md`](references/01-reference-deconstruction.md)

![Benchmark dashboard comparing the reference films with the studio targets](docs/assets/benchmark-dashboard.svg)

## Two lanes, one studio

| | 🐦 Moral Animal Fable | 🕯️ Folk Horror |
|---|---|---|
| **Promise** | A tender, funny, clever story with a moral worth repeating | A creepy village mystery that resolves into a fair-play, emotional twist |
| **Engine** | Bond under threat → three-trial escalation → clever physical payoff | Local rule → sympathetic breach → clue trail → compassionate reveal |
| **Runtime** | 20–26 min | 15–22 min |
| **Look** | Warm daylight, mango greens, sky blue, mango gold | Midnight navy, river blue, amber lanterns, pale cyan ghost |
| **Thumbnail** | Bright poster: hero + threat + 2-line Bengali hook | Dark poster: ghost/clue + glowing focal point + 2-line hook |
| **Workflow** | [`workflows/moral-animal-fable.md`](workflows/moral-animal-fable.md) | [`workflows/folk-horror.md`](workflows/folk-horror.md) |
| **Worked example** | [`examples/fable-mini-kit/`](examples/fable-mini-kit/) — “টুনটুনির ছাতা” | [`examples/horror-mini-kit/`](examples/horror-mini-kit/) — “মধ্যরাতের খেয়া” |

## What's inside

```text
bangla-cartoon-studio/
├── SKILL.md                  # Entry point: routing, formula, 10-phase workflow, scorecard, guardrails
├── references/               # 9 deep guides: story, visual bible, animation, audio, pipeline, prompts, packaging, QA
├── workflows/                # End-to-end recipes for each lane
├── templates/                # Story bible, character bible, shot list, cue sheet, metadata, QC report
├── examples/                 # Two original worked mini-kits with Bengali scripts and 12-shot openings
├── scripts/                  # Validation, project scaffolding, runtime estimate, script-to-cues, video QA, contact sheets
└── docs/                     # Architecture, benchmark data, original SVG diagrams
```

### The ten-phase pipeline

`Intake → Story → Script → Visual Development → Animatic → Assets → Animation & Compositing → Edit & Sound → QC → Packaging & Learn`

Each phase has a concrete artifact and a gate. The animatic is locked before asset production. The Stellar Scorecard (100 points) blocks publishing below 80 or on any hard fail.

![The ten-phase Bangla Cartoon Studio pipeline](docs/assets/pipeline.svg)

### What makes it "stun" rather than merely match

- **Story engineering:** 8-beat fable and 9-beat horror spines, escalation ladders, fair-play clue ledgers, and a 90-second test for every stretch.
- **Character consistency system:** six locks — DNA card, model sheet, style contract, layer contract, reference discipline, continuity check.
- **Limited animation, unlimited life:** twelve motion rules, rig architecture, eleven shot recipes, 2.5D parallax math, and a 3–5 hero-shot budget per film.
- **Cinema-grade sound:** five-layer mix, Bengali voice direction, ghost-voice rules, motif architecture, loudness targets that improve on the flat reference mix.
- **AI with guardrails:** a copy-ready prompt library for images, video inserts, voices, music, thumbnails, and QA — with clear limits on AI video.
- **Packaging system:** honest title formulas, mobile-first thumbnail layouts, description/tags/chapters templates, Shorts cutdowns, and a launch/learning loop.

## Install as a skill

The repository root is the skill folder. Clone it directly into your skills directory.

```bash
# User-level install (WorkBuddy / agent skills directory)
git clone https://github.com/zihadmir2008-star/bangla-cartoon-studio.git \
  ~/.workbuddy/skills/bangla-cartoon-studio

# Project-level install
git clone https://github.com/zihadmir2008-star/bangla-cartoon-studio.git \
  .workbuddy/skills/bangla-cartoon-studio
```

Then ask your agent for something like:

> “Use Bangla Cartoon Studio to develop a 22-minute moral fable about a tiny tailor bird whose stitched leaf umbrellas save a flooded village. Give me the story bible, script, shot list, palette, and packaging.”

or

> “Audit this 16-minute Bengali folk-horror cut with the Stellar Scorecard and tell me the top fixes before I publish.”

## Quick start with the scripts

Requirements: Python 3.10+, `ffmpeg` and `ffprobe` on PATH, and the packages in [`scripts/requirements.txt`](scripts/requirements.txt).

```bash
pip install -r scripts/requirements.txt

# 1. Validate the skill repository
python scripts/validate_skill.py

# 2. Scaffold a new film
python scripts/new_project.py --lane fable \
  --title-bn "টুনটুনির ছাতা" --title-en "Tuntuni's Umbrella" \
  --runtime 22 --out ./films/tuntunir-chhata

# 3. Estimate runtime from a word count or marked-up script
python scripts/estimate_runtime.py --lane fable --words 1850
python scripts/estimate_runtime.py --lane horror --script examples/horror-mini-kit/script.md

# 4. Turn a marked-up script into a timed cue sheet
python scripts/script_to_voice_cues.py \
  --script examples/fable-mini-kit/script.md --lane fable --out voice-cues.csv

# 5. Audit a cut: specs, loudness, true peak, dead air, motion, shot rhythm
python scripts/qa_video.py --input cut_v1.mp4 --lane fable \
  --out qa_report.md --json qa_report.json --title-in 14

# 6. Build a timestamped contact sheet for visual review
python scripts/build_contact_sheet.py --input cut_v1.mp4 \
  --out contact_sheet.jpg --interval 30 --cols 5
```

The QA script prints PASS/WARN/FAIL per check. A `FAIL` exits non-zero, so it can run as a pre-publish gate in CI.

## Quality standard

Every film is scored out of 100 before publishing:

| Dimension | Points | Full marks |
|---|---:|---|
| Story & emotion | 25 | Hook in 14 s, escalating trials, fair clues, earned payoff, retellable ending |
| Art direction | 20 | Cohesive lane palette, layered Bengali settings, original iconic cast, no AI gloss |
| Animation & camera | 20 | Continuous life, weight and anticipation, parallax, 3–5 genuinely stunning hero shots |
| Sound & voice | 15 | Distinct cast, natural Bengali, rich ambience/foley, seamless score, clean loudness |
| Edit & retention | 10 | 8–10 cuts/min, no filler, strong act breaks, satisfying CTA |
| Packaging | 10 | Honest hook title, mobile-legible thumbnail, complete metadata, chapters, SRT |

**90–100 Stellar · 80–89 Broadcast-ready · 70–79 Needs revision · <70 or any hard fail: Hold.**

Full rubric, hard fails, and checklists: [`references/09-quality-gates.md`](references/09-quality-gates.md)

## Evidence and originality

- **Evidence:** both reference videos and all 32 channel uploads at snapshot were analyzed with `ffprobe`, EBU R128 loudness, silence detection, motion sampling, color/luma sampling, histogram-based shot detection, contact sheets, Bengali speech recognition, and thumbnail review. Numbers are reproducible with the commands in [`docs/benchmark-data.md`](docs/benchmark-data.md).
- **Originality:** the reference works are used for commentary and craft analysis only. No reference script, character, name, frame, thumbnail, logo, music, or voice is included. All example stories, scripts, prompts, palettes, and SVGs are original to this repository.
- **AI transparency:** the workflow encourages disclosure of synthetic media where required and forbids real-person voice cloning without consent.
- **Cultural respect:** Bengali village life is treated as a lived world, not a costume; horror aims for goosebumps, not gore or trauma.

## Contributing

Issues and pull requests are welcome: new lane recipes, tool adapters, proof-of-concept animatics, translations, or QA improvements. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and run `python scripts/validate_skill.py` before opening a PR.

## License

[MIT](LICENSE) © 2026 Jihad Mir. Use it, adapt it, and build your own original stories with it.
