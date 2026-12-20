#!/usr/bin/env python3
"""Build a timestamped contact sheet from a video using ffmpeg + Pillow.

Example:
    python scripts/build_contact_sheet.py --input cut.mp4 --out contact_sheet.jpg --interval 30 --cols 5
"""

from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # pragma: no cover
    print("ERROR: Pillow is required. Run: pip install -r scripts/requirements.txt")
    sys.exit(2)


def require(tool: str) -> str:
    path = shutil.which(tool)
    if not path:
        print(f"ERROR: '{tool}' not found on PATH. Install ffmpeg/ffprobe first.")
        sys.exit(2)
    return path


def probe(path: Path) -> dict:
    ffprobe = require("ffprobe")
    result = subprocess.run(
        [ffprobe, "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "ffprobe failed")
    return json.loads(result.stdout)


def fmt_time(seconds: float) -> str:
    seconds = int(round(seconds))
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


def load_font(size: int) -> ImageFont.ImageFont:
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).is_file():
            try:
                return ImageFont.truetype(candidate, size)
            except OSError:
                pass
    return ImageFont.load_default()


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a timestamped contact sheet from a video.")
    parser.add_argument("--input", required=True, help="Input video file")
    parser.add_argument("--out", required=True, help="Output JPG/PNG path")
    parser.add_argument("--interval", type=float, default=30.0, help="Seconds between sampled frames (default: 30)")
    parser.add_argument("--cols", type=int, default=5, help="Grid columns (default: 5)")
    parser.add_argument("--tile-width", type=int, default=384, help="Thumbnail width in pixels (default: 384)")
    parser.add_argument("--start", type=float, default=0.0, help="Start offset in seconds (default: 0)")
    parser.add_argument("--end", type=float, default=None, help="End offset in seconds (optional)")
    parser.add_argument("--max-frames", type=int, default=60, help="Maximum frames to include (default: 60)")
    parser.add_argument("--quality", type=int, default=88, help="JPEG quality 1-95 (default: 88)")
    parser.add_argument("--no-timestamps", action="store_true", help="Do not draw timestamps")
    args = parser.parse_args()

    if args.interval <= 0:
        print("ERROR: --interval must be positive.")
        return 2
    if args.cols < 1:
        print("ERROR: --cols must be at least 1.")
        return 2

    ffmpeg = require("ffmpeg")
    src = Path(args.input).expanduser().resolve()
    if not src.is_file():
        print(f"ERROR: input not found: {src}")
        return 2

    try:
        info = probe(src)
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: {exc}")
        return 2

    video_stream = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), None)
    if not video_stream:
        print("ERROR: no video stream found.")
        return 2
    duration = float(info.get("format", {}).get("duration") or 0)
    src_w = int(video_stream.get("width") or 16)
    src_h = int(video_stream.get("height") or 9)
    tile_w = max(160, int(args.tile_width))
    tile_h = int(round(tile_w * src_h / src_w / 2) * 2)
    if tile_h % 2:
        tile_h += 1

    start = max(0.0, args.start)
    end = min(duration, args.end) if args.end is not None else duration
    if end <= start:
        print("ERROR: end must be greater than start.")
        return 2

    vf = (
        f"select='isnan(prev_selected_t)+gte(t-prev_selected_t,{args.interval})',"
        f"scale={tile_w}:{tile_h}:force_original_aspect_ratio=decrease,"
        f"pad={tile_w}:{tile_h}:(ow-iw)/2:(oh-ih)/2:color=black"
    )
    cmd = [ffmpeg, "-v", "error", "-ss", f"{start}", "-t", f"{end - start}", "-i", str(src), "-an", "-vf", vf, "-fps_mode", "vfr", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    proc = subprocess.run(cmd, capture_output=True)
    if proc.returncode != 0:
        print("ERROR: ffmpeg failed:\n" + proc.stderr.decode("utf-8", errors="replace")[-1200:])
        return 2
    frame_bytes = tile_w * tile_h * 3
    raw = proc.stdout
    n_frames = len(raw) // frame_bytes
    if n_frames == 0:
        print("ERROR: no frames extracted.")
        return 2
    n_frames = min(n_frames, args.max_frames)
    cols = min(args.cols, n_frames)
    rows = math.ceil(n_frames / cols)

    sheet = Image.new("RGB", (cols * tile_w, rows * tile_h), (12, 16, 28))
    draw = ImageDraw.Draw(sheet)
    font = load_font(max(12, tile_w // 24))
    for i in range(n_frames):
        chunk = raw[i * frame_bytes:(i + 1) * frame_bytes]
        tile = Image.frombytes("RGB", (tile_w, tile_h), chunk)
        x = (i % cols) * tile_w
        y = (i // cols) * tile_h
        sheet.paste(tile, (x, y))
        if not args.no_timestamps:
            label = f"{fmt_time(start + i * args.interval)}  #{i + 1:02d}"
            bbox = draw.textbbox((0, 0), label, font=font)
            tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
            pad = max(4, tile_w // 80)
            draw.rectangle([x + pad, y + pad, x + pad + tw + 2 * pad, y + pad + th + 2 * pad], fill=(8, 12, 24))
            draw.text((x + 2 * pad, y + pad + pad - bbox[1]), label, fill=(244, 232, 193), font=font)
        # subtle frame line
        draw.rectangle([x, y, x + tile_w - 1, y + tile_h - 1], outline=(30, 40, 60), width=1)

    out = Path(args.out).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.suffix.lower() in {".jpg", ".jpeg"}:
        sheet.save(out, quality=max(40, min(95, args.quality)), optimize=True)
    else:
        sheet.save(out)
    print(f"Wrote {out} | {n_frames} frames | {cols}x{rows} grid | {tile_w}x{tile_h} tiles | interval {args.interval:g}s | source {fmt_time(duration)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
