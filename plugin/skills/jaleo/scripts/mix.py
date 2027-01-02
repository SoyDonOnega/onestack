"""Turn a cue sheet into the video's audio: python3 scripts/mix.py <cues.json>

Keeps the picture as it is, replaces any audio and writes the result to a new file,
<video>-jaleo, next to the video (or to "out"). The video is not changed. Run it again
after every new export of the picture.
"""
import os
import sys
from common import die, load, output_of, path_of, run

RATE = 48000


def mallet(f):
    # A sine with two quiet overtones and a fast decay, like a mallet on wood.
    e = (f"(0.6*sin(2*PI*{f}*t)*exp(-5*t)+0.25*sin(4*PI*{f}*t)*exp(-8*t)"
         f"+0.1*sin(6*PI*{f}*t)*exp(-12*t))*min(1\\,t*200)")
    return f"aevalsrc='{e}|{e}':s={RATE}:d=1.4,"


def main():
    if len(sys.argv) != 2:
        die("usage: mix.py <cues.json>")
    s = load(sys.argv[1])
    T = s["_length"]
    sounds = s.get("sounds", {})
    cues = s.get("cues", [])
    for c in cues:
        if c["sound"] not in sounds:
            die(f"cue at {c['t']} s uses '{c['sound']}', which is not in sounds")
    files = [n for n in sounds if "file" in sounds[n] and any(c["sound"] == n for c in cues)]
    args = ["ffmpeg", "-hide_banner", "-v", "error", "-y", "-i", str(s["_video"])]
    for n in files:
        args += ["-i", str(path_of(s, sounds[n]["file"]))]
    music = s.get("music")
    if music:
        args += ["-i", str(path_of(s, music["file"]))]

    graph, labels = [], []

    def place(src, c):
        chain = []
        ss, d = c.get("ss", 0), c.get("d")
        if ss or d:
            chain += [f"atrim={ss}" + (f":{ss + d}" if d else ""), "asetpts=PTS-STARTPTS"]
        if d:
            chain.append(f"afade=t=out:st={max(0, d - 0.08)}:d=0.08")
        if c.get("rate"):
            chain += [f"asetrate={round(RATE * c['rate'])}", f"aresample={RATE}"]
        ms = round(c["t"] * 1000)
        chain += [f"volume={c.get('db', 0)}dB", f"adelay={ms}|{ms}"]
        graph.append(f"{src}{','.join(chain)}[c{len(labels)}]")
        labels.append(f"[c{len(labels)}]")

    for j, n in enumerate(files):
        mine = [c for c in cues if c["sound"] == n]
        outs = "".join(f"[s{j}_{k}]" for k in range(len(mine)))
        graph.append(f"[{j + 1}:a]aformat=sample_rates={RATE}:channel_layouts=stereo,asplit={len(mine)}{outs}")
        for k, c in enumerate(mine):
            place(f"[s{j}_{k}]", c)
    for c in cues:
        if sounds[c["sound"]].get("synth"):
            if "f" not in c:
                die(f"synth cue at {c['t']} s needs f (pitch in Hz)")
            place(mallet(c["f"]), {k: v for k, v in c.items() if k not in ("ss", "d")})
    if not labels:
        die("no cues to mix")
    graph.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0[cues]")
    # Silence as long as the video under the cues: without it, a late first cue cuts the audio short.
    graph.append(f"anullsrc=r={RATE}:cl=stereo,atrim=0:{T}[base]")
    graph.append("[base][cues]amix=inputs=2:normalize=0:duration=longest[sfx]")
    if music:
        fi, fo = music.get("fade_in", 2), music.get("fade_out", 2)
        graph.append(f"[{len(files) + 1}:a]aformat=sample_rates={RATE}:channel_layouts=stereo,atrim=0:{T},asetpts=PTS-STARTPTS,"
                     f"volume={music.get('db', -34)}dB,afade=t=in:d={fi},afade=t=out:st={T - fo}:d={fo}[music]")
        graph.append("[music][sfx]amix=inputs=2:normalize=0:duration=longest[mix]")
    else:
        graph.append("[sfx]anull[mix]")
    graph.append(f"[mix]apad,atrim=0:{T},volume={s.get('gain_db', 8)}dB,alimiter=limit={s.get('limit', 0.85)}:level=false[out]")

    out = output_of(s)
    tmp = out.with_name(out.stem + ".jaleo-tmp" + out.suffix)
    args += ["-filter_complex", ";".join(graph), "-map", "0:v", "-map", "[out]", "-c:v", "copy",
             "-c:a", "aac", "-b:a", "160k", "-ar", str(RATE), "-t", str(T),
             "-map_chapters", "-1", "-dn", "-movflags", "+faststart", str(tmp)]
    run(args)
    os.replace(tmp, out)
    meanings = len({sounds[c['sound']]['means'] for c in cues})
    print(f"{out}: {len(cues)} cues, {meanings} meanings" + (f", music at {music.get('db', -34)} dB" if music else ", no music"))


if __name__ == "__main__":
    main()
