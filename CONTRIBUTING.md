# Contributing to Bangla Cartoon Studio

Thanks for helping make this production system sharper. Contributions are welcome in five areas:

1. **Craft guides** — clearer workflows, new shot recipes, mix techniques, Bengali voice/diction notes.
2. **Examples** — original mini-kits for new stories, especially a proof-of-concept animatic.
3. **Tool adapters** — After Effects, DaVinci Resolve, Blender, CapCut, Remotion, or AI-tool recipes.
4. **Scripts** — bug fixes, tests, faster QA, new deterministic helpers.
5. **Translations / localization** — English–Bengali glossaries, caption style guides, other-language lane variants.

## Ground rules

- **Original work only.** Do not submit scripts, characters, names, art, thumbnails, logos, music, or voices copied from any channel, film, or creator. Do not add prompts that name living artists, studios, or franchises.
- **Evidence first.** If you add or change a numeric default, cite the measurement or mark it clearly as a studio target.
- **Keep the skill lean.** Put procedural essentials in `SKILL.md`; put depth in `references/`. Keep `SKILL.md` under 5,000 words.
- **Respect the lanes.** Fables stay family-safe; horror stays suggestive and resolves with emotional justice. No gore, no sexual violence, no cruelty normalized for laughs.
- **Bengali accuracy.** Have a native reader check any new Bengali script, title, thumbnail text, or caption.

## Development setup

```bash
git clone https://github.com/zihadmir2008-star/bangla-cartoon-studio.git
cd bangla-cartoon-studio
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r scripts/requirements.txt
python scripts/validate_skill.py
```

You also need `ffmpeg` and `ffprobe` on your PATH for the QA and contact-sheet scripts.

## Adding or changing a file

| Change | Update these too |
|---|---|
| New reference guide | `SKILL.md` reference map, `README.md` what's inside, `scripts/validate_skill.py` required files |
| New workflow lane | `SKILL.md` lane table, `scripts/estimate_runtime.py`, `scripts/new_project.py`, a worked example |
| New template | `templates/`, `scripts/new_project.py`, `scripts/validate_skill.py`, `docs/architecture.md` |
| New script | Docstring + `--help`, `README.md`, `SKILL.md` tooling, CI smoke test, `docs/architecture.md` |
| New example | `examples/<name>/` with README, story bible, script sample, shot list, cue sheet, metadata; add to `validate_skill.py` |

## Style

- Markdown: one sentence per line is welcome; use tables for checklists and specs.
- Scripts: Python 3.10+, standard library preferred, UTF-8 everywhere, no hard-coded Windows paths.
- CSV: exact headers from `templates/shot-list.csv` and `templates/audio-cue-sheet.csv`.
- YAML: 2-space indentation, valid `yaml.safe_load`, keep field names stable.
- Commits: imperative subject, e.g. `Add folk-horror clue ledger example`.

## Pull request checklist

- [ ] `python scripts/validate_skill.py` passes.
- [ ] `python -m py_compile scripts/*.py` passes.
- [ ] Smoke tests run: `estimate_runtime.py`, `script_to_voice_cues.py`, `new_project.py`.
- [ ] New Bengali text reviewed by a native reader.
- [ ] No copied reference material or named-artist prompts.
- [ ] `CHANGELOG.md` updated for user-visible changes.
- [ ] Links in Markdown resolve.

## Reporting issues

Open an issue with: what you tried, what happened, what you expected, and the relevant file or script output. For creative disagreements, bring the viewer's experience — what a viewer would feel at that timestamp — rather than taste alone.
