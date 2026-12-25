"""Prepare a clip: python3 scripts/prep.py <in> <out.opus> [--start S] [--end E] [--peak -1]

Trims it, peak-normalises it (default -1 dB) and saves it as .opus at 48 kHz.
"""
import argparse
from common import die, peak_db, run

ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("out")
ap.add_argument("--start", type=float, default=0)
ap.add_argument("--end", type=float)
ap.add_argument("--peak", type=float, default=-1.0)
a = ap.parse_args()
if not a.out.endswith(".opus"):
    die("the output must be an .opus file")
trim = ["-ss", str(a.start)] + (["-to", str(a.end)] if a.end else [])
peak, _ = peak_db(a.src, trim)
gain = a.peak - peak
run(["ffmpeg", "-hide_banner", "-v", "error", "-y", *trim, "-i", a.src, "-af", f"volume={gain:.2f}dB",
     "-ar", "48000", "-c:a", "libopus", "-b:a", "96k", a.out])
print(f"{a.out}: peak {a.peak} dB (gain {gain:+.1f} dB)")
