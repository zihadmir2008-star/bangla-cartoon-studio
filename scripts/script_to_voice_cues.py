#!/usr/bin/env python3
"""Convert a marked-up script.md into a timed audio cue sheet CSV.

Script format:
    ## SCENE 01 — TITLE
    [NARRATOR] (warm, low) Bengali text...
    [HERO] (determined) Dialogue line...
    [SFX] description of sound
    [MUSIC] (4s) description of cue

Usage:
    python scripts/script_to_voice_cues.py --script examples/fable-mini-kit/script.md --lane fable --out voice-cues.csv
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

LANE_WPM = {"fable": 80.0, "horror": 58.0}
COLUMNS = [
    "cue_id", "start_sec", "duration_sec", "type", "speaker", "text_or_action",
    "emotion", "voice_direction", "ambience", "music", "sfx", "loudness_note",
]
LINE_RE = re.compile(r"^\[(?P<speaker>[A-Z][A-Z0-9_ ]*)\]\s*(?:\((?P<direction>[^)]*)\))?\s*(?P<text>.*)$")
DURATION_RE = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*s\s*$", re.I)


def speech_duration(text: str, wpm: float) -> float:
    words = len(text.split())
    sentences = len(re.findall(r"[।?!.]+", text))
    commas = text.count(",") + text.count("،")
    base = words / (wpm / 60.0)
    return round(max(1.2, base + 0.35 * sentences + 0.15 * commas), 2)


def parse_script(path: Path, lane: str, wpm: float, start_offset: float, gap_speech: float, gap_sfx: float) -> tuple[list[dict], dict]:
    rows: list[dict] = []
    scene = "Opening"
    cursor = start_offset
    words = 0
    speech_cues = 0
    scene_count = 0
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("# "):
            continue
        if line.startswith("## "):
            scene = line[3:].strip()
            scene_count += 1
            continue
        if line.startswith("#"):
            continue
        m = LINE_RE.match(line)
        if not m:
            continue
        speaker = m.group("speaker").strip()
        direction = (m.group("direction") or "").strip()
        text = m.group("text").strip()
        if not text and speaker not in {"SFX", "MUSIC"}:
            continue
        if speaker == "SFX":
            dm = DURATION_RE.match(direction)
            duration = float(dm.group(1)) if dm else 2.0
            cue_type = "sfx"
        elif speaker == "MUSIC":
            dm = DURATION_RE.match(direction)
            duration = float(dm.group(1)) if dm else 3.0
            cue_type = "music"
        elif speaker == "NARRATOR":
            duration = speech_duration(text, wpm)
            cue_type = "narration"
            words += len(text.split())
            speech_cues += 1
        else:
            duration = speech_duration(text, wpm)
            cue_type = "dialogue"
            words += len(text.split())
            speech_cues += 1
        gap = gap_speech if cue_type in {"narration", "dialogue"} else gap_sfx
        cue_id = f"C{len(rows) + 1:03d}"
        row = {
            "cue_id": cue_id,
            "start_sec": round(cursor, 2),
            "duration_sec": round(duration, 2),
            "type": cue_type,
            "speaker": speaker if cue_type in {"narration", "dialogue"} else "",
            "text_or_action": text,
            "emotion": "",
            "voice_direction": direction,
            "ambience": "",
            "music": text if cue_type == "music" else "",
            "sfx": text if cue_type == "sfx" else "",
            "loudness_note": (
                "Voice anchor; music ducks 3-6 dB" if cue_type in {"narration", "dialogue"}
                else ("Peak -8 to -3 dBFS; keep bed continuous" if cue_type == "sfx" else "Duck under voice; hand off to ambience, no silence")
            ),
        }
        rows.append(row)
        cursor += duration + gap
    stats = {
        "scene": scene,
        "scene_count": scene_count,
        "words": words,
        "speech_cues": speech_cues,
        "total_cues": len(rows),
        "estimated_end_sec": round(cursor, 2),
    }
    return rows, stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Turn a marked-up script into a timed voice/audio cue sheet.")
    parser.add_argument("--script", required=True, help="Path to script.md")
    parser.add_argument("--lane", choices=["fable", "horror"], required=True)
    parser.add_argument("--out", required=True, help="Output CSV path")
    parser.add_argument("--wpm", type=float, default=None, help="Override words per minute (default: 80 fable / 58 horror)")
    parser.add_argument("--start", type=float, default=0.0, help="Start offset in seconds (default: 0)")
    parser.add_argument("--gap-speech", type=float, default=0.3, help="Pause after speech cues in seconds (default: 0.3)")
    parser.add_argument("--gap-sfx", type=float, default=0.1, help="Pause after SFX/music cues in seconds (default: 0.1)")
    args = parser.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    script_path = Path(args.script)
    if not script_path.is_file():
        print(f"ERROR: script not found: {script_path}")
        return 2
    wpm = args.wpm or LANE_WPM[args.lane]
    rows, stats = parse_script(script_path, args.lane, wpm, args.start, args.gap_speech, args.gap_sfx)
    if not rows:
        print("ERROR: no cues parsed. Check the [SPEAKER] (direction) text format.")
        return 2

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    end = stats["estimated_end_sec"]
    print(f"Parsed {stats['total_cues']} cues across {stats['scene_count']} scenes ({stats['words']} spoken words, {stats['speech_cues']} speech cues).")
    print(f"Estimated cue sheet length at {wpm:g} wpm: {int(end // 60):02d}:{end % 60:05.2f} ({end:.1f} s).")
    print(f"Wrote: {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
