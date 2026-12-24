# Episode 7 Short A: £3,000 card, clear at age 4 or age 28

Built 24 Dec 2026 to the Shorts standard. Darran approved the idea, draft narration and key picture in chat, 24 Dec 2026, 07:46 UK. The finished Short is NOT approved and has not been through QA. Not published.

- `E07_Short_A.mp4` / `.srt`: 40.2 s, 1080x1920, 30 fps, and subtitles. `E07_ShortA_key_picture.png`: the approved picture.
- `build.py` re-runs every figure (`figs.py`, from Episode 7) and writes `figs.js` and `short.html`. `kit.js`: drawing kit from Episode 6 Short C. `scene.js`: the whole scene; `frame(t)` draws any moment. `cues.js`: word timings from `align.py` (needs pocketsphinx).
- `check.py`: steps through every frame and tests each age, debt and payment against figures it works out itself, and the text limits. `shot.py`: stills and `info.json`.
- `sheet.png`, `sprites.py`: one person at five ages (Runway, 6 credits) and how they are cut out. `voice.mp3`: Runway voice l30f87tf05uxyknGdDw6, Eleven v4, take 1 of 1 (about 3 credits).
- `key.js`, `mk.py`: the key picture (needs `short.html` from shorts/e06c).
- `title.txt`, `description.txt`, `tags.txt`, `pinned_comment.txt`, `reel_caption.txt`: drafts, not approved.

To rebuild: copy to /home/claude/s7a, add chime, music, pop, sting, ticks and whoosh .mp3 from branch house-style (house-style/sfx), install Anton, Oswald and Caveat from shorts/reference-e05c-vox (Inter too). Then align.py, build.py, shot.py, check.py, srt.py, render.py 0 402 p1.mp4, 402 804 p2.mp4, 804 1206 p3.mp4, finish.sh.
