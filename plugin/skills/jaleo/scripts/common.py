"""Shared helpers for the jaleo scripts: load a cue sheet, run ffmpeg and ffprobe."""
import json
import subprocess
import sys
from pathlib import Path


def die(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def run(args, capture=False):
    try:
        r = subprocess.run(args, check=True, text=True, capture_output=capture)
    except FileNotFoundError:
        die(f"{args[0]} not found: install ffmpeg (it brings ffprobe)")
    except subprocess.CalledProcessError as e:
        die(f"{args[0]} failed:\n{(e.stderr or '')[-2000:]}")
    return r.stdout if capture else None


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], capture=True)
    return float(out.strip())


def load(cues_path):
    p = Path(cues_path).resolve()
    if not p.exists():
        die(f"no cue sheet at {p}")
    sheet = json.loads(p.read_text())
    sheet["_dir"] = p.parent
    video = p.parent / sheet.get("video", "")
    if not video.is_file():
        die(f"video not found: {video}")
    sheet["_video"] = video
    sheet["_length"] = float(sheet.get("length") or duration(video))
    return sheet


def path_of(sheet, rel):
    return (sheet["_dir"] / rel).resolve()


def output_of(sheet):
    """Where the mix goes: "out" when given, else a new file next to the video."""
    if sheet.get("out"):
        return path_of(sheet, sheet["out"])
    v = sheet["_video"]
    return v.with_name(v.stem + "-jaleo" + v.suffix)


def stderr_of(args):
    """Run ffmpeg for a report it prints on stderr (volumedetect, showinfo)."""
    try:
        r = subprocess.run(args, text=True, capture_output=True)
    except FileNotFoundError:
        die(f"{args[0]} not found: install ffmpeg")
    if r.returncode:
        die(f"{args[0]} failed:\n{r.stderr[-2000:]}")
    return r.stderr


def peak_db(path, extra=()):
    import re
    err = stderr_of(["ffmpeg", "-hide_banner", *extra, "-i", str(path), "-af", "volumedetect", "-f", "null", "-"])
    m = re.search(r"max_volume: (-?[\d.]+) dB", err)
    mean = re.search(r"mean_volume: (-?[\d.]+) dB", err)
    if not m:
        die(f"could not read the level of {path}")
    return float(m.group(1)), float(mean.group(1)) if mean else None
