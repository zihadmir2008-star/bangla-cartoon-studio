#!/usr/bin/env python3
"""Automated QA for a Bengali animated film cut or reference video.

Measures: container/stream specs, EBU R128 loudness, true peak, loudness range,
dead air, motion activity, and proxy-based shot rhythm. Produces a Markdown
report and optional JSON.

Example:
    python scripts/qa_video.py --input cut_v1.mp4 --lane fable --out qa_report.md --json qa_report.json
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import warnings
from pathlib import Path

import numpy as np

warnings.filterwarnings("ignore")


def require(tool: str) -> str:
    path = shutil.which(tool)
    if not path:
        print(f"ERROR: '{tool}' not found on PATH. Install ffmpeg/ffprobe first.")
        sys.exit(2)
    return path


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def probe(path: Path) -> dict:
    ffprobe = require("ffprobe")
    res = run([ffprobe, "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)])
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip() or "ffprobe failed")
    return json.loads(res.stdout)


def parse_fps(stream: dict) -> float:
    for key in ("avg_frame_rate", "r_frame_rate"):
        val = stream.get(key) or "0/0"
        if "/" in val:
            num, den = val.split("/", 1)
            try:
                num_f, den_f = float(num), float(den)
                if den_f:
                    return num_f / den_f
            except ValueError:
                pass
        else:
            try:
                return float(val)
            except ValueError:
                pass
    return 0.0


def measure_loudness(path: Path) -> dict:
    ffmpeg = require("ffmpeg")
    res = run([ffmpeg, "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"])
    text = res.stderr
    i_vals = [float(x) for x in re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", text)]
    lra_vals = [float(x) for x in re.findall(r"LRA:\s*(\d+(?:\.\d+)?)\s*LU", text)]
    peaks = [float(x) for x in re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS", text)]
    return {
        "integrated_lufs": i_vals[-1] if i_vals else None,
        "lra_lu": lra_vals[-1] if lra_vals else None,
        "true_peak_dbtp": peaks[-1] if peaks else None,
    }


def measure_silence(path: Path, duration: float) -> dict:
    ffmpeg = require("ffmpeg")
    res = run([ffmpeg, "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af", "silencedetect=noise=-38dB:d=0.8", "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"silence_start:\s*(-?\d+(?:\.\d+)?)", res.stderr)]
    ends_raw = re.findall(r"silence_end:\s*(-?\d+(?:\.\d+)?)", res.stderr)
    ends = [float(x) for x in ends_raw]
    gaps = []
    for idx, start in enumerate(starts):
        end = ends[idx] if idx < len(ends) else duration
        gaps.append({"start": round(start, 2), "end": round(end, 2), "duration": round(max(0.0, end - start), 2)})
    max_gap = max((g["duration"] for g in gaps), default=0.0)
    return {"silences_ge_0_8s": gaps, "count": len(gaps), "max_gap_sec": round(max_gap, 2)}


def measure_motion(path: Path) -> dict:
    ffmpeg = require("ffmpeg")
    w, h, fps = 160, 90, 4
    res = subprocess.run(
        [ffmpeg, "-v", "error", "-i", str(path), "-vf", f"fps={fps},scale={w}:{h},format=gray", "-an", "-f", "rawvideo", "-"],
        capture_output=True,
    )
    if res.returncode != 0 or not res.stdout:
        return {"samples": 0, "error": res.stderr.decode("utf-8", errors="replace")[-300:]}
    arr = np.frombuffer(res.stdout, dtype=np.uint8)
    n = len(arr) // (w * h)
    if n < 2:
        return {"samples": n}
    arr = arr[: n * w * h].reshape(n, h, w).astype(np.float32)
    diff = np.abs(arr[1:] - arr[:-1]).mean(axis=(1, 2))
    total = len(diff)
    return {
        "samples": int(n),
        "sample_fps": fps,
        "active_pct": round(float(((diff > 1.0) & (diff <= 18.0)).mean() * 100), 2),
        "subtle_pct": round(float(((diff > 0.2) & (diff <= 1.0)).mean() * 100), 2),
        "near_static_pct": round(float((diff <= 0.2).mean() * 100), 2),
        "cut_frame_pct": round(float((diff > 18.0).mean() * 100), 2),
        "median_abs_diff": round(float(np.median(diff)), 2),
    }


def measure_scenes(path: Path, duration: float, threshold: float = 40.0, skip: bool = False) -> dict:
    if skip:
        return {"skipped": True}
    try:
        from scenedetect import ContentDetector, SceneManager, open_video
    except ImportError:
        return {"skipped": True, "error": "scenedetect not installed (pip install -r scripts/requirements.txt)"}
    ffmpeg = require("ffmpeg")
    try:
        with tempfile.TemporaryDirectory(prefix="bcs_qa_") as tmp:
            proxy = Path(tmp) / "proxy.mp4"
            res = subprocess.run(
                [ffmpeg, "-y", "-v", "error", "-i", str(path), "-vf", "fps=10,scale=320:-2", "-an", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "28", str(proxy)],
                capture_output=True,
            )
            if res.returncode != 0 or not proxy.is_file():
                return {"error": "proxy creation failed: " + res.stderr.decode("utf-8", errors="replace")[-300:]}
            video = open_video(str(proxy))
            manager = SceneManager()
            manager.add_detector(ContentDetector(threshold=float(threshold), min_scene_len=10))
            manager.detect_scenes(video, show_progress=False)
            scenes = manager.get_scene_list()
            try:
                video.close()
            except Exception:  # noqa: BLE001
                pass
            cuts = [round(a.seconds, 2) for a, _ in scenes[1:]]
            durs = [b.seconds - a.seconds for a, b in scenes]
            if not durs:
                return {"error": "no scenes detected"}
            total = sum(durs) or duration
            durs_sorted = sorted(durs)
            p90 = durs_sorted[min(len(durs_sorted) - 1, int(math.ceil(0.9 * len(durs_sorted))) - 1)]
            return {
                "threshold": threshold,
                "proxy_fps": 10,
                "scene_count": len(scenes),
                "cut_count": max(0, len(scenes) - 1),
                "cut_rate_per_min": round(len(scenes) / (total / 60.0), 2),
                "median_shot_sec": round(float(statistics.median(durs)), 2),
                "mean_shot_sec": round(float(statistics.mean(durs)), 2),
                "p90_shot_sec": round(float(p90), 2),
                "max_shot_sec": round(float(max(durs)), 2),
                "first_cuts_sec": cuts[:15],
                "longest_shots_sec": [round(x, 1) for x in sorted(durs, reverse=True)[:5]],
            }
    except Exception as exc:  # noqa: BLE001
        return {"error": f"{type(exc).__name__}: {exc}"}


def check(status: str, value, target: str, note: str = "") -> dict:
    return {"status": status, "value": value, "target": target, "note": note}


def evaluate(info: dict, loud: dict, sil: dict, motion: dict, scenes: dict, lane: str, duration: float) -> list[dict]:
    checks: list[dict] = []
    streams = info.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    a = next((s for s in streams if s.get("codec_type") == "audio"), None)

    if not v:
        checks.append(check("FAIL", "missing", "video stream present", "No video stream found"))
        return checks
    w, h = int(v.get("width") or 0), int(v.get("height") or 0)
    if w >= 1920 and h >= 1080:
        checks.append(check("PASS", f"{w}x{h}", ">= 1920x1080"))
    elif w >= 1280 and h >= 720:
        checks.append(check("WARN", f"{w}x{h}", ">= 1920x1080", "720p is reference parity; 1080p is the studio default"))
    else:
        checks.append(check("FAIL", f"{w}x{h}", ">= 1920x1080"))

    fps = parse_fps(v)
    if 23.5 <= fps <= 31.0:
        checks.append(check("PASS", round(fps, 2), "23.5-31 fps"))
    elif 22.0 <= fps <= 32.0:
        checks.append(check("WARN", round(fps, 2), "23.5-31 fps"))
    else:
        checks.append(check("FAIL", round(fps, 2), "23.5-31 fps"))

    if not a:
        checks.append(check("FAIL", "missing", "stereo audio present"))
    else:
        ch = int(a.get("channels") or 0)
        checks.append(check("PASS" if ch == 2 else "WARN", f"{ch} channel(s)", "stereo (2 channels)"))

    lo, hi = (18.0, 27.0) if lane == "fable" else (14.0, 22.0)
    dur_min = duration / 60.0
    if lo <= dur_min <= hi:
        checks.append(check("PASS", f"{dur_min:.1f} min", f"{lo:.0f}-{hi:.0f} min ({lane})"))
    elif (lo - 2.0) <= dur_min <= (hi + 2.0):
        checks.append(check("WARN", f"{dur_min:.1f} min", f"{lo:.0f}-{hi:.0f} min ({lane})"))
    else:
        checks.append(check("FAIL", f"{dur_min:.1f} min", f"{lo:.0f}-{hi:.0f} min ({lane})"))

    i_l = loud.get("integrated_lufs")
    if i_l is None:
        checks.append(check("WARN", None, "-14.0 +/- 0.7 LUFS", "Could not parse integrated loudness"))
    elif abs(i_l + 14.0) <= 0.7:
        checks.append(check("PASS", f"{i_l:.1f} LUFS", "-14.0 +/- 0.7 LUFS"))
    elif -16.5 <= i_l <= -12.5:
        checks.append(check("WARN", f"{i_l:.1f} LUFS", "-14.0 +/- 0.7 LUFS", "Reference films sit near -16.3/-16.4 LUFS; remaster to -14 if possible"))
    else:
        checks.append(check("FAIL", f"{i_l:.1f} LUFS", "-14.0 +/- 0.7 LUFS"))

    tp = loud.get("true_peak_dbtp")
    if tp is None:
        checks.append(check("WARN", None, "<= -1.0 dBTP", "Could not parse true peak"))
    elif tp <= -1.0:
        checks.append(check("PASS", f"{tp:.1f} dBTP", "<= -1.0 dBTP"))
    elif tp <= -0.5:
        checks.append(check("WARN", f"{tp:.1f} dBTP", "<= -1.0 dBTP"))
    else:
        checks.append(check("FAIL", f"{tp:.1f} dBTP", "<= -1.0 dBTP", "Clipping risk; lower limiter ceiling"))

    lra = loud.get("lra_lu")
    if lra is None:
        checks.append(check("WARN", None, "4.5-8.0 LU", "Could not parse loudness range"))
    elif 4.5 <= lra <= 8.0:
        checks.append(check("PASS", f"{lra:.1f} LU", "4.5-8.0 LU"))
    elif 3.0 <= lra < 4.5 or 8.0 < lra <= 10.0:
        checks.append(check("WARN", f"{lra:.1f} LU", "4.5-8.0 LU", "Reference mixes are flat at 3.1-3.7 LU; aim for more life"))
    else:
        checks.append(check("FAIL", f"{lra:.1f} LU", "4.5-8.0 LU"))

    gap = sil.get("max_gap_sec", 0.0)
    if gap <= 1.2:
        checks.append(check("PASS", f"{gap:.2f} s", "<= 1.2 s dead air"))
    elif gap <= 1.5:
        checks.append(check("WARN", f"{gap:.2f} s", "<= 1.2 s dead air"))
    else:
        checks.append(check("FAIL", f"{gap:.2f} s", "<= 1.2 s dead air"))

    ns = motion.get("near_static_pct")
    if ns is None:
        checks.append(check("WARN", None, "<= 1.0% near-static", "Motion analysis unavailable"))
    elif ns <= 1.0:
        checks.append(check("PASS", f"{ns:.2f}%", "<= 1.0% near-static"))
    elif ns <= 5.0:
        checks.append(check("WARN", f"{ns:.2f}%", "<= 1.0% near-static"))
    else:
        checks.append(check("FAIL", f"{ns:.2f}%", "<= 1.0% near-static"))

    if scenes.get("skipped"):
        checks.append(check("SKIP", "skipped", "7.0-12.0 cuts/min", scenes.get("error", "Scene detection skipped")))
    elif scenes.get("error"):
        checks.append(check("SKIP", "error", "7.0-12.0 cuts/min", scenes["error"]))
    else:
        rate = scenes.get("cut_rate_per_min", 0.0)
        med = scenes.get("median_shot_sec", 0.0)
        if 7.0 <= rate <= 12.0:
            checks.append(check("PASS", f"{rate:.1f}/min", "7.0-12.0 cuts/min"))
        elif 6.0 <= rate < 7.0 or 12.0 < rate <= 13.0:
            checks.append(check("WARN", f"{rate:.1f}/min", "7.0-12.0 cuts/min"))
        else:
            checks.append(check("FAIL", f"{rate:.1f}/min", "7.0-12.0 cuts/min"))
        if 3.2 <= med <= 5.5:
            checks.append(check("PASS", f"{med:.1f} s", "3.2-5.5 s median shot"))
        elif 2.8 <= med < 3.2 or 5.5 < med <= 7.0:
            checks.append(check("WARN", f"{med:.1f} s", "3.2-5.5 s median shot"))
        else:
            checks.append(check("FAIL", f"{med:.1f} s", "3.2-5.5 s median shot"))
    return checks


def render_markdown(path: Path, info: dict, loud: dict, sil: dict, motion: dict, scenes: dict, checks: list[dict], lane: str, title_in: float | None) -> str:
    fmt = info.get("format", {})
    streams = info.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), {})
    a = next((s for s in streams if s.get("codec_type") == "audio"), {})
    duration = float(fmt.get("duration") or 0)
    overall = "FAIL" if any(c["status"] == "FAIL" for c in checks) else ("WARN" if any(c["status"] == "WARN" for c in checks) else "PASS")

    lines = [
        f"# Automated QA Report — {path.name}",
        "",
        f"- **Lane assumption:** {lane}",
        f"- **File:** `{path}`",
        f"- **Duration:** {int(duration // 60):02d}:{duration % 60:05.2f} ({duration:.2f} s)",
        f"- **Container:** {fmt.get('format_long_name', '')} | size {int(fmt.get('size', 0)) / (1024 * 1024):.1f} MB | bitrate {int(fmt.get('bit_rate', 0)) / 1000:.0f} kbps",
        f"- **Video:** {v.get('codec_name', '?')} {v.get('width', '?')}x{v.get('height', '?')} @ {parse_fps(v):.2f} fps | {int(v.get('bit_rate', 0) or 0) / 1000:.0f} kbps",
        f"- **Audio:** {a.get('codec_name', '?')} | {a.get('sample_rate', '?')} Hz | {a.get('channels', '?')} ch | {int(a.get('bit_rate', 0) or 0) / 1000:.0f} kbps",
        f"- **Overall automated verdict:** **{overall}**",
        "",
        "> Automated checks cover technical/rhythmic proxies only. Story, acting, cultural accuracy, Bengali spelling, hard fails, and the Stellar Scorecard still require a human watch-through.",
        "",
        "## 1. Measured Metrics",
        "",
        "| Metric | Measured |",
        "|---|---|",
        f"| Integrated loudness | {loud.get('integrated_lufs')} LUFS |",
        f"| Loudness range | {loud.get('lra_lu')} LU |",
        f"| True peak | {loud.get('true_peak_dbtp')} dBTP |",
        f"| Silence gaps >= 0.8 s at -38 dB | {sil.get('count', 0)} |",
        f"| Longest silence gap | {sil.get('max_gap_sec', 0):.2f} s |",
        f"| Active motion samples (4 fps) | {motion.get('active_pct', 'n/a')}% |",
        f"| Subtle motion samples | {motion.get('subtle_pct', 'n/a')}% |",
        f"| Near-static samples | {motion.get('near_static_pct', 'n/a')}% |",
        f"| Cut-like frame transitions | {motion.get('cut_frame_pct', 'n/a')}% |",
        f"| Title in-point (manual) | {title_in if title_in is not None else 'not supplied'} |",
        "",
        "## 2. Checks",
        "",
        "| Check | Measured | Target | Status | Note |",
        "|---|---|---|---|---|",
    ]
    for c in checks:
        note = (c.get("note") or "").replace("|", "/")
        lines.append(f"| {c.get('name', '')} | {c['value']} | {c['target']} | {c['status']} | {note} |")

    lines += ["", "## 3. Shot Rhythm (Proxy-Based Scene Detection)", ""]
    if scenes.get("skipped") or scenes.get("error"):
        lines.append(f"- Scene detection skipped/unavailable: {scenes.get('error', 'skipped')}")
    else:
        lines += [
            f"- Scene count: {scenes.get('scene_count')} | cut count: {scenes.get('cut_count')} | cut rate: **{scenes.get('cut_rate_per_min')} /min**",
            f"- Shot length: median **{scenes.get('median_shot_sec')} s**, mean {scenes.get('mean_shot_sec')} s, p90 {scenes.get('p90_shot_sec')} s, max {scenes.get('max_shot_sec')} s",
            f"- First cuts (s): {scenes.get('first_cuts_sec')}",
            f"- Longest shots (s): {scenes.get('longest_shots_sec')}",
            f"- Method: 10 fps 320p proxy, PySceneDetect ContentDetector threshold {scenes.get('threshold')}, min_scene_len 10.",
        ]
    lines += ["", "## 4. Loudness & Silence Detail", ""]
    lines.append(f"- Integrated: {loud.get('integrated_lufs')} LUFS | LRA: {loud.get('lra_lu')} LU | True peak: {loud.get('true_peak_dbtp')} dBTP")
    if sil.get("silences_ge_0_8s"):
        lines.append("- Silences >= 0.8 s at -38 dB: " + ", ".join(f"{g['start']:.1f}-{g['end']:.1f}s ({g['duration']:.2f}s)" for g in sil["silences_ge_0_8s"][:12]))
    else:
        lines.append("- Silences >= 0.8 s at -38 dB: none. The sound bed is wall-to-wall.")
    lines += [
        "",
        "## 5. Next Steps",
        "",
        "- Run `build_contact_sheet.py` and review every row for character drift, palette breaks, AI artifacts, and static stretches.",
        "- Watch the full cut on a phone speaker and on a large screen; check dialogue intelligibility, clue visibility, and Bengali spelling.",
        "- Complete `templates/qc-report.md`: hard fails, Stellar Scorecard, fix list, sign-off.",
        "- If any check is FAIL, fix it before publishing. If WARN, fix or document why the creative choice is intentional.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Automated QA for a Bengali animated film cut.")
    parser.add_argument("--input", required=True, help="Video file to audit")
    parser.add_argument("--lane", choices=["fable", "horror", "auto"], default="fable", help="Lane thresholds (auto: <=18 min => horror, else fable)")
    parser.add_argument("--out", default=None, help="Markdown report path")
    parser.add_argument("--json", dest="json_out", default=None, help="JSON report path")
    parser.add_argument("--title-in", type=float, default=None, help="Manual title in-point in seconds (optional)")
    parser.add_argument("--skip-scenes", action="store_true", help="Skip proxy-based scene detection (faster)")
    parser.add_argument("--contact-sheet", default=None, help="Optional contact sheet output path")
    parser.add_argument("--interval", type=float, default=30.0, help="Contact sheet interval in seconds (default: 30)")
    args = parser.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    src = Path(args.input).expanduser().resolve()
    if not src.is_file():
        print(f"ERROR: input not found: {src}")
        return 2

    info = probe(src)
    duration = float(info.get("format", {}).get("duration") or 0)
    lane = args.lane
    if lane == "auto":
        lane = "horror" if duration <= 18 * 60 else "fable"

    print(f"Auditing {src.name} ({int(duration // 60):02d}:{duration % 60:02.2f}) as {lane}...")
    loud = measure_loudness(src)
    sil = measure_silence(src, duration)
    motion = measure_motion(src)
    scenes = measure_scenes(src, duration, skip=args.skip_scenes)
    checks = evaluate(info, loud, sil, motion, scenes, lane, duration)

    # Attach human-readable names for the markdown table
    names = [
        "Resolution", "Frame rate", "Audio channels", "Runtime vs lane target", "Integrated loudness",
        "True peak", "Loudness range", "Dead air", "Near-static motion", "Cut rate", "Median shot",
    ]
    for idx, c in enumerate(checks):
        c["name"] = names[idx] if idx < len(names) else f"Check {idx + 1}"

    overall = "FAIL" if any(c["status"] == "FAIL" for c in checks) else ("WARN" if any(c["status"] == "WARN" for c in checks) else "PASS")
    data = {
        "file": str(src),
        "lane": lane,
        "duration_sec": round(duration, 2),
        "overall": overall,
        "format": {
            "size_mb": round(int(info.get("format", {}).get("size", 0)) / (1024 * 1024), 2),
            "bitrate_kbps": round(int(info.get("format", {}).get("bit_rate", 0)) / 1000),
        },
        "loudness": loud,
        "silence": sil,
        "motion": motion,
        "scenes": scenes,
        "checks": checks,
        "title_in_sec": args.title_in,
    }

    if args.out:
        out = Path(args.out).expanduser().resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render_markdown(src, info, loud, sil, motion, scenes, checks, lane, args.title_in), encoding="utf-8")
        print(f"Wrote Markdown: {out}")
    if args.json_out:
        jout = Path(args.json_out).expanduser().resolve()
        jout.parent.mkdir(parents=True, exist_ok=True)
        jout.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Wrote JSON: {jout}")
    if args.contact_sheet:
        sheet_script = Path(__file__).resolve().parent / "build_contact_sheet.py"
        res = subprocess.run([sys.executable, str(sheet_script), "--input", str(src), "--out", args.contact_sheet, "--interval", str(args.interval)])
        if res.returncode != 0:
            print("WARN: contact sheet generation failed.")

    print(f"Overall automated verdict: {overall}")
    for c in checks:
        print(f"  [{c['status']:4}] {c['name']}: {c['value']} (target {c['target']})" + (f" — {c['note']}" if c.get("note") else ""))
    return 0 if overall != "FAIL" else 1


if __name__ == "__main__":
    sys.exit(main())
