# Mix defaults and traps

## Defaults

- Clips: peak-normalised to −1 dB, `.opus` at 48 kHz (`scripts/prep.py`).
- Cue gains, relative to that peak: −4 to −8 dB for a signature moment, −8 to −12 dB for most effects, −14 to −18 dB for small repeated ones (steps, blips).
- Music: −34 dB, fade in 2 s, fade out over the last 2 s.
- Whole mix: +8 dB, then a limiter at 0.85.
- Speed and pitch move together with `rate` (1.6 is higher and faster). Use it to vary repeats.

## ffmpeg traps

- `loudnorm` on the mix can shorten it and makes quiet passages pump. Do not use it on the whole mix.
- Pad and trim the mix to the exact video length (`apad`, then `atrim`) and pass `-t`. Otherwise the audio ends early or late.
- `amix` lowers each input unless `normalize=0`.
- Labels in a filter graph may not contain hyphens. `mix.py` names them for you.
- An input with chapters or a data stream carries them into the output. Map only the picture and the mix and drop the rest (`-map_chapters -1 -dn`).
- Copy the picture (`-c:v copy`). Re-encoding it changes the image for no gain.
- Write to a temporary file and rename it at the end, so a failed mix never leaves a broken video.
