#!/usr/bin/env python3
"""Normalise an audio track and encode it as a mono mp3.

Two pass loudness normalisation: measure, then apply the measurement. That is what
keeps a track at its target without squashing the dynamics, and it is why one pass
with a guessed gain pumps.

Examples
    # voice over for a short video
    python3 audio_to_mp3.py --input voice.wav --out audio/voice.mp3 --lufs -16

    # quiet bed for a long piece, trimmed and faded
    python3 audio_to_mp3.py --input bed.wav --out audio/bed.mp3 \
        --lufs -20 --trim-start 2 --fade-in 3 --fade-out 20

Requires ffmpeg and ffprobe on PATH. Standard library only.
"""

from __future__ import annotations

import argparse
import json
import shlex
import subprocess
import sys
from pathlib import Path


def run(cmd: list[str], dry: bool = False, capture: bool = False) -> str:
    if dry:
        print(shlex.join(cmd))
        return ""
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        tail = proc.stderr.strip().splitlines()[-25:]
        sys.stderr.write("\n".join(tail) + "\n")
        raise SystemExit(f"command failed with exit {proc.returncode}: {cmd[0]}")
    return proc.stderr if capture else proc.stdout


def probe_duration(path: Path) -> float:
    out = run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=nw=1:nk=1", str(path),
    ])
    try:
        return float(out.strip())
    except ValueError:
        raise SystemExit(f"could not read a duration from {path}")


def measure(path: Path, lufs: float, tp: float, lra: float) -> dict:
    """Run loudnorm in analysis mode and return its JSON block."""
    stderr = run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
        "-af", f"loudnorm=I={lufs}:TP={tp}:LRA={lra}:print_format=json",
        "-f", "null", "-",
    ], capture=True)
    marker = stderr.find('"input_i"')
    if marker == -1:
        raise SystemExit("could not read loudness measurements from ffmpeg")
    start = stderr.rfind("{", 0, marker)
    depth = 0
    in_string = False
    escaped = False
    for pos in range(start, len(stderr)):
        ch = stderr[pos]
        if in_string:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
            continue
        if ch == '"':
            in_string = True
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return json.loads(stderr[start:pos + 1])
    raise SystemExit("could not read loudness measurements from ffmpeg")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Normalise loudness and encode mono mp3.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("--input", required=True, help="source audio or video")
    p.add_argument("--out", required=True, help="output mp3 path")
    p.add_argument("--lufs", type=float, default=-16.0, help="integrated loudness target")
    p.add_argument("--tp", type=float, default=-1.5, help="true peak ceiling in dBTP")
    p.add_argument("--lra", type=float, default=11.0, help="loudness range target")
    p.add_argument("--rate", type=int, default=44100, help="sample rate")
    p.add_argument("--bitrate", default="128k", help="mp3 bitrate")
    p.add_argument("--channels", type=int, default=1, choices=(1, 2), help="1 is mono")
    p.add_argument("--trim-start", type=float, default=0.0, help="seconds to cut from the start")
    p.add_argument("--trim-end", type=float, default=0.0, help="seconds to cut from the end")
    p.add_argument("--fade-in", type=float, default=0.0, help="seconds")
    p.add_argument("--fade-out", type=float, default=0.0, help="seconds")
    p.add_argument("--no-normalize", action="store_true", help="encode without loudness work")
    p.add_argument("--dry-run", action="store_true", help="print ffmpeg commands only")
    args = p.parse_args(argv)

    source = Path(args.input)
    out = Path(args.out)
    if not source.exists():
        raise SystemExit(f"input not found: {source}")

    total = probe_duration(source)
    length = total - args.trim_start - args.trim_end
    if length <= 0:
        raise SystemExit(f"trim leaves no audio: source is {total:.2f}s")
    if args.fade_in + args.fade_out > length:
        raise SystemExit("fades are longer than the remaining audio")

    filters = []
    if args.fade_in > 0:
        filters.append(f"afade=t=in:st=0:d={args.fade_in}")
    if args.fade_out > 0:
        start = length - args.fade_out
        filters.append(f"afade=t=out:st={start:.3f}:d={args.fade_out}")

    measured = {}
    if not args.no_normalize:
        measured = measure(source, args.lufs, args.tp, args.lra)
        filters.append(
            f"loudnorm=I={args.lufs}:TP={args.tp}:LRA={args.lra}"
            f":measured_I={measured['input_i']}:measured_TP={measured['input_tp']}"
            f":measured_LRA={measured['input_lra']}:measured_thresh={measured['input_thresh']}"
            f":offset={measured['target_offset']}:linear=true:print_format=summary"
        )

    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-hide_banner", "-y"]
    if args.trim_start > 0:
        cmd += ["-ss", f"{args.trim_start:.3f}"]
    cmd += ["-t", f"{length:.3f}", "-i", str(source)]
    if filters:
        cmd += ["-af", ",".join(filters)]
    cmd += [
        "-vn", "-ac", str(args.channels), "-ar", str(args.rate),
        "-c:a", "libmp3lame", "-b:a", args.bitrate,
        "-map_metadata", "-1", str(out),
    ]
    run(cmd, dry=args.dry_run)
    if args.dry_run:
        return 0

    print(f"wrote {out}")
    print(f"  {length:.2f}s  {args.channels} channel(s)  {args.rate} Hz  "
          f"{out.stat().st_size/1e6:.2f} MB")
    if measured:
        print(f"  in:  I {measured['input_i']} LUFS  TP {measured['input_tp']} dBTP  "
              f"LRA {measured['input_lra']} LU")
        check = measure(out, args.lufs, args.tp, args.lra)
        print(f"  out: I {check['input_i']} LUFS  TP {check['input_tp']} dBTP  "
              f"LRA {check['input_lra']} LU   (target {args.lufs} / {args.tp})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
