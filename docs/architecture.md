# Architecture

Bangla Cartoon Studio is a single installable skill repository. The repository root *is* the skill folder: `SKILL.md` sits at the top level with its bundled `references/`, `workflows/`, `templates/`, `scripts/`, and `examples/`. Clone or copy the folder into a skills directory and the skill loader can read it directly.

## 1. Design Goals

1. **Evidence over folklore.** Every default number (14-second cold open, ~9 cuts/min, 4.5-second median shot, −14 LUFS target, palette direction) is traceable to measurements or explicitly marked as a studio target.
2. **Progressive disclosure.** `SKILL.md` stays under 5,000 words and routes to deeper references. An agent loads only the guide needed for the current phase.
3. **Production, not inspiration.** The repository ships filled templates, parseable scripts, two original worked examples, and helper scripts that run with standard Python and FFmpeg.
4. **Original by construction.** The analysis references published works for commentary; every example story, character, script line, prompt, and visual asset in the repo is original.
5. **Tool-agnostic.** The workflow works with After Effects, DaVinci Resolve, Blender, CapCut, or code-driven compositing. AI tools are optional accelerators with guardrails.
6. **Measurable quality.** A 100-point Stellar Scorecard, hard fails, and automated QA turn “make it good” into a pass/fail conversation.

## 2. Repository Map

```
bangla-cartoon-studio/
├── SKILL.md                     # Entry point: routing, formula, workflow, scorecard, guardrails
├── README.md                    # Public landing page
├── LICENSE                      # MIT
├── CONTRIBUTING.md              # How to improve the skill
├── CHANGELOG.md                 # Version history
├── .github/workflows/validate.yml
├── references/                  # Deep craft guides (load as needed)
│   ├── 01-reference-deconstruction.md
│   ├── 02-narrative-engine.md
│   ├── 03-visual-bible.md
│   ├── 04-animation-playbook.md
│   ├── 05-audio-bible.md
│   ├── 06-production-pipeline.md
│   ├── 07-prompt-library.md
│   ├── 08-youtube-packaging.md
│   └── 09-quality-gates.md
├── workflows/                   # End-to-end recipes per lane
│   ├── moral-animal-fable.md
│   └── folk-horror.md
├── templates/                   # Blank production artifacts
│   ├── project-brief.md
│   ├── story-bible.yaml
│   ├── character-bible.yaml
│   ├── clue-payoff-ledger.csv
│   ├── shot-list.csv
│   ├── audio-cue-sheet.csv
│   ├── youtube-metadata.md
│   └── qc-report.md
├── examples/                    # Original worked mini-kits
│   ├── fable-mini-kit/          # “টুনটুনির ছাতা” (22 min target)
│   └── horror-mini-kit/         # “মধ্যরাতের খেয়া” (16 min target)
├── scripts/                     # Deterministic helpers
│   ├── validate_skill.py
│   ├── new_project.py
│   ├── estimate_runtime.py
│   ├── script_to_voice_cues.py
│   ├── qa_video.py
│   ├── build_contact_sheet.py
│   └── requirements.txt
└── docs/
    ├── architecture.md
    ├── benchmark-data.md
    └── assets/                  # Original SVG banner, pipeline diagram, dashboard
```

## 3. Loading Map

| Task | Load first | Then |
|---|---|---|
| New film | `SKILL.md` → lane workflow | `02-narrative-engine.md`, `templates/story-bible.yaml` |
| Story room | `02-narrative-engine.md` | `examples/*/story-bible.yaml` |
| Design | `03-visual-bible.md` | `templates/character-bible.yaml`, `07-prompt-library.md` |
| Animation | `04-animation-playbook.md` | `03-visual-bible.md` for palette/layers |
| Sound | `05-audio-bible.md` | `09-quality-gates.md` for mix thresholds |
| AI asset generation | `07-prompt-library.md` | `03-visual-bible.md` style contract |
| Packaging | `08-youtube-packaging.md` | `templates/youtube-metadata.md` |
| Audit | `09-quality-gates.md` | `scripts/qa_video.py`, `scripts/build_contact_sheet.py` |
| Evidence / research | `01-reference-deconstruction.md` | `docs/benchmark-data.md` |

## 4. Data Flow

```
Idea / brief
   ↓  new_project.py
Project folder + story-bible.yaml + templates
   ↓  human/agent writing
script.md  ──script_to_voice_cues.py──▶  audio-cue-sheet.csv
   ↓  estimate_runtime.py
Runtime / shot / asset plan
   ↓  visual development
character-bible.yaml + model sheets + colour script
   ↓  animatic
shot-list.csv + locked timings
   ↓  production
assets + voices + music + SFX
   ↓  animation + edit + mix
final_master.mp4 + captions_bn.srt
   ↓  qa_video.py + build_contact_sheet.py + human review
qc-report.md + scorecard
   ↓  packaging
youtube-metadata.md + thumbnails + Shorts
   ↓
Publish + post-mortem
```

## 5. Script Responsibilities

| Script | Input | Output | Notes |
|---|---|---|---|
| `validate_skill.py` | Repository root | Pass/fail log | Checks required files, frontmatter, links, YAML/CSV structure, Python compilation, originality guard on examples |
| `new_project.py` | Lane, titles, runtime, output dir | Full project tree | Fills story bible meta and lane-specific beat timings; copies templates |
| `estimate_runtime.py` | Lane + word count or `script.md` | Runtime, shots, asset load | Uses 75–85 wpm (fable) and 50–65 wpm (horror) |
| `script_to_voice_cues.py` | Marked-up `script.md` | Timed `audio-cue-sheet.csv` | Parses `[SPEAKER] (direction) text`, `[SFX]`, `[MUSIC]`; estimates durations from words and punctuation |
| `qa_video.py` | Video file + lane | Markdown + JSON QA report | Measures specs, loudness, true peak, LRA, dead air, motion, proxy shot rhythm |
| `build_contact_sheet.py` | Video file | Timestamped JPG/PNG grid | Accurate select-based sampling at interval; max frames cap |

All scripts use UTF-8, accept Bengali arguments, and avoid platform-specific paths.

## 6. Why the Root Is the Skill

Some skill systems expect `skills/<skill-name>/SKILL.md`; others accept any folder with `SKILL.md`. Making the repository root the skill means:

- `git clone https://github.com/<user>/bangla-cartoon-studio` into a skills directory works with no nested path.
- GitHub renders `README.md` at the repo root while skill loaders read `SKILL.md`.
- Relative links inside `SKILL.md` and references resolve identically on disk and on GitHub.
- Packaging with a standard skill packager produces a single `bangla-cartoon-studio.zip` containing everything.

## 7. Extending the Skill

### Add a new lane (e.g., historical drama or comedy)

1. Copy `workflows/moral-animal-fable.md` to `workflows/<new-lane>.md`.
2. Add a lane modifier in `03-visual-bible.md` and a palette section.
3. Add defaults in `scripts/estimate_runtime.py` and `scripts/new_project.py`.
4. Create `examples/<lane>-mini-kit/` with a story bible, script sample, shot list, cue sheet, and metadata.
5. Add the lane to `SKILL.md`, `README.md`, and `validate_skill.py` required files.

### Add a new script

1. Place it in `scripts/` with a docstring and `--help`.
2. Use only standard library + `scripts/requirements.txt`.
3. Add it to `README.md`, `SKILL.md` tooling section, and the script table above.
4. Add a smoke test to `.github/workflows/validate.yml`.
5. Run `python scripts/validate_skill.py`.

### Add a language or locale

The story engine and animation system are language-agnostic; the Bengali-specific parts are delivery, naming, typography, and cultural research. To localize, copy the lane workflows, replace the language/cultural notes, and keep the same measurements and gates.

## 8. CI and Release Process

`.github/workflows/validate.yml` runs on push and pull request:

1. Install Python and `scripts/requirements.txt`.
2. Run `python scripts/validate_skill.py`.
3. Run `estimate_runtime.py`, `script_to_voice_cues.py`, and `new_project.py` smoke tests in a temporary directory.
4. Verify `qa_video.py --help` and `build_contact_sheet.py --help`.

Release steps:

1. Update `CHANGELOG.md`.
2. Run validation locally.
3. Tag the release (`v1.0.0`).
4. Push the tag and create a GitHub release with highlights.

## 9. Known Limits and Roadmap

- **No rendered sample film.** The repo ships two production kits, not a 20-minute rendered video. The next milestone is a 60–90 second proof-of-concept animatic that exercises the full pipeline.
- **Automated QA is proxy-based.** Cut rate and motion are heuristics; story, acting, cultural accuracy, and hard fails still need human review.
- **Prompt outputs vary by tool.** The prompt library encodes the style contract, but each image/video model needs calibration and continuity checks.
- **Bengali ASR is approximate.** Transcript-based analysis should be cross-checked with a native speaker before quoting names or lines.
- **Roadmap:** add a Remotion starter scene, a proof-of-concept animatic, an English localization workflow, and a thumbnail typography checklist with Bengali font guidance.
