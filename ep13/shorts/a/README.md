# Episode 13 Short A: how long a £250,000 pot lasts at three yearly incomes

Built 30 Dec 2026 to the Shorts standard. NOT approved, waiting for QA by a separate helper, not uploaded or scheduled. The idea and finished-Short stops were waived for E13; Darran reviews everything at the end.

- `E13_Short_A.mp4` / `.srt`: 1080x1920, 30 fps, 42.4 s. `E13_Short_A_key_picture.png`, `E13_Short_A_stills.jpg`.
- Picture: three identical jars, one per income. Water = money left at that age, to scale. Taps and streams follow the income (20 : 15 : 12.5). They run dry at 79, 85 and 91.
- `figs.py`: every figure, year by year and by formula; writes `figs.js`. `scene.js`: the whole scene; `frame(t)` draws any moment.
- `sprites.py`: cut-outs from `jar_raw.png` and `tap_raw.png` (new pictures, Runway). `align.py`: pauses and word timings from `voice_raw.mp3` (Runway voice l30f87tf05uxyknGdDw6, Eleven v4, stability 0.5, played 5% faster).
- `check.py`: every frame, amounts, water level against the sums, text limits.
- Publish pack: `title.txt`, `description.txt`, `tags.txt`, `pinned_comment.txt`, `related_video.txt`. Replace [E13 LINK].

To rebuild: copy to /home/claude/e13a/b, install Anton, Oswald, Caveat and Inter. Then figs.py, sprites.py, align.py, shot.py, check.py, srt.py, render.py in two halves (0-636 p1.mp4, 636-1271 p2.mp4), finish.sh.
