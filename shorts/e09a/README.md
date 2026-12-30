# Episode 9 Short A: £24,000 becomes £138,752

Built 30 Dec 2026 to the Shorts standard. NOT approved, not published. Darran waived the idea and key picture stop for E09 in chat, 30 Dec 2026.

- `E09_Short_A.mp4` / `.srt`: 43.4 s, 1080x1920, 30 fps, about -16 LUFS. `E09_ShortA_key_picture.png`: the frame at 27.8 s.
- `figs.py`: every figure, writes `figs.js`. `scene.js`: the whole scene; `frame(t)` draws any moment; ball areas are to scale. `kit.js`: drawing kit. `cues.js`: word timings from `align.py` (pocketsphinx).
- `check.py`: every frame, amounts, scale and text limits. `shot.py`: stills and `info.json`. `sprites.py`: cuts the pictures.
- `voice.mp3`: Runway voice l30f87tf05uxyknGdDw6, Eleven v4, take 1 of 1. New pictures (Runway): s_ball, s_push, s_stand, s_tree. s_pB is from Episode 11.
- `title.txt`, `description.txt`, `tags.txt`, `pinned_comment.txt`, `reel_caption.txt`: drafts. Replace [E09 LINK].

To rebuild: add chime, music, pop, sting, ticks and whoosh .mp3 from branch house-style (house-style/sfx), install Anton, Oswald, Caveat and Inter. Then figs.py, align.py, shot.py, check.py, render.py 0 650 p1.mp4, render.py 650 1301 p2.mp4, finish.sh, srt.py.
