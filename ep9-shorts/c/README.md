# Episode 9 Short C: one year later, £17,191 less at 65

Built 30 Dec 2026 to the Shorts standard. NOT approved, opening reworded on Darran's comment (30 Dec 2026), back at QA, not published. The idea-and-picture stop was waived for E09 (brief, 30 Dec 2026).

- `E09_Short_C.mp4` / `.srt`: 40.3 s, 1080x1920, 30 fps, about -16 LUFS. `E09_ShortC_key_picture.png`: frame at 28.0 s.
- `figs.py`: every figure, writes `figs.js`. `scene.js`: the whole scene; `frame(t)` draws any moment. 40 stacks to scale, 1 coin = £200. `kit.js`: drawing kit from E11. `cues.js`: word timings from `align.py` (needs pocketsphinx).
- `check.py`: every frame, amounts, stack heights and text limits. `shot.py`: stills and `info.json`. `sprites.py`: cuts `r_*.png` (Runway) into `s_*.png`.
- `voice.flac`: Runway voice l30f87tf05uxyknGdDw6, Eleven v4, speed 1.04: take 2 (take 1 ran too long), with a new opening line spliced in so it says "Start saving one year later" (Darran, 30 Dec 2026). The earlier cut is E09_Short_C_v1.mp4.
- Replace [E09 LINK] in the text files.

To rebuild: copy to /home/claude/e09c/build, add the .mp3 effects from branch house-style (house-style/sfx), install Anton, Oswald, Caveat and Inter. Then figs.py, align.py, shot.py, check.py, srt.py, render.py 0 605 p1.mp4, render.py 605 1210 p2.mp4, finish.sh.
