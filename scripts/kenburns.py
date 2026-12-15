#!/usr/bin/env python3
"""Render a slow camera move over a single still image.

The source is upscaled before the move so that sub pixel rounding does not show up
as a stutter (see docs/02-angles-and-camera-moves.md), then the frame is moved with
ffmpeg's zoompan and scaled back down to the output size.

Examples
    # slow push in, vertical
    python3 kenburns.py --image plate.png --out shot01.mp4 \
        --duration 6 --size 1080x1920 --zoom-from 1.0 --zoom-to 1.06

    # lateral drift, needs a little zoom so there is room to move
    python3 kenburns.py --image plate.png --out shot02.mp4 \
        --duration 8 --size 1920x1080 --zoom-from 1.10 --zoom-to 1.10 --pan right

Requires ffmpeg and ffprobe on PATH. Standard library only.
"""

from __future__ import annotations

import argparse
import shlex
import subprocess
import sys
from pathlib import Path

PAN_CHOICES = ("none", "left", "right", "up", "down")
EASE_CHOICES = ("linear", "smooth", "in", "out")


def run(cmd: list[str], dry: bool = False) -> str:
    """Run a command, print it when dry, and fail loudly with ffmpeg's own error."""
    if dry:
        print(shlex.join(cmd))
        return ""
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        tail = proc.stderr.strip().splitlines()[-25:]
        sys.stderr.write("\n".join(tail) + "\n")
        raise SystemExit(f"command failed with exit {proc.returncode}: {cmd[0]}")
    return proc.stdout


def parse_size(value: str) -> tuple[int, int]:
    try:
        w, h = value.lower().split("x")
        size = (int(w), int(h))
    except Exception:
        raise argparse.ArgumentTypeError("size must look like 1080x1920")
    if size[0] < 16 or size[1] < 16:
        raise argparse.ArgumentTypeError("size must be at least 16x16")
    if size[0] % 2 or size[1] % 2:
        raise argparse.ArgumentTypeError("width and height must be even numbers")
    return size


def probe_duration(path: str | Path) -> float:
    out = run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=nw=1:nk=1", str(path),
    ])
    try:
        return float(out.strip())
    except ValueError:
        raise SystemExit(f"could not read a duration from {path}")


def probe_video(path: str | Path) -> dict:
    out = run([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,avg_frame_rate,nb_frames",
        "-show_entries", "format=duration,size",
        "-of", "json", str(path),
    ])
    import json
    return json.loads(out)


def motion_filter(
    size: tuple[int, int],
    fps: int,
    duration: float,
    zoom_from: float,
    zoom_to: float,
    pan: str,
    ease: str,
    upscale: int,
    grain: int,
    vignette: bool,
) -> tuple[str, int]:
    """Build the ffmpeg filter chain and return it with the frame count."""
    tw, th = size
    frames = max(2, int(round(duration * fps)))
    n = frames - 1

    p = f"(on/{n})"
    if ease == "smooth":
        progress = f"(pow({p},2)*(3-2*({p})))"
    elif ease == "in":
        progress = f"pow({p},2)"
    elif ease == "out":
        progress = f"(1-pow(1-{p},2))"
    else:
        progress = p

    zoom = f"{zoom_from}+({zoom_to}-{zoom_from})*{progress}"
    centre_x = "iw/2-(iw/zoom/2)"
    centre_y = "ih/2-(ih/zoom/2)"

    if pan == "right":
        x_expr, y_expr = f"(iw-iw/zoom)*{progress}", centre_y
    elif pan == "left":
        x_expr, y_expr = f"(iw-iw/zoom)*(1-{progress})", centre_y
    elif pan == "down":
        x_expr, y_expr = centre_x, f"(ih-ih/zoom)*{progress}"
    elif pan == "up":
        x_expr, y_expr = centre_x, f"(ih-ih/zoom)*(1-{progress})"
    else:
        x_expr, y_expr = centre_x, centre_y

    sw, sh = tw * upscale, th * upscale
    chain = [
        f"scale={sw}:{sh}:force_original_aspect_ratio=increase:flags=lanczos",
        f"crop={sw}:{sh}",
        f"zoompan=z='{zoom}':x='{x_expr}':y='{y_expr}':d={frames}:s={tw}x{th}:fps={fps}",
    ]
    if grain > 0:
        chain.append(f"noise=alls={grain}:allf=t+u")
    if vignette:
        chain.append("vignette=PI/5")
    chain.append("format=yuv420p")
    return ",".join(chain), frames


def render_clip(
    image: str | Path,
    out: str | Path,
    duration: float,
    size: tuple[int, int] = (1080, 1920),
    fps: int = 30,
    zoom_from: float = 1.0,
    zoom_to: float = 1.06,
    pan: str = "none",
    ease: str = "smooth",
    upscale: int = 3,
    grain: int = 0,
    vignette: bool = False,
    crf: int = 20,
    preset: str = "medium",
    dry: bool = False,
) -> Path:
    """Render one still to one clip. Returns the output path."""
    image = Path(image)
    out = Path(out)
    if not image.exists():
        raise SystemExit(f"image not found: {image}")
    if pan != "none" and max(zoom_from, zoom_to) <= 1.001:
        raise SystemExit(
            "a pan needs zoom above 1.0 so the frame has room to move. "
            "Try --zoom-from 1.10 --zoom-to 1.10"
        )
    if zoom_from < 1.0 or zoom_to < 1.0:
        raise SystemExit("zoom values must be 1.0 or greater")
    if duration <= 0:
        raise SystemExit("duration must be greater than zero")
    if fps < 1:
        raise SystemExit("fps must be at least 1")

    chain, frames = motion_filter(
        size, fps, duration, zoom_from, zoom_to, pan, ease, upscale, grain, vignette
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-hide_banner", "-y", "-i", str(image),
        "-vf", chain,
        "-frames:v", str(frames),
        "-r", str(fps),
        "-an",
        "-c:v", "libx264", "-crf", str(crf), "-preset", preset,
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(out),
    ]
    run(cmd, dry=dry)
    return out


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Render a slow camera move over one still image.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("--image", required=True, help="source still (png, jpg, tif)")
    p.add_argument("--out", required=True, help="output mp4 path")
    p.add_argument("--duration", type=float, required=True, help="seconds of output")
    p.add_argument("--size", type=parse_size, default=(1080, 1920), help="WxH, even numbers")
    p.add_argument("--fps", type=int, default=30, help="constant output frame rate")
    p.add_argument("--zoom-from", type=float, default=1.0, help="size at first frame")
    p.add_argument("--zoom-to", type=float, default=1.06, help="size at last frame")
    p.add_argument("--pan", choices=PAN_CHOICES, default="none", help="lateral move")
    p.add_argument("--ease", choices=EASE_CHOICES, default="smooth", help="speed curve")
    p.add_argument("--upscale", type=int, default=3, help="oversample factor before the move")
    p.add_argument("--grain", type=int, default=0, help="noise strength, 0 to 20, 0 is off")
    p.add_argument("--vignette", action="store_true", help="add a gentle vignette")
    p.add_argument("--crf", type=int, default=20, help="x264 quality, lower is better")
    p.add_argument("--preset", default="medium", help="x264 preset")
    p.add_argument("--dry-run", action="store_true", help="print the ffmpeg command only")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    out = render_clip(
        image=args.image, out=args.out, duration=args.duration, size=args.size,
        fps=args.fps, zoom_from=args.zoom_from, zoom_to=args.zoom_to, pan=args.pan,
        ease=args.ease, upscale=args.upscale, grain=args.grain, vignette=args.vignette,
        crf=args.crf, preset=args.preset, dry=args.dry_run,
    )
    if args.dry_run:
        return 0
    info = probe_video(out)
    stream = info["streams"][0]
    print(f"wrote {out}")
    print(f"  {stream['width']}x{stream['height']}  "
          f"r_frame_rate {stream['r_frame_rate']}  avg {stream['avg_frame_rate']}  "
          f"duration {float(info['format']['duration']):.3f}s  "
          f"size {int(info['format']['size'])/1e6:.1f} MB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
