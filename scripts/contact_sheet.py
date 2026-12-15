#!/usr/bin/env python3
"""Build a contact sheet: evenly spaced frames from a video, in one image, for QC.

The point is to see the whole render at once: black frames, empty frames, a missing
shot, a frame where the text is cut. Use --timestamps to label each tile.

Examples
    python3 contact_sheet.py --input out/spot.mp4 --out out/qc/sheet.png \
        --count 12 --cols 4 --timestamps

    # only the last two minutes of a long render
    python3 contact_sheet.py --input final.mp4 --out out/qc/end.png \
        --start 3600 --end 3720 --count 16 --width 400

Requires ffmpeg and ffprobe on PATH. Standard library only.
"""

from __future__ import annotations

import argparse
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

FONT_CANDIDATES = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/Library/Fonts/Arial.ttf",
    "C:/Windows/Fonts/arial.ttf",
)


def run(cmd: list[str], dry: bool = False) -> None:
    if dry:
        print(shlex.join(cmd))
        return
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        tail = proc.stderr.strip().splitlines()[-25:]
        sys.stderr.write("\n".join(tail) + "\n")
        raise SystemExit(f"command failed with exit {proc.returncode}: {cmd[0]}")


def probe_duration(path: Path) -> float:
    proc = subprocess.run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=nw=1:nk=1", str(path),
    ], capture_output=True, text=True)
    if proc.returncode != 0:
        raise SystemExit(proc.stderr.strip() or f"ffprobe failed on {path}")
    try:
        return float(proc.stdout.strip())
    except ValueError:
        raise SystemExit(f"could not read a duration from {path}")


def find_font() -> str | None:
    for candidate in FONT_CANDIDATES:
        if Path(candidate).exists():
            return candidate
    match = shutil.which("fc-match")
    if match:
        proc = subprocess.run([match, "-f", "%{file}", "sans"], capture_output=True, text=True)
        path = proc.stdout.strip()
        if path and Path(path).exists():
            return path
    return None


def label_for(seconds: float) -> str:
    if seconds >= 60:
        minutes = int(seconds // 60)
        return f"{minutes}m{seconds - minutes * 60:04.1f}s"
    return f"{seconds:.1f}s"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Tile evenly spaced frames from a video into one image.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("--input", required=True, help="video file")
    p.add_argument("--out", required=True, help="output png path")
    p.add_argument("--count", type=int, default=12, help="how many frames to sample")
    p.add_argument("--cols", type=int, default=4, help="tiles per row")
    p.add_argument("--width", type=int, default=480, help="tile width in pixels")
    p.add_argument("--start", type=float, default=0.0, help="first sample time in seconds")
    p.add_argument("--end", type=float, default=None, help="last sample time in seconds")
    p.add_argument("--timestamps", action="store_true", help="draw the time on each tile")
    p.add_argument("--keep-frames", action="store_true", help="keep the extracted frames")
    p.add_argument("--dry-run", action="store_true", help="print ffmpeg commands only")
    args = p.parse_args(argv)

    video = Path(args.input)
    out = Path(args.out)
    if not video.exists():
        raise SystemExit(f"input not found: {video}")
    if args.count < 1 or args.cols < 1 or args.width < 32:
        raise SystemExit("count, cols and width must be positive")

    duration = probe_duration(video)
    start = max(0.0, args.start)
    end = duration if args.end is None else min(args.end, duration)
    if end <= start:
        raise SystemExit(f"empty range: start {start:.2f}s, end {end:.2f}s")

    rows = (args.count + args.cols - 1) // args.cols
    total = rows * args.cols
    step = (end - start) / total
    times = [start + step * (i + 0.5) for i in range(total)]

    font = find_font() if args.timestamps else None
    if args.timestamps and not font:
        print("warning: no font found, drawing tiles without timestamps", file=sys.stderr)

    tmp = Path(tempfile.mkdtemp(prefix="sheet-"))
    try:
        for i, t in enumerate(times):
            chain = f"scale={args.width}:-2"
            if font:
                chain += (
                    f",drawtext=fontfile={font}:text='{label_for(t)}'"
                    f":x=10:y=h-th-10:fontsize=20:fontcolor=white"
                    f":box=1:boxcolor=black@0.55:boxborderw=6"
                )
            run([
                "ffmpeg", "-hide_banner", "-v", "error", "-y",
                "-ss", f"{t:.3f}", "-i", str(video),
                "-frames:v", "1", "-vf", chain,
                str(tmp / f"f_{i:03d}.png"),
            ], dry=args.dry_run)
        out.parent.mkdir(parents=True, exist_ok=True)
        run([
            "ffmpeg", "-hide_banner", "-v", "error", "-y",
            "-framerate", "1", "-i", str(tmp / "f_%03d.png"),
            "-vf", f"tile={args.cols}x{rows}:margin=12:padding=8:color=0x101010",
            "-frames:v", "1", str(out),
        ], dry=args.dry_run)
        if args.keep_frames and not args.dry_run:
            kept = out.parent / (out.stem + "-frames")
            kept.mkdir(parents=True, exist_ok=True)
            for frame in sorted(tmp.glob("f_*.png")):
                shutil.copy2(frame, kept / frame.name)
            print(f"frames kept in {kept}")
    finally:
        if not args.keep_frames:
            shutil.rmtree(tmp, ignore_errors=True)

    if args.dry_run:
        return 0
    print(f"wrote {out}  {args.cols}x{rows} tiles, {total} frames from {start:.1f}s to {end:.1f}s")
    print("  tiles: " + ", ".join(label_for(t) for t in times))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
