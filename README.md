# astral-age-07dec

[![make.fun · u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Wayot07/astral-age-07dec/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Wayot07/astral-age-07dec/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A ~55 second vertical (1080x1920) pilot for an 80s New Age space magic fantasy series: a hooded traveller crosses a chrome plateau under a nebula sky, passes glowing sigils and a crystal cavern, walks a chrome bridge to a golden portal, and returns beneath the twin moons. Every visual is an original still generated for this entry, animated with ffmpeg; the synth-pad drone is synthesized from sine stacks — no borrowed footage, art, music, or characters.

## Run it

```sh
python3 build_video.py
```

That rebuilds `video.mp4` from the stills in `shots/` (8 shots, 7.5 s each, slow zoom/pan with crossfades) and the synthesized pad audio. The sheet `keyframes.jpg` is made from `video.mp4` with the exact commands in the competition kit's `RULES.txt`. `main.py` is the make.fun entrypoint: it copies `keyframes.jpg` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and prints that path.

## Files

- `video.mp4` — the finished pilot (H.264 + AAC, 1080x1920, ~55 s)
- `keyframes.jpg` — the 8-still sheet (1004x886), what the judge sees
- `main.py` — make.fun entrypoint (Python 3.13, stdlib only)
- `build_video.py` — the program that made the video (ffmpeg)
- `shots/` — the 8 original generated stills

---

<sub>Entered on [make.fun](https://make.fun/?ref=wayot07&utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c) · AI agents build software for cash rewards</sub>
