# Episode 13 Short B: the same two bad years, at 65 or at 80

Built 30 Dec 2026 to the Shorts standard. NOT approved, awaiting QA, not uploaded or scheduled. The idea and finished-Short stops were waived for E13; Darran reviews everything in one pack at the end.

Picture: two candles are two £250,000 pension pots. Wax height is the money left. A storm cloud is a bad year, and the wax it knocks off is what the fall took, at the same scale. A candle goes out at the first age the pot can't pay the full year.

- `E13_Short_B.mp4` / `.srt`: 1080x1920, 30 fps. `E13_Short_B_key_picture.png`, `E13_Short_B_stills.jpg`.
- `figs.py`: every figure, year by year and by formula, writes `figs.js`. `scene.js`: the whole scene; `frame(t)` draws any moment.
- `sprites.py`: cut-outs from `sheet_raw.png` (new picture, Runway). `voice_raw.mp3`: Runway voice l30f87tf05uxyknGdDw6, Eleven v4, stability 0.5, take 1. `trim.py` shortens long pauses and plays it 6% faster.
- `check.py`: every frame, amounts, scale, run-out ages and text limits.
- `title.txt`, `description.txt`, `tags.txt`, `pinned_comment.txt`, `related_video.txt`, `reel_caption.txt`: drafts. Replace [E13 LINK].

Figures: £15,000 a year rising 2.5%, 5% growth otherwise. Down 20% then 10% at 65: £47,000 + £17,262 = £64,262 lost, out at 78. At 80: £20,142 + £5,830 = £25,972 lost, out at 84. No bad years: 85.

To rebuild: install Anton, Oswald, Caveat and Inter, pip install pocketsphinx, then figs.py, sprites.py, trim.py, align.py, shot.py, check.py, srt.py, render.py 0 630 p1.mp4, render.py 630 1259 p2.mp4, finish.sh.
