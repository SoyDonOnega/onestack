# jaleo

Agent skill `/jaleo`: adds sound to a finished video, one sound per meaning.

## What it does

Reads a finished video as a story: its beats, when they happen and what each one means. It builds a meaning map (one sound per meaning, never one sound for two meanings), decides whether the video needs music and how quietly, and shows the map before anything else. Then it finds free sounds (CC0 first, asking before every download), synthesizes the ones nothing fits, writes a cue sheet next to the video and mixes it with ffmpeg. The cue sheet holds every time, gain and credit, so the sound is rebuilt in one command after every new export of the picture. A check catches the usual faults: music that stops early or sits too loud, audio shorter than the picture, one file under two names.

It does not edit the picture, write or generate music, or use paid sources.

## Usage

```text
/jaleo motions/launch/launch.mp4 calm, no music
```

You get the meaning map to approve, then requests to download each sound, then the video with its new audio and a short report: length, cues, meanings, music level, checks and credits. Notes such as "too loud" or "that sound does not fit" become changes to the map or the cue sheet.

## Install

Copy this folder as `<skills dir>/jaleo/`.

## Requirements

ffmpeg and ffprobe on PATH, Python 3.10 or later, network access to fetch sounds.

## Layout

- `SKILL.md` — the skill.
- `scripts/beats.py` — scene changes and a storyboard, for videos without a timeline.
- `scripts/prep.py` — trims and peak-normalises a clip to `.opus`.
- `scripts/mix.py` — cue sheet to audio, picture copied as it is.
- `scripts/check.py` — checks before and after the mix.
- `scripts/common.py` — shared helpers.
- `references/meanings.md` — from beats to meanings to sounds, with a starting palette.
- `references/sources.md` — free sound and music libraries and their licences.
- `references/mix.md` — default levels and ffmpeg traps.
- `assets/cues.template.json` — empty cue sheet with every field explained.

## License

MIT — see `LICENSE`.
