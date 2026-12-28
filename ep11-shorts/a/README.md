# Episode 11 Short A: £414 of help against £1,800 of bills

Built 28 Dec 2026 to the Shorts standard. NOT approved, not through QA, not published. Darran waived the idea-and-picture stop for E11 in chat, 28 Dec 2026.

- `E11_Short_A.mp4` / `.srt`: 43.3 s, 1080x1920, 30 fps, about -16 LUFS.
- `figs.py`: every figure, writes `figs.js`. `kit.js`: drawing kit from E07 Short A. `scene.js`: the whole scene; `frame(t)` draws any moment; planks are to scale. `cues.js`: word timings from `align.py` (needs pocketsphinx).
- `check.py`: every frame, amounts and text limits. `shot.py`: stills and `info.json`.
- `voice.mp3`: Runway voice l30f87tf05uxyknGdDw6, Eleven v4, take 1 of 1 (621 characters, about 4 credits by the listed price). Pictures: textures and person from Episode 11 key pictures, no new cost.
- `title.txt`, `description.txt`, `tags.txt`, `pinned_comment.txt`, `reel_caption.txt`: drafts. Replace [E11 LINK].

To rebuild: copy to /home/claude/s11a, add chime, music, pop, sting, ticks and whoosh .mp3 from branch house-style (house-style/sfx), install Anton, Oswald, Caveat and Inter. Then figs.py, align.py, shot.py, check.py, srt.py, render.py 0 650 p1.mp4, render.py 650 1299 p2.mp4, finish.sh.
