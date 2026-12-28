# Episode 11 Short C: 45 in 100 unemployed people are already past 6 months

Built 28 Dec 2026 to the Shorts standard. NOT approved, not through QA, not published. Darran waived the idea-and-picture stop for E11 in chat, 28 Dec 2026.

- `E11_Short_C.mp4` / `.srt`: 39.3 s, 1080x1920, 30 fps, about -16 LUFS.
- `figs.py`: every figure, writes `figs.js` (also the spoken amounts for captions). `kit.js`: drawing kit from Short A. `scene.js`: the whole scene; `frame(t)` draws any moment; one figure is 1 in 100. `cues.js`: word timings from `align.py` (needs pocketsphinx).
- `check.py`: every frame, amounts and text limits. `shot.py`: stills and `info.json`.
- `voice.mp3`: Runway voice l30f87tf05uxyknGdDw6, Eleven v4, take 1 of 1. No picture cost.
- Text files are drafts. Replace [E11 LINK]. ONS updates these figures on 19 Jan 2027, the day before the proposed date.

To rebuild: copy to /home/claude/s11c, add the .mp3 effects from branch house-style (house-style/sfx), install Anton, Oswald, Caveat and Inter. Then figs.py, align.py, shot.py, check.py, srt.py, render.py 0 589 p1.mp4, render.py 589 1179 p2.mp4, finish.sh.
