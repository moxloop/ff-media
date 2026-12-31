# Episode 15 Short C: a card debt can double in under 4 years if nothing is paid back

Built 31 Dec 2026 to the Shorts standard. NOT approved, waiting for separate QA, not uploaded or scheduled. Darran waived the idea and key-picture stop for E15 only (chat, 31 Dec 2026).

- `E15_Short_C.mp4` / `.srt`: 1080x1920, 30 fps, 43.2 s. Key picture and `details.md` (title, description, tags, captions).
- Picture: a credit card bill comes out of a till printer. Its length is the debt, to scale: white is the £1,000 owed at the start, red is each year's interest, dark red the interest on earlier interest. It passes the double line at 3.6 years and reaches £2,178 at year 4. "Nothing paid back" is on screen throughout.
- `figs.py`: every figure, by formula and year by year; writes `figs.js`. `scene.js`: the scene; `frame(t)` draws any moment. `check.py`: every frame's bill length, red rows on the finished picture, pound labels and year against its own figures, timing against the voice, text limits and overlaps.
- `printer_raw.png`: new picture (Runway, 4 credits); `sprites.py` cuts it out. The man is from the long video. `kit.js` is the same as Shorts A and B.
- `align.py`: pauses and word timings from `voice_raw.mp3` (Runway voice l30f87tf05uxyknGdDw6, Eleven v4, stability 0.5, one take, 4 credits, played 5% faster).

To rebuild: copy this folder anywhere, install Anton, Oswald, Caveat (in `ep15/full-episode`) and Inter, `pip install pocketsphinx`. Then figs.py, sprites.py, align.py, shot.py OUT.jpg 1 540 0, check.py, srt.py, render.py 0 649 p1.mp4, render.py 649 1297 p2.mp4, finish.sh.
