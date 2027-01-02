---
name: jaleo
description: >-
  Only when the user types /jaleo or asks for the jaleo skill by name, never on your own initiative. Adds sound to a finished video: a meaning map of its beats, one sound per meaning, free
  sources (CC0 first, synthesized when nothing fits), cues timed from the video's own data
  and a mix that runs again after every new export. Use when the user runs /jaleo {video}
  [notes], or asks to add sound effects or music to a video they made.
license: MIT
compatibility: ffmpeg and ffprobe on PATH, Python 3.10+, network to fetch sounds
argument-hint: "<video> [notes]"
---

# Jaleo

Gives a finished video a soundtrack that tells the same story as the picture. Each sound means one thing, the music (if any) stays under everything, the sources are free and the whole mix lives in a cue sheet that a script turns into the final file, as many times as needed. It does not edit the picture, write or generate music, or fetch anything without the user's yes.
Paths in this file are relative to the skill root (the folder that contains this SKILL.md).

## When invoked

1. **Find the video and its source.** The argument is the video (MP4 or MOV). Look next to it for what produced it: an HTML motion with a timeline, an edit list, a script with timings. Note its length with `ffprobe`. No video given: ask once.
2. **Read it as a story.** List the beats: time, what happens on screen and what it means for the viewer ("the agent answers", "the note changes look", "the end"). Take times from the source data when there is one (start times in the timeline). Without a source, run `scripts/beats.py <video>` for scene changes and a storyboard (one frame a second), then read the frames: animated videos change softly and show few scene changes. Write meanings, not events: "a text appears" is an event, "you send a request" is a meaning.
3. **Build the meaning map.** Group beats that share a meaning. One meaning gets one sound; repeats of it vary only in pitch or speed (steps, a list filling up). A sound never serves two meanings. Decide on music: none, or a quiet bed (default −34 dB under the effects, fades in and out, runs to the last frame). Read `references/meanings.md` for the method and a starting palette.
4. **Show the map and wait.** Present a table: meaning, beats (times), the kind of sound, music yes or no. Change it with the user until they say yes. Nothing is fetched before that.
5. **Find the sounds.** For each meaning, look for candidates in free libraries (`references/sources.md`), CC0 first. Before any download, ask with file name, source page and size. When nothing fits a meaning, synthesize it with a note cue (a soft mallet tone at a given pitch). A series of notes or a chord can carry a meaning of its own (a climb, a reveal). Put each download in its own new folder.
6. **Prepare the clips.** Run `scripts/prep.py` on each file: trim to the useful part, peak-normalise to −1 dB, save as an `.opus` file in a `sound/` folder next to the video. One file per sound name.
7. **Write the cue sheet.** Copy `assets/cues.template.json` next to the video as `<video name>.cues.json`. Fill `sounds` (file and meaning for each), `cues` (time, sound, gain and optional start, length, speed or pitch), `music` and `credits` (source and licence of every file).
8. **Check, then mix.** Run `scripts/check.py <cues>`: it stops on two sounds with one meaning, one file under two names, cues past the end, missing credits or music shorter than the video. Fix and run again. Then run `scripts/mix.py <cues>`: it keeps the picture as it is, replaces any audio and writes the result to a new file, `<video name>-jaleo`, next to the video (or to `out`). Never set `out` to the video itself unless the user asks to overwrite it. If the video already has audio that must stay, such as a voice-over, extract it first and add it as a cue. Run `scripts/check.py <cues> --after` for duration, peaks and how loud the music sits.
9. **Listen loop.** Hand the video to the user. Take their notes as changes to the map or to cue gains and times, never as one-off edits to the file. Re-run steps 8 and 9 until they are happy. After a new export of the picture, step 8 alone rebuilds the sound.

## Rules

- One meaning, one sound. A new meaning gets a new sound, even when an old one would fit.
- Times come from data (the source timeline, scene changes) and are confirmed on frames. Never guess a cue by ear alone.
- Music sits well under the effects and never ends before the picture. When in doubt, leave it out.
- Free sources only. Prefer CC0. A file whose licence asks for credit or limits use is named as such in `credits` and shown to the user before it is used.
- Ask before every download (file name, source, size). Never sign up for an account to get a sound.
- Do not loudness-normalise the whole mix: it shortens and pumps the audio. Peak-normalise clips, set gains per cue and let the limiter catch the peaks.
- The cue sheet is the only place timings and gains live. Do not hand-edit the output video.
- Keep the picture stream as it is (copy, no re-encode).
- Answer in the user's language. The cue sheet and credits are in English.

## Output

After each mix, report in a few lines: the video path, its length, the number of cues and meanings, music on or off with its level, the check results and the credits that need attribution, if any.

## Resources

- `scripts/beats.py` — scene changes of a video (JSON) and a storyboard of one frame every N seconds.
- `scripts/prep.py` — trims a clip, peak-normalises it to −1 dB and saves it as an `.opus` file.
- `scripts/mix.py` — turns a cue sheet into the video's audio with ffmpeg; synthesizes note cues.
- `scripts/check.py` — checks a cue sheet before mixing and the mixed file after (`--after`).
- `scripts/common.py` — helpers the other scripts share (cue sheet, ffmpeg, levels).
- `references/meanings.md` — how to go from beats to meanings to sounds, with a starting palette.
- `references/sources.md` — free sound and music libraries and their licences.
- `references/mix.md` — default levels and the ffmpeg traps behind the rules.
- `assets/cues.template.json` — empty cue sheet with every field explained.
