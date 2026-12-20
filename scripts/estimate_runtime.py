#!/usr/bin/env python3
"""Estimate runtime, shot count, and asset load from a word count or marked-up script.

Examples:
    python scripts/estimate_runtime.py --lane fable --words 1850
    python scripts/estimate_runtime.py --lane horror --script examples/horror-mini-kit/script.md
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

WPM = {"fable": (75, 85), "horror": (50, 65)}
DEFAULT_RUNTIME = {"fable": 22, "horror": 16}
CUT_RATE = (8.0, 10.0)
LINE_RE = re.compile(r"^\[(?P<speaker>[A-Z][A-Z0-9_ ]*)\]\s*(?:\((?P<direction>[^)]*)\))?\s*(?P<text>.*)$")


def count_script_words(path: Path) -> tuple[int, int, int]:
    """Return (speech_words, speech_cues, scenes) from a marked-up script."""
    words = cues = scenes = 0
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("# "):
            continue
        if line.startswith("## "):
            scenes += 1
            continue
        if line.startswith("#"):
            continue
        m = LINE_RE.match(line)
        if not m:
            continue
        speaker = m.group("speaker").strip()
        if speaker in {"SFX", "MUSIC"}:
            continue
        text = m.group("text").strip()
        if text:
            cues += 1
            words += len(text.split())
    return words, cues, scenes


def main() -> int:
    parser = argparse.ArgumentParser(description="Estimate runtime and production load for a Bengali animated film.")
    parser.add_argument("--lane", choices=["fable", "horror"], required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--words", type=int, help="Narration + dialogue word count")
    group.add_argument("--script", help="Path to a marked-up script.md")
    parser.add_argument("--target", type=float, default=None, help="Target runtime in minutes (optional)")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of a text report")
    args = parser.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    cues = scenes = None
    if args.script:
        path = Path(args.script)
        if not path.is_file():
            print(f"ERROR: script not found: {path}")
            return 2
        words, cues, scenes = count_script_words(path)
    else:
        words = args.words

    if words <= 0:
        print("ERROR: word count must be positive.")
        return 2

    wpm_low, wpm_high = WPM[args.lane]
    rt_low = words / wpm_high
    rt_high = words / wpm_low
    rt_mid = (rt_low + rt_high) / 2
    target = args.target or DEFAULT_RUNTIME[args.lane]
    recommended_low = int(round(target * wpm_low))
    recommended_high = int(round(target * wpm_high))

    shots_mid = rt_mid * (sum(CUT_RATE) / 2)
    shots_low = rt_low * CUT_RATE[0]
    shots_high = rt_high * CUT_RATE[1]
    backgrounds = math.ceil(shots_mid / 6)
    voice_minutes = rt_mid * 0.85
    music_cues = max(1, round(rt_mid / 1.5))
    sfx_events = round(shots_mid * 1.2)
    title_in = 14

    data = {
        "lane": args.lane,
        "words": words,
        "speech_cues": cues,
        "scenes": scenes,
        "wpm_range": [wpm_low, wpm_high],
        "runtime_min_range": [round(rt_low, 1), round(rt_high, 1)],
        "runtime_min_mid": round(rt_mid, 1),
        "target_runtime_min": target,
        "recommended_words_for_target": [recommended_low, recommended_high],
        "title_in_seconds": title_in,
        "shots_range": [round(shots_low), round(shots_high)],
        "median_shot_seconds": 4.5,
        "hero_shots": [3, 5],
        "background_setups_estimate": backgrounds,
        "voice_minutes_estimate": round(voice_minutes, 1),
        "music_cues_estimate": music_cues,
        "sfx_events_estimate": sfx_events,
        "within_target_10pct": abs(rt_mid - target) <= target * 0.10,
    }

    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0

    verdict = "ON TARGET" if data["within_target_10pct"] else ("TOO SHORT" if rt_mid < target else "TOO LONG")
    print(f"Lane: {args.lane}")
    print(f"Words: {words}" + (f" | Speech cues: {cues} | Scenes: {scenes}" if cues is not None else ""))
    print(f"Narration density: {wpm_low}-{wpm_high} Bengali words/min")
    print(f"Estimated runtime: {rt_low:.1f}-{rt_high:.1f} min (midpoint {rt_mid:.1f} min)")
    print(f"Target runtime: {target:g} min -> recommended {recommended_low}-{recommended_high} words ({verdict})")
    print(f"Shots at {CUT_RATE[0]:.0f}-{CUT_RATE[1]:.0f} cuts/min: ~{round(shots_low)}-{round(shots_high)} (median shot 4.5 s)")
    print(f"Title in-point: {title_in} s | Hero shots to plan: 3-5")
    print(f"Estimated background setups: ~{backgrounds} (+ day/night/weather variants)")
    print(f"Voice recording estimate: ~{voice_minutes:.1f} min | Music cues: ~{music_cues} | SFX events: ~{sfx_events}")
    if not data["within_target_10pct"]:
        diff = words - (recommended_low + recommended_high) / 2
        print(f"Adjustment: {'add' if diff < 0 else 'cut'} about {abs(diff):.0f} words to land near {target:g} minutes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
