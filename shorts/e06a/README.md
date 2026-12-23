# Episode 6 Short A: "£3,000 Saved, £3,000 Owed: They Don't Cancel Out"

Built 23 Dec 2026 to the Shorts standard. Idea and key picture approved by Darran in chat, 23 Dec 2026, 09:37 UK. The finished Short is NOT approved yet and has not passed QA: round 1 failed at commit cc20bbf, and this version has the round 1 fixes and is ready for the final round. Not published.

- `E06_Short_A.mp4` / `.srt`: the finished Short, 36.6 s, 1080x1920, 30 fps, and its subtitles.
- `E06_ShortA_key_picture.png`: the approved key picture.
- `short.html`: the whole scene on a canvas; `frame(t)` draws any moment. It stops if the figures or the coin counts (80 and 678 at month 12) are wrong. `cues.js`: word timings.
- `figs.py` re-runs every figure. `align.py` makes the word timings (needs pocketsphinx). `shot.py` makes stills and `info.json`. `check.py` steps through every frame and checks that the month card, coins and both totals agree. `srt.py` writes the subtitles. `render.py FIRST LAST OUT.mp4` renders frames. `audio.py` mixes the sound. `finish.sh` joins it all.
- `voice.mp3`: Runway voice l30f87tf05uxyknGdDw6, Eleven v4, take 1 of 1 (3 credits).
- `description.txt`, `reel_caption.txt`: drafts, not approved.

To rebuild: copy this folder, add chime, music, pop, sting, ticks and whoosh .mp3 from branch house-style (house-style/sfx), and install Anton, Oswald and Caveat from shorts/reference-e05c-vox (Inter is also needed). Then: align.py, shot.py, srt.py, render.py 0 549 p1.mp4, render.py 549 1098 p2.mp4, finish.sh.

Assumption shown on screen whenever a £ total is: card interest paid monthly, balance stays £3,000. With nothing paid it would be about £753.
Pictures: the bucket, tank and tree on the end card are from ep6/full-episode; the scale and coins are drawn in code.

QA round 1 fixes: month card turns before that month's coins fall and the totals settle before it turns again; coins stay below the interest labels; example label larger, and gone before the end card; money shown as £ in captions and subtitles; description and Reel caption reworded.
