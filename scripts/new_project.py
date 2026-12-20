#!/usr/bin/env python3
"""Scaffold a new Bangla Cartoon Studio film project.

Example:
    python scripts/new_project.py --lane fable --title-bn "টুনটুনির ছাতা" \
        --title-en "Tuntuni's Umbrella" --runtime 22 --out ./films/tuntunir-chhata
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    print("ERROR: PyYAML is required. Run: pip install -r scripts/requirements.txt")
    sys.exit(2)

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"

LANE_DEFAULTS = {
    "fable": {"runtime": 22, "lane_value": "fable", "label": "Moral Animal Fable"},
    "horror": {"runtime": 16, "lane_value": "folk_horror", "label": "Folk Horror"},
}

# Beat definitions: (name, start_sec, end_sec, purpose) at the default runtime.
BEATS = {
    "fable": [
        ("Cold Open", 0, 14, "Show the central vulnerability or mystery before the title."),
        ("Title Card", 14, 20, "Name the promise over living art."),
        ("Ordinary World and Bond", 20, 200, "Introduce the hero, skill, flaw, home, bond, and a seed of foreshadow."),
        ("Disruption", 200, 360, "Break the ordinary world with a concrete problem and a costly choice."),
        ("Escalation Ladder", 360, 900, "Three trials: new attacker/tactic, new counter-tactic, rising cost."),
        ("Dark Night", 900, 1020, "Lowest point; protector absent; quiet character beat."),
        ("Clever Turn", 1020, 1230, "Planted clues combine; hero acts; community/skill/object pay off."),
        ("Payoff, Moral, CTA", 1230, 1320, "Reunion, changed relationship, moral/song, natural CTA."),
    ],
    "horror": [
        ("Cold Open Omen", 0, 14, "Show the rule, the liminal place, and an eerie breach or warning."),
        ("Title Card", 14, 24, "Name the place/entity over the omen location."),
        ("Rule and World", 24, 120, "Teach one rule, one map-like space, one skeptic."),
        ("Ordinary Protagonist", 120, 210, "Give the hero a job, a deadline, and a family wound."),
        ("Breach", 210, 300, "A sympathetic reason to break the rule; first sensory clue."),
        ("Clue Trail and Fear", 300, 450, "Three two-way clues, a witness, a dream/omen, a human ghost detail."),
        ("Investigation and Flashback", 450, 600, "Reveal the past, the mistake, the ghost's identity and need."),
        ("Sympathetic Reveal and Race", 600, 780, "The ghost's true need; the clock tightens; hero chooses to help."),
        ("Atonement, Poignant Echo, CTA", 780, 960, "Task completed, truth told, rule reframed, living end card + CTA."),
    ],
}


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return re.sub(r"-{2,}", "-", text).strip("-") or "new-film"


def fmt_time(seconds: float) -> str:
    seconds = int(round(seconds))
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


def scaled_beats(lane: str, runtime_min: float) -> list[dict]:
    base_runtime = LANE_DEFAULTS[lane]["runtime"] * 60
    target = runtime_min * 60
    beats = []
    for idx, (name, start, end, purpose) in enumerate(BEATS[lane], start=1):
        if start < 20:
            s, e = start, min(end, 24 if lane == "horror" else 20)
        else:
            scale = (target - 20) / (base_runtime - 20)
            s = 20 + (start - 20) * scale
            e = 20 + (end - 20) * scale
        beats.append({"id": idx, "name": name, "start": fmt_time(s), "end": fmt_time(e), "purpose": purpose, "must_have": []})
    return beats


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold a new Bengali animated film project.")
    parser.add_argument("--lane", choices=["fable", "horror"], required=True)
    parser.add_argument("--title-bn", required=True, help="Bengali title")
    parser.add_argument("--title-en", required=True, help="English title / transliteration")
    parser.add_argument("--runtime", type=float, default=None, help="Target runtime in minutes (default: 22 fable / 16 horror)")
    parser.add_argument("--slug", default=None, help="Project folder slug (default: slugified English title)")
    parser.add_argument("--out", required=True, help="Output project directory")
    parser.add_argument("--force", action="store_true", help="Allow writing into a non-empty directory")
    args = parser.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    runtime = args.runtime or LANE_DEFAULTS[args.lane]["runtime"]
    if runtime < 5 or runtime > 45:
        print("ERROR: runtime must be between 5 and 45 minutes.")
        return 2

    out = Path(args.out).expanduser().resolve()
    if out.exists() and any(out.iterdir()) and not args.force:
        print(f"ERROR: output directory is not empty: {out}\nUse --force to scaffold into it anyway.")
        return 2
    out.mkdir(parents=True, exist_ok=True)

    slug = args.slug or slugify(args.title_en)
    lane_value = LANE_DEFAULTS[args.lane]["lane_value"]

    # Folder tree
    for rel in [
        "00_admin/licenses", "01_story", "02_design/model-sheets", "03_animatic/boards",
        "04_assets/backgrounds", "04_assets/characters", "04_assets/props", "04_assets/fx", "04_assets/fonts",
        "05_audio/voice", "05_audio/music", "05_audio/sfx", "05_audio/ambience", "05_audio/stems",
        "06_scenes", "07_edit", "08_packaging/thumbnails", "08_packaging/shorts", "09_qa",
    ]:
        (out / rel).mkdir(parents=True, exist_ok=True)
        if not any((out / rel).iterdir()):
            (out / rel / ".gitkeep").write_text("", encoding="utf-8")

    # Project brief
    brief = (TEMPLATES / "project-brief.md").read_text(encoding="utf-8")
    brief = brief.replace("[Film Title]", args.title_en).replace("___ min", f"{runtime:g} min")
    brief = re.sub(r"- \*\*Bengali title:\*\*", f"- **Bengali title:** {args.title_bn}", brief)
    brief = re.sub(r"- \*\*English title / transliteration:\*\*", f"- **English title / transliteration:** {args.title_en}", brief)
    brief = re.sub(r"- \*\*Lane:\*\* fable \| folk_horror", f"- **Lane:** {'fable' if args.lane == 'fable' else 'folk_horror'}", brief)
    write_text(out / "00_admin" / "project-brief.md", brief)

    # Story bible from template
    story = yaml.safe_load((TEMPLATES / "story-bible.yaml").read_text(encoding="utf-8"))
    story["meta"].update({
        "title_bn": args.title_bn,
        "title_en": args.title_en,
        "slug": slug,
        "lane": lane_value,
        "target_runtime_min": int(runtime) if float(runtime).is_integer() else runtime,
    })
    story["beats"] = scaled_beats(args.lane, runtime)
    header = (
        f"# Story Bible — {args.title_bn} ({args.title_en})\n"
        f"# Lane: {lane_value} | Target runtime: {runtime:g} min | Slug: {slug}\n"
        "# Fill every empty field before scripting. Lock exact timings in the animatic.\n\n"
    )
    write_text(out / "01_story" / "story-bible.yaml", header + yaml.safe_dump(story, allow_unicode=True, sort_keys=False, width=100))

    # Script skeleton
    scenes = [
        ("SCENE 01 — COLD OPEN", "Open on trouble. No title yet. 10–14 seconds."),
        ("SCENE 02 — TITLE CARD", "Title enters at ~14s and holds 5–8 seconds over living art."),
        ("SCENE 03 — ORDINARY WORLD", "Introduce the hero, bond, skill, flaw, and a planted clue."),
    ]
    script = (
        f"# {args.title_bn} — Script\n"
        f"# Format: [SPEAKER] (direction) text  |  [SFX] description  |  [MUSIC] description\n"
        f"# Lane: {lane_value} | Target: {runtime:g} min\n\n"
    )
    for title, note in scenes:
        script += f"## {title}\n# {note}\n[NARRATOR] (warm, measured) \n\n"
    write_text(out / "01_story" / "script.md", script)

    # Copy remaining templates
    for src, dst in [
        ("clue-payoff-ledger.csv", "01_story/clue-payoff-ledger.csv"),
        ("character-bible.yaml", "02_design/character-bible.yaml"),
        ("shot-list.csv", "03_animatic/shot-list.csv"),
        ("audio-cue-sheet.csv", "05_audio/audio-cue-sheet.csv"),
        ("youtube-metadata.md", "08_packaging/youtube-metadata.md"),
        ("qc-report.md", "09_qa/qc-report.md"),
    ]:
        content = (TEMPLATES / src).read_text(encoding="utf-8")
        content = content.replace("[Film Title]", args.title_en)
        write_text(out / dst, content)

    # Placeholder manifest
    manifest = out / "04_assets" / "manifest.csv"
    with manifest.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["asset_id", "type", "file", "version", "source_tool", "license", "prompt_or_notes", "owner", "approved", "date"])

    print(f"Created {LANE_DEFAULTS[args.lane]['label']} project: {out}")
    print(f"  Bengali title : {args.title_bn}")
    print(f"  English title : {args.title_en}")
    print(f"  Runtime target: {runtime:g} min")
    print(f"  Slug          : {slug}")
    print("\nNext steps:")
    print("  1. Fill 01_story/story-bible.yaml (engine, beats, clues, moral/twist, colour script).")
    print("  2. Write 01_story/script.md in the marked-up format, then run script_to_voice_cues.py.")
    print("  3. Complete 02_design/character-bible.yaml and approve model sheets before asset production.")
    print("  4. Build and lock 03_animatic/shot-list.csv before animating.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
