"""Find the beats of a video that has no timeline: python3 scripts/beats.py <video> [--threshold 0.1] [--every 1] [--sheet out.jpg]

Prints scene changes as JSON (changes closer than 0.5 s are merged into one) and writes
a storyboard: one frame every N seconds, left to right and top to bottom, 8 per row.
Animated videos change softly, so read the storyboard as well as the scene list.
"""
import argparse
import json
import re
from pathlib import Path
from common import duration, run, stderr_of

ap = argparse.ArgumentParser()
ap.add_argument("video")
ap.add_argument("--threshold", type=float, default=0.1)
ap.add_argument("--every", type=float, default=1.0)
ap.add_argument("--sheet")
a = ap.parse_args()
length = duration(a.video)
err = stderr_of(["ffmpeg", "-hide_banner", "-i", a.video, "-vf", f"select='gt(scene,{a.threshold})',showinfo", "-an", "-f", "null", "-"])
scenes = []
for t in (float(x) for x in re.findall(r"pts_time:([\d.]+)", err)):
    if not scenes or t - scenes[-1] > 0.5:
        scenes.append(round(t, 2))
frames = int(length // a.every) + 1
cols = 8
rows = (frames + cols - 1) // cols
sheet = a.sheet or str(Path(a.video).with_suffix(".storyboard.jpg"))
run(["ffmpeg", "-hide_banner", "-v", "error", "-y", "-i", a.video, "-vf",
     f"fps=1/{a.every},scale=320:-2,tile={cols}x{rows}", "-frames:v", "1", sheet])
print(json.dumps({"length": round(length, 2), "scenes": scenes, "storyboard": sheet,
                  "storyboard_frames": f"one every {a.every} s from 0, {cols} per row"}, indent=1))
