# Episode 14 Short C: the mortgage is not the whole monthly cost

Built 31 Dec 2026 to the Shorts standard. NOT approved, at QA, not published. Idea stop waived for E14 (Darran, chat, 31 Dec 2026).

- `E14_Short_C.mp4` / `.srt`: 40.8 s, 1080x1920, 30 fps, about -16 LUFS. `E14_ShortC_key_picture.png`: frame at 30.0 s.
- `figs.py`: every figure, writes `figs.js`. `scene.js`: the whole scene; needle angle = amount (0 to £2,000 over 300 degrees). `cues.js`: word timings from `align.py` (needs pocketsphinx). `kit.js`: drawing kit from E09 Short C.
- `check.py`: every frame, amounts, needle angles and text limits. `shot.py`: stills and `info.json`. `sprites.py`: cuts `r_*.png` (Runway) into `s_*.png`.
- `voice.mp3`: Runway voice l30f87tf05uxyknGdDw6, Eleven v4, default settings, take 1.

To rebuild: add the .mp3 effects from branch house-style (house-style/sfx), install Anton, Oswald, Caveat and Inter. Then figs.py, sprites.py, align.py, shot.py, check.py, srt.py, render.py 0 612 p1.mp4, render.py 612 1224 p2.mp4, finish.sh.
