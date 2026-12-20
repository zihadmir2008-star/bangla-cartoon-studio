#!/usr/bin/env python3
"""Validate the Bangla Cartoon Studio skill and repository structure.

Usage:
    python scripts/validate_skill.py
    python scripts/validate_skill.py --root /path/to/bangla-cartoon-studio
"""

from __future__ import annotations

import argparse
import csv
import py_compile
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    print("ERROR: PyYAML is required. Run: pip install -r scripts/requirements.txt")
    sys.exit(2)


REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    ".gitignore",
    ".gitattributes",
    ".github/workflows/validate.yml",
    "references/01-reference-deconstruction.md",
    "references/02-narrative-engine.md",
    "references/03-visual-bible.md",
    "references/04-animation-playbook.md",
    "references/05-audio-bible.md",
    "references/06-production-pipeline.md",
    "references/07-prompt-library.md",
    "references/08-youtube-packaging.md",
    "references/09-quality-gates.md",
    "workflows/moral-animal-fable.md",
    "workflows/folk-horror.md",
    "templates/project-brief.md",
    "templates/story-bible.yaml",
    "templates/character-bible.yaml",
    "templates/shot-list.csv",
    "templates/audio-cue-sheet.csv",
    "templates/clue-payoff-ledger.csv",
    "templates/youtube-metadata.md",
    "templates/qc-report.md",
    "examples/fable-mini-kit/README.md",
    "examples/fable-mini-kit/story-bible.yaml",
    "examples/fable-mini-kit/script.md",
    "examples/fable-mini-kit/shot-list.csv",
    "examples/fable-mini-kit/audio-cue-sheet.csv",
    "examples/fable-mini-kit/youtube-metadata.md",
    "examples/horror-mini-kit/README.md",
    "examples/horror-mini-kit/story-bible.yaml",
    "examples/horror-mini-kit/script.md",
    "examples/horror-mini-kit/shot-list.csv",
    "examples/horror-mini-kit/audio-cue-sheet.csv",
    "examples/horror-mini-kit/youtube-metadata.md",
    "scripts/validate_skill.py",
    "scripts/new_project.py",
    "scripts/estimate_runtime.py",
    "scripts/script_to_voice_cues.py",
    "scripts/qa_video.py",
    "scripts/build_contact_sheet.py",
    "scripts/requirements.txt",
    "docs/benchmark-data.md",
    "docs/architecture.md",
    "docs/assets/banner.svg",
    "docs/assets/pipeline.svg",
    "docs/assets/benchmark-dashboard.svg",
]

SHOT_COLUMNS = [
    "shot_id", "sequence", "scene", "start_sec", "duration_sec", "shot_size",
    "camera_move", "characters", "action", "location", "layer_notes", "sfx",
    "music_cue", "transition", "status", "notes",
]

AUDIO_COLUMNS = [
    "cue_id", "start_sec", "duration_sec", "type", "speaker", "text_or_action",
    "emotion", "voice_direction", "ambience", "music", "sfx", "loudness_note",
]


class Validator:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.checks = 0

    def ok(self, condition: bool, message: str) -> bool:
        self.checks += 1
        if not condition:
            self.errors.append(message)
        return condition

    def warn(self, condition: bool, message: str) -> None:
        if not condition:
            self.warnings.append(message)

    def check_required_files(self) -> None:
        for rel in REQUIRED_FILES:
            self.ok((self.root / rel).is_file(), f"Missing required file: {rel}")

    def check_frontmatter(self) -> None:
        path = self.root / "SKILL.md"
        if not path.is_file():
            return
        text = path.read_text(encoding="utf-8")
        match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, flags=re.S)
        if not self.ok(match is not None, "SKILL.md must start with YAML frontmatter"):
            return
        meta = yaml.safe_load(match.group(1)) or {}
        self.ok(meta.get("name") == "bangla-cartoon-studio", "SKILL.md frontmatter name must be 'bangla-cartoon-studio'")
        self.ok(bool(meta.get("agent_created")) is True, "SKILL.md frontmatter must include agent_created: true")
        desc = str(meta.get("description") or "")
        self.ok(50 <= len(desc) <= 1100, f"SKILL.md description length should be 50-1100 chars (got {len(desc)})")
        for trigger in ("Bengali", "animated", "moral", "folk horror"):
            self.warn(trigger.lower() in desc.lower(), f"SKILL.md description missing trigger keyword: {trigger}")
        body = text[match.end():]
        words = len(re.findall(r"\S+", body))
        self.ok(500 <= words <= 5000, f"SKILL.md body should be 500-5000 words (got {words})")
        self.ok("[TODO" not in body, "SKILL.md still contains a TODO placeholder")
        print(f"  SKILL.md body words: {words}; description chars: {len(desc)}")

    def check_links(self) -> None:
        md_files = list(self.root.rglob("*.md"))
        link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
        for path in md_files:
            text = path.read_text(encoding="utf-8")
            for raw in link_re.findall(text):
                target = raw.strip().split()[0].strip("<>")
                if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target = target.split("#", 1)[0]
                if not target:
                    continue
                resolved = (path.parent / target).resolve()
                self.ok(
                    resolved.exists(),
                    f"Broken link in {path.relative_to(self.root)}: {raw}",
                )

    def check_yaml(self, rel: str, required_keys: list[str]) -> None:
        path = self.root / rel
        if not path.is_file():
            return
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            self.ok(False, f"Invalid YAML in {rel}: {exc}")
            return
        self.ok(isinstance(data, dict), f"YAML root must be a mapping: {rel}")
        if isinstance(data, dict):
            for key in required_keys:
                self.ok(key in data, f"Missing key '{key}' in {rel}")

    def check_csv(self, rel: str, expected_columns: list[str]) -> None:
        path = self.root / rel
        if not path.is_file():
            return
        with path.open(encoding="utf-8-sig", newline="") as fh:
            rows = list(csv.reader(fh))
        if not self.ok(bool(rows), f"CSV is empty: {rel}"):
            return
        self.ok(rows[0] == expected_columns, f"CSV columns mismatch in {rel}: {rows[0]}")
        for idx, row in enumerate(rows[1:], start=2):
            self.ok(len(row) == len(expected_columns), f"{rel} line {idx}: expected {len(expected_columns)} columns, got {len(row)}")
            if len(row) == len(expected_columns) and expected_columns[0] == "shot_id":
                try:
                    start = float(row[3])
                    dur = float(row[4])
                    self.ok(dur > 0, f"{rel} line {idx}: duration must be positive")
                    self.ok(start >= 0, f"{rel} line {idx}: start must be non-negative")
                except ValueError:
                    self.ok(False, f"{rel} line {idx}: start_sec/duration_sec must be numeric")
            if len(row) == len(expected_columns) and expected_columns[0] == "cue_id":
                try:
                    self.ok(float(row[1]) >= 0, f"{rel} line {idx}: start_sec must be non-negative")
                    self.ok(float(row[2]) > 0, f"{rel} line {idx}: duration_sec must be positive")
                except ValueError:
                    self.ok(False, f"{rel} line {idx}: start_sec/duration_sec must be numeric")

    def check_scripts(self) -> None:
        for path in sorted((self.root / "scripts").glob("*.py")):
            try:
                py_compile.compile(str(path), doraise=True)
            except py_compile.PyCompileError as exc:
                self.ok(False, f"Python compile error in {path.name}: {exc}")

    def check_originality(self) -> None:
        banned = ["Roza Moni", "LearnWithRozaMoni", "d9iIDyBMQIA", "pnkgtgEilWY"]
        for path in list((self.root / "examples").rglob("*")) + [self.root / "templates" / "story-bible.yaml"]:
            if path.is_file():
                text = path.read_text(encoding="utf-8")
                for term in banned:
                    self.ok(term.lower() not in text.lower(), f"Reference-specific term '{term}' found in {path.relative_to(self.root)}")

    def check_placeholders(self) -> None:
        for folder in ("references", "workflows"):
            for path in (self.root / folder).glob("*.md"):
                text = path.read_text(encoding="utf-8")
                self.ok("[TODO" not in text, f"TODO placeholder in {path.relative_to(self.root)}")
        skill = (self.root / "SKILL.md").read_text(encoding="utf-8") if (self.root / "SKILL.md").is_file() else ""
        self.ok("Structuring This Skill" not in skill, "SKILL.md still contains scaffold guidance")

    def run(self) -> int:
        print(f"Validating {self.root}")
        self.check_required_files()
        self.check_frontmatter()
        self.check_links()
        self.check_yaml("templates/story-bible.yaml", ["meta", "hook", "beats", "characters", "escalation_ladder", "rule_sheet", "clue_payoff_ledger", "color_script", "audio_plan", "packaging", "qa"])
        self.check_yaml("templates/character-bible.yaml", ["identity", "design", "model_sheet", "animation", "voice", "continuity"])
        for lane in ("fable", "horror"):
            rel = f"examples/{lane}-mini-kit/story-bible.yaml"
            self.check_yaml(rel, ["meta", "hook", "beats", "characters", "clue_payoff_ledger", "color_script", "audio_plan", "hero_shots", "packaging", "qa"])
            data = yaml.safe_load((self.root / rel).read_text(encoding="utf-8")) if (self.root / rel).is_file() else {}
            if isinstance(data, dict):
                meta = data.get("meta") or {}
                self.ok(meta.get("lane") == ("fable" if lane == "fable" else "folk_horror"), f"{rel}: lane mismatch")
                self.ok(bool(meta.get("title_bn")), f"{rel}: title_bn is empty")
                self.ok(bool(meta.get("logline")), f"{rel}: logline is empty")
                self.ok(len(data.get("beats") or []) >= 8, f"{rel}: expected at least 8 beats")
                self.ok(len(data.get("characters") or []) >= 4, f"{rel}: expected at least 4 characters")
                self.ok(len(data.get("clue_payoff_ledger") or []) >= 6, f"{rel}: expected at least 6 clues")
                self.ok(len(data.get("hero_shots") or []) >= 3, f"{rel}: expected at least 3 hero shots")
        self.check_csv("templates/shot-list.csv", SHOT_COLUMNS)
        self.check_csv("templates/audio-cue-sheet.csv", AUDIO_COLUMNS)
        self.check_csv("templates/clue-payoff-ledger.csv", ["clue_id", "clue_or_plant", "planted_at", "setup_as", "payoff", "paid_at", "visible_on_first_viewing", "status"])
        for lane in ("fable", "horror"):
            self.check_csv(f"examples/{lane}-mini-kit/shot-list.csv", SHOT_COLUMNS)
            self.check_csv(f"examples/{lane}-mini-kit/audio-cue-sheet.csv", AUDIO_COLUMNS)
        self.check_scripts()
        self.check_originality()
        self.check_placeholders()

        print(f"Checks run: {self.checks}")
        if self.warnings:
            print("Warnings:")
            for w in self.warnings:
                print(f"  - {w}")
        if self.errors:
            print(f"FAILED with {len(self.errors)} error(s):")
            for e in self.errors:
                print(f"  - {e}")
            return 1
        print("PASS: skill and repository structure are valid.")
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the Bangla Cartoon Studio skill repository.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent), help="Path to the skill root (default: parent of scripts/)")
    args = parser.parse_args()
    return Validator(Path(args.root).resolve()).run()


if __name__ == "__main__":
    sys.exit(main())
