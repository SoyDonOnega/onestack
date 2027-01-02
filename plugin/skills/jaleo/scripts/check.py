"""Check a cue sheet: python3 scripts/check.py <cues.json> [--after]

Before mixing: one meaning per sound, one name per file, cues inside the video,
credits for every file and music at least as long as the video.
With --after: the mixed file has audio as long as the picture, peaks under the
ceiling and music well under the effects.
Exits 1 when something must be fixed.
"""
import hashlib
import sys
from common import duration, load, output_of, path_of, peak_db, run

args = [x for x in sys.argv[1:] if not x.startswith("--")]
if len(args) != 1:
    print("usage: check.py <cues.json> [--after]", file=sys.stderr)
    sys.exit(2)
s = load(args[0])
T = s["_length"]
sounds, cues = s.get("sounds", {}), s.get("cues", [])
problems, notes = [], []

if "--after" not in sys.argv:
    by_meaning, by_hash = {}, {}
    for name, d in sounds.items():
        m = (d.get("means") or "").strip().lower()
        if not m:
            problems.append(f"sound '{name}' has no meaning")
        by_meaning.setdefault(m, []).append(name)
        if "file" in d:
            f = path_of(s, d["file"])
            if not f.is_file():
                problems.append(f"sound '{name}': file not found ({d['file']})")
                continue
            h = hashlib.sha1(f.read_bytes()).hexdigest()
            by_hash.setdefault(h, []).append(name)
        elif not d.get("synth"):
            problems.append(f"sound '{name}' needs a file or a synth")
    for m, names in by_meaning.items():
        if m and len(names) > 1:
            notes.append(f"meaning '{m}' has {len(names)} sounds ({', '.join(names)}): fine only if they are layered on purpose")
    for names in by_hash.values():
        if len(names) > 1:
            problems.append(f"one file under several names: {', '.join(names)} (a sound may carry one meaning only)")
    for c in cues:
        if c.get("sound") not in sounds:
            problems.append(f"cue at {c.get('t')} s: unknown sound '{c.get('sound')}'")
        if not 0 <= float(c.get("t", -1)) < T:
            problems.append(f"cue at {c.get('t')} s is outside the video (0 to {T:.2f} s)")
    used = {c.get("sound") for c in cues}
    for name in sounds:
        if name not in used:
            notes.append(f"sound '{name}' is never used")
    credited = {c.get("file") for c in s.get("credits", [])}
    for name, d in sounds.items():
        if "file" in d and d["file"] not in credited:
            problems.append(f"no credit for {d['file']} ('{name}')")
    for c in s.get("credits", []):
        if c.get("attribution"):
            notes.append(f"credit required in the description: {c.get('title', c.get('file'))} by {c.get('author', '?')} ({c.get('licence', '?')})")
    music = s.get("music")
    if music:
        f = path_of(s, music["file"])
        if not f.is_file():
            problems.append(f"music file not found ({music['file']})")
        elif duration(f) < T:
            problems.append(f"music is {duration(f):.1f} s, shorter than the video ({T:.1f} s): it would stop early")
        if music["file"] not in credited:
            problems.append(f"no credit for the music ({music['file']})")
else:
    out = output_of(s)
    if not out.is_file():
        print(f"fix: no mixed file at {out}: run mix.py first")
        sys.exit(1)
    info = run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "csv=p=0", str(out)], capture=True)
    streams = dict(line.split(",")[:2] for line in info.strip().splitlines() if line.count(",") >= 1)
    if "audio" not in streams:
        problems.append("the mixed file has no audio")
    else:
        v, a_ = float(streams.get("video", T)), float(streams["audio"])
        if abs(v - a_) > 0.05:
            problems.append(f"audio is {a_:.2f} s and picture {v:.2f} s")
        peak, mean = peak_db(out)
        ceiling = 20 * __import__("math").log10(float(s.get("limit", 0.85)))
        if peak > ceiling + 0.5:
            problems.append(f"peak {peak} dB is over the limiter ceiling ({ceiling:.1f} dB)")
        notes.append(f"peak {peak} dB, mean {mean} dB")
        music = s.get("music")
        if music and cues:
            first = min(float(c["t"]) for c in cues)
            if first > 1.5:
                _, mmean = peak_db(out, ["-ss", "0.5", "-t", str(min(first - 0.6, 3))])
                notes.append(f"music alone (before the first cue): mean {mmean} dB")
                if mmean is not None and mean is not None and mmean > mean - 10:
                    problems.append("the music is close to the level of the whole mix: lower music.db")

for n in notes:
    print(f"note: {n}")
for p in problems:
    print(f"fix: {p}")
print("ok" if not problems else f"{len(problems)} to fix")
sys.exit(1 if problems else 0)
