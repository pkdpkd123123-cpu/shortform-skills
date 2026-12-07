#!/usr/bin/env python3
"""Extract frames from a short-form video so an LLM can read its on-screen text.

Saves frames at fixed early timestamps (where title cards live) and at scene
changes, then prints a JSON manifest to stdout. Standard library + ffmpeg only.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys

DEFAULT_TIMES = "0.2,0.8,1.5,3"


def fail(msg, code=1):
    print(json.dumps({"error": msg}), file=sys.stdout)
    sys.exit(code)


def probe_duration(video):
    """Return the video duration in seconds, or None if ffprobe can't tell."""
    if not shutil.which("ffprobe"):
        return None
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", video],
        capture_output=True, text=True,
    )
    try:
        return float(out.stdout.strip())
    except ValueError:
        return None


def grab_frame(video, t, path):
    result = subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", video,
         "-frames:v", "1", "-q:v", "2", path],
        capture_output=True, text=True,
    )
    return result.returncode == 0 and os.path.exists(path)


def scene_frames(video, out_dir, threshold, limit):
    """Save frames where the picture changes more than `threshold`."""
    pattern = os.path.join(out_dir, "scene_%03d.jpg")
    result = subprocess.run(
        ["ffmpeg", "-v", "info", "-y", "-i", video,
         "-vf", f"select='gt(scene,{threshold})',showinfo",
         "-vsync", "vfr", "-frames:v", str(limit), "-q:v", "2", pattern],
        capture_output=True, text=True,
    )
    times = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", result.stderr)]
    frames = []
    for i, t in enumerate(times, start=1):
        path = pattern % i
        if os.path.exists(path):
            frames.append({"file": path, "t": round(t, 2), "kind": "scene"})
    return frames


def parse_times(raw):
    try:
        times = sorted({float(x) for x in raw.split(",") if x.strip()})
    except ValueError:
        fail(f"--times must be comma-separated numbers, got: {raw}")
    if any(t < 0 for t in times):
        fail("--times values must be >= 0")
    return times


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video", help="path to a local video file")
    p.add_argument("--out", default="frames", help="folder to write frames to")
    p.add_argument("--times", default=DEFAULT_TIMES,
                   help=f"fixed timestamps in seconds (default {DEFAULT_TIMES})")
    p.add_argument("--scene", type=float, default=0.3,
                   help="scene-change threshold 0-1 (default 0.3)")
    p.add_argument("--max-scene", type=int, default=12,
                   help="max scene-change frames to keep (default 12)")
    p.add_argument("--no-scene", action="store_true",
                   help="only save the fixed timestamps")
    args = p.parse_args(argv)

    if not shutil.which("ffmpeg"):
        fail("ffmpeg not found. Install it: brew install ffmpeg | apt install ffmpeg | winget install ffmpeg")
    if not os.path.isfile(args.video):
        fail(f"video not found: {args.video}")
    if not 0 < args.scene < 1:
        fail("--scene must be between 0 and 1")

    os.makedirs(args.out, exist_ok=True)
    duration = probe_duration(args.video)
    frames = []

    for t in parse_times(args.times):
        if duration is not None and t >= duration:
            continue
        path = os.path.join(args.out, f"fixed_{t:06.2f}s.jpg")
        if grab_frame(args.video, t, path):
            frames.append({"file": path, "t": t, "kind": "fixed"})

    if not args.no_scene and args.max_scene > 0:
        frames.extend(scene_frames(args.video, args.out, args.scene, args.max_scene))

    if not frames:
        fail("no frames could be extracted; is this a valid video file?")

    frames.sort(key=lambda f: (f["t"], f["kind"]))
    print(json.dumps({
        "video": args.video,
        "duration": round(duration, 2) if duration is not None else None,
        "frames": frames,
    }, indent=2))


if __name__ == "__main__":
    main()
