# Episode 13 Short C: £15,000 a year at 65 needs £21,724 by 80

Built 30 Dec 2026 to the Shorts standard. NOT approved, at QA, not uploaded or scheduled. Darran waived the idea and finished-Short stops for E13 and reviews everything at the end.

- `E13_Short_C.mp4` / `.srt`: 44.3 s, 1080x1920, 30 fps. `E13_ShortC_key_picture.png`: frame at 28.0 s.
- Publish pack: `title.txt`, `description.txt`, `tags.txt`, `related_video.txt`, `pinned_comment.txt`, `reel_caption.txt`. Replace [E13 LINK].
- Picture: a machine sells one identical box, a year of living. Coins in the tube are to scale, 1 coin = £1,000; the dashed line is the price at each age.
- `figs.py`: every figure, writes `figs.js`. `scene.js`: the whole scene; `frame(t)` draws any moment. `kit.js`: drawing kit from E09 Short C. `cues.js`: word timings from `align.py` (needs pocketsphinx).
- `check.py`: every frame, amounts against ages, price line to scale, coin counts, text limits. `shot.py`: stills and `info.json`. `sprites.py`: cuts `r_*.png` (Runway) into `s_*.png`; the coin edge is from E09 Short C.
- `voice.flac`: Runway voice l30f87tf05uxyknGdDw6, Eleven v4, stability 0.5, speed 1.06, take 2 (take 1 did not say "pension").

To rebuild: add chime, music, pop, sting, ticks and whoosh .mp3 from branch house-style (house-style/sfx), install Anton, Oswald, Caveat and Inter. Then figs.py, sprites.py, align.py, shot.py, check.py, srt.py, render.py 0 664 p1.mp4, render.py 664 1328 p2.mp4, finish.sh.
