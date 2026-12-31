# Episode 14 Short A: why the renter starts ahead

Built 31 Dec 2026 to the Shorts standard. NOT approved, waiting for separate QA, not uploaded or scheduled.

- `E14_Short_A.mp4` / `.srt`: 1080x1920, 30 fps, 42.4 s. Key picture and `details.md` (title, description, tags, captions).
- Picture: two lorries carry the same £30,000 through one year. 1 coin = £1,000, to scale. The buyer pays at a gate to get in and to get out; the renter's gates are open.
- `figs.py`: every figure from the brief's example; writes `figs.js`. `scene.js`: the scene; `frame(t)` draws any moment. `check.py`: every frame, coins add up, text limits.
- `splice.py`: QA round 1, swaps in the re-voiced line `voice_fix.mp3` ("The renter gains..."); run it before align.py.
- `sprites.py`: cut-outs from `sheet_raw.png` (new picture, Runway). `align.py`: pauses and word timings from `voice_raw.mp3` (Runway voice l30f87tf05uxyknGdDw6, Eleven v4, played 5% faster).

To rebuild: copy to /home/claude/work-a/b, install Anton, Oswald, Caveat and Inter. Then figs.py, sprites.py, splice.py, align.py, shot.py, check.py, srt.py, render.py in two halves (0-637 p1.mp4, 637-1273 p2.mp4), finish.sh.
