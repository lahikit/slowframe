#!/usr/bin/env python3
"""Render a shot list to a finished video.

Two passes. First every shot is rendered to its own clip in a work directory, with a
cache so an unchanged shot is not re-rendered. Then the clips are joined, either by
stream copy (no crossfade) or with a single re-encode through xfade. Audio is muxed last.

The shot list is JSON; see examples/shotlist.example.json for the format.

Examples
    python3 sequence_to_video.py --shotlist examples/shotlist.example.json \
        --out out/spot.mp4 --workdir work/spot

    # re-render only shots 4 and 7, then join everything
    python3 sequence_to_video.py --shotlist spot.json --out out/spot.mp4 --only 4,7

Requires ffmpeg and ffprobe on PATH. Standard library only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shlex
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from kenburns import parse_size, probe_duration, probe_video, render_clip, run
except ImportError:  # pragma: no cover
    raise SystemExit("kenburns.py must sit next to this script")


DEFAULTS = {
    "size": "1080x1920",
    "fps": 30,
    "crf": 20,
    "preset": "medium",
    "upscale": 3,
    "crossfade": 0.0,
    "audio": None,
}


def load_shotlist(path: Path) -> dict:
    try:
        data = json.loads(path.read_text())
    except FileNotFoundError:
        raise SystemExit(f"shot list not found: {path}")
    except json.JSONDecodeError as exc:
        raise SystemExit(f"shot list is not valid JSON: {exc}")
    if not isinstance(data, dict) or not data.get("shots"):
        raise SystemExit("shot list needs a non empty \"shots\" array")
    return data


def normalise(data: dict, base: Path) -> tuple[dict, list[dict]]:
    """Fill defaults and resolve image paths against the shot list's own folder."""
    settings = {k: data.get(k, v) for k, v in DEFAULTS.items()}
    shots = []
    for i, raw in enumerate(data["shots"], start=1):
        if "image" not in raw:
            raise SystemExit(f"shot {i} has no \"image\"")
        image = Path(raw["image"])
        if not image.is_absolute():
            image = (base / image).resolve()
        shot = {
            "index": i,
            "image": str(image),
            "duration": float(raw.get("duration", 3.0)),
            "zoom_from": float(raw.get("zoom_from", 1.0)),
            "zoom_to": float(raw.get("zoom_to", 1.06)),
            "pan": raw.get("pan", "none"),
            "ease": raw.get("ease", "smooth"),
            "grain": int(raw.get("grain", 0)),
            "vignette": bool(raw.get("vignette", False)),
            "note": raw.get("note", ""),
        }
        if shot["duration"] <= 0:
            raise SystemExit(f"shot {i} needs a duration above zero")
        shots.append(shot)
    return settings, shots


def shot_key(shot: dict, settings: dict) -> str:
    payload = {k: v for k, v in shot.items() if k != "note"}
    payload["size"] = settings["size"]
    payload["fps"] = settings["fps"]
    payload["crf"] = settings["crf"]
    payload["preset"] = settings["preset"]
    payload["upscale"] = settings["upscale"]
    return hashlib.sha1(json.dumps(payload, sort_keys=True).encode()).hexdigest()[:16]


def render_shots(shots, settings, workdir: Path, rebuild: bool, only: set[int], dry: bool) -> list[Path]:
    workdir.mkdir(parents=True, exist_ok=True)
    manifest_path = workdir / "manifest.json"
    manifest = {}
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text())
        except json.JSONDecodeError:
            manifest = {}

    clips: list[Path] = []
    for shot in shots:
        index = shot["index"]
        name = f"clip_{index:03d}.mp4"
        clip = workdir / name
        clips.append(clip)
        key = shot_key(shot, settings)
        cached = (
            not rebuild
            and manifest.get(str(index), {}).get("key") == key
            and clip.exists()
            and clip.stat().st_size > 0
        )
        if only and index not in only:
            continue
        if cached:
            print(f"shot {index:>3}  reuse  {name}")
            continue
        print(f"shot {index:>3}  render {name}  {shot['duration']:.2f}s  "
              f"zoom {shot['zoom_from']:.3f}->{shot['zoom_to']:.3f}  pan {shot['pan']}")
        render_clip(
            image=shot["image"], out=clip, duration=shot["duration"],
            size=parse_size(settings["size"]), fps=int(settings["fps"]),
            zoom_from=shot["zoom_from"], zoom_to=shot["zoom_to"], pan=shot["pan"],
            ease=shot["ease"], upscale=int(settings["upscale"]), grain=shot["grain"],
            vignette=shot["vignette"], crf=int(settings["crf"]), preset=settings["preset"],
            dry=dry,
        )
        manifest[str(index)] = {"key": key, "file": name}

    if not dry:
        manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    return clips


def join_copy(clips: list[Path], out: Path, dry: bool) -> None:
    listing = out.parent / "concat_list.txt"
    lines = [f"file '{c.resolve().as_posix()}'" for c in clips]
    if not dry:
        listing.write_text("\n".join(lines) + "\n")
    run([
        "ffmpeg", "-hide_banner", "-y", "-f", "concat", "-safe", "0",
        "-i", str(listing), "-c", "copy", "-movflags", "+faststart", str(out),
    ], dry=dry)


def join_xfade(clips: list[Path], out: Path, crossfade: float, settings: dict, dry: bool) -> None:
    durations = [probe_duration(c) for c in clips]
    shortest = min(durations)
    if crossfade >= shortest:
        raise SystemExit(
            f"crossfade of {crossfade}s is too long for the shortest clip ({shortest:.2f}s)"
        )
    parts = [f"[{i}:v]settb=AVTB,setpts=PTS-STARTPTS[v{i}]" for i in range(len(clips))]
    offset = durations[0] - crossfade
    previous = "v0"
    for i in range(1, len(clips)):
        label = f"x{i}"
        parts.append(
            f"[{previous}][v{i}]xfade=transition=fade:duration={crossfade:.3f}:"
            f"offset={offset:.6f}[{label}]"
        )
        previous = label
        offset += durations[i] - crossfade
    cmd = ["ffmpeg", "-hide_banner", "-y"]
    for clip in clips:
        cmd += ["-i", str(clip)]
    cmd += [
        "-filter_complex", ";".join(parts),
        "-map", f"[{previous}]",
        "-r", str(int(settings["fps"])),
        "-c:v", "libx264", "-crf", str(int(settings["crf"])),
        "-preset", str(settings["preset"]),
        "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        str(out),
    ]
    run(cmd, dry=dry)


def mux_audio(video: Path, audio: Path, out: Path, dry: bool) -> None:
    if not audio.exists():
        raise SystemExit(f"audio not found: {audio}")
    if not dry:
        video_duration = probe_duration(video)
        audio_duration = probe_duration(audio)
        gap = audio_duration - video_duration
        if abs(gap) > 1.0:
            print(f"warning: audio is {gap:+.2f}s against the picture. "
                  f"Trim the audio, or adjust the shot list, before publishing.")
    run([
        "ffmpeg", "-hide_banner", "-y",
        "-i", str(video), "-i", str(audio),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-shortest", "-movflags", "+faststart", str(out),
    ], dry=dry)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Render a JSON shot list to a finished video.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("--shotlist", required=True, help="path to the shot list JSON")
    p.add_argument("--out", required=True, help="final mp4 path")
    p.add_argument("--workdir", default=None, help="where per shot clips live (default: out folder/work)")
    p.add_argument("--only", default="", help="comma separated shot numbers to (re)render, e.g. 4,7")
    p.add_argument("--rebuild", action="store_true", help="ignore the clip cache")
    p.add_argument("--crossfade", type=float, default=None, help="seconds of crossfade between shots")
    p.add_argument("--audio", default=None, help="audio file to mux, overrides the shot list")
    p.add_argument("--no-audio", action="store_true", help="ignore any audio setting")
    p.add_argument("--dry-run", action="store_true", help="print ffmpeg commands only")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    shotlist_path = Path(args.shotlist)
    data = load_shotlist(shotlist_path)
    settings, shots = normalise(data, shotlist_path.parent)
    if args.crossfade is not None:
        settings["crossfade"] = args.crossfade
    if args.no_audio:
        settings["audio"] = None
    elif args.audio:
        settings["audio"] = args.audio
    if settings["audio"] and not Path(settings["audio"]).is_absolute():
        settings["audio"] = str((shotlist_path.parent / settings["audio"]).resolve())

    out = Path(args.out)
    workdir = Path(args.workdir) if args.workdir else out.parent / "work"
    only = {int(x) for x in args.only.split(",") if x.strip()}

    clips = render_shots(shots, settings, workdir, args.rebuild, only, args.dry_run)
    if only:
        print(f"rendered {len(only)} shot(s) into {workdir}. Run again without --only to join.")
        return 0

    missing = [c for c in clips if not c.exists()]
    if missing and not args.dry_run:
        raise SystemExit(f"missing clips, cannot join: {[str(m) for m in missing]}")

    silent = workdir / "joined_silent.mp4"
    crossfade = float(settings["crossfade"] or 0)
    if crossfade > 0:
        join_xfade(clips, silent, crossfade, settings, args.dry_run)
    else:
        join_copy(clips, silent, args.dry_run)

    out.parent.mkdir(parents=True, exist_ok=True)
    if settings["audio"]:
        mux_audio(silent, Path(settings["audio"]), out, args.dry_run)
    elif args.dry_run:
        print(f"mv {silent} {out}")
    else:
        silent.replace(out)

    if args.dry_run:
        return 0
    info = probe_video(out)
    stream = info["streams"][0]
    print(f"wrote {out}")
    print(f"  {stream['width']}x{stream['height']}  {stream['r_frame_rate']}  "
          f"{float(info['format']['duration']):.2f}s  "
          f"{int(info['format']['size'])/1e6:.1f} MB  {len(clips)} shots")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
