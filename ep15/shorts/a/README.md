# Episode 15 Short A: prices double in about 20 years, savings take about 27

Built 31 Dec 2026 to the Shorts standard. NOT approved, waiting for separate QA, not uploaded or scheduled. Darran waived the idea and key-picture stop for E15 only (chat, 31 Dec 2026).

- `E15_Short_A.mp4` / `.srt`: 1080x1920, 30 fps, 42.3 s. Key picture and `details.md` (title, description, tags, captions).
- Picture: £100 of shopping and £100 of savings hang under two balloons. Height = pounds, to scale against a pole; the line is double. The shopping crosses at year 20, the savings at year 27, when the shopping costs £260. 1 coin = £10, rounded down.
- `figs.py`: every figure, by formula and year by year; writes `figs.js`. `scene.js`: the scene; `frame(t)` draws any moment. `check.py`: every frame against its own figures, timing against the voice, text limits and overlaps.
- `balloon_raw.png`: new picture (Runway); `sprites.py` tints it orange and blue. Basket, jar and man are cut-outs from the long video.
- `splice.py`: QA round 1, swaps in the re-voiced line `voice_fix.mp3` ("...two hundred and sixty pounds."); run it before align.py.
- QA round 1 also changed the "£56 MORE" label to "£56 MORE THAN THE SAVINGS".
- `align.py`: pauses and word timings from `voice_raw.mp3` (Runway voice l30f87tf05uxyknGdDw6, Eleven v4, stability 0.5, one take, played 5% faster).

To rebuild: copy this folder anywhere, install Anton, Oswald, Caveat (in `ep15/full-episode`) and Inter, `pip install pocketsphinx`. Then figs.py, sprites.py, splice.py, align.py, shot.py OUT.jpg 1 540 0, check.py, srt.py, render.py 0 634 p1.mp4, render.py 634 1268 p2.mp4, finish.sh.
