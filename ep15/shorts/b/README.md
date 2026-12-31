# Episode 15 Short B: a 1% yearly charge adds over two years to every doubling

Built 31 Dec 2026 to the Shorts standard. NOT approved, waiting for separate QA, not uploaded or scheduled. Darran waived the idea and key-picture stop for E15 only (chat, 31 Dec 2026).

- `E15_Short_B.mp4` / `.srt`: 1080x1920, 30 fps, 44.8 s. Key picture and `details.md` (title, description, tags, captions).
- Picture: two glass jars, £10,000 in each. The same money pours into both (6 falling coins for every 1 that drips), one has a tap: the 1% charge. The plain jar is full, double, at year 12; the other at 14.4. Then three jars to a row, to year 30: 574 coins against 432. 1 coin = £100, rounded down; a full jar is 200 coins.
- `figs.py`: every figure; writes `figs.js`. `scene.js`: the scene; `frame(t)` draws any moment. `check.py`: every frame's drawn coins, pound labels and calendar against its own figures, timing against the voice, text limits and overlaps, in every frame including the 1.3 s when the jars change places: no word over or under another label, no price card or calendar on a jar.
- `jar_raw.png`: new picture (Runway, 4 credits); `sprites.py` cuts the jar and its tap apart. The woman is from the long video. `kit.js` is the same as Short A.
- `align.py`: pauses and word timings from `voice_raw.mp3` (Runway voice l30f87tf05uxyknGdDw6, Eleven v4, stability 0.5, one take, 4 credits, played 5% faster). `splice.py` first swaps in two re-voiced lines (about 1 credit each): `voice_fix.mp3`, so that "forty-three thousand" ends in "pounds", and `voice_fix2.mp3` (QA round 1), so that the first jar "holds" its total.
- QA round 1 also: clean swap at 24 s, £14,000 on screen as in the voice, bigger rate lines, growth rate in the title.

To rebuild: copy this folder anywhere, install Anton, Oswald, Caveat (in `ep15/full-episode`) and Inter, `pip install pocketsphinx`. Then figs.py, sprites.py, splice.py, align.py, shot.py OUT.jpg 1 540 0, check.py, srt.py, render.py 0 672 p1.mp4, render.py 672 1344 p2.mp4, finish.sh.
