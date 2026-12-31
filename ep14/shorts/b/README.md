# Episode 14 Short B: break-even in year 3, or year 10

Built 31 Dec 2026 to the Shorts standard. NOT approved, awaiting QA, not uploaded or scheduled. The idea stop was waived for E14.

Picture: the same house twice, each holding up a pair of scales. Buyer's money in one pan, renter's in the other, 1 coin = £1,000, counted. Top: prices +2% a year, tips in year 3. Below: prices flat, tips in year 10.

- `E14_Short_B.mp4` / `.srt`: 42.7 s, 1080x1920, 30 fps. `details.md`: title, description, tags, comment, Reel caption.
- `figs.py`: every figure, month by month and by formula, writes `figs.js`. `scene.js`: the scene; `frame(t)` draws any moment. `check.py`: every frame.
- `sheet_raw.png`: new picture (Runway); `sprites.py` cuts it. `voice_raw.mp3`: Runway voice l30f87tf05uxyknGdDw6, Eleven v4, second script. `trim.py` shortens pauses and plays it 8% faster.

To rebuild: install Anton, Oswald, Caveat and Inter, pip install pocketsphinx, then figs.py, sprites.py, trim.py, align.py, shot.py, check.py, srt.py, render.py 0 1281 p1.mp4, finish.sh.

QA round 1 fixes, 31 Dec 2026: every coin is visible, with the lead in green and in pounds; year figures land as the voice says the year; number-only year markers; year 5 at +1.1% on screen; fuller example card; "same costs" removed; buyer's money labelled after selling costs. Voice and pictures unchanged.
