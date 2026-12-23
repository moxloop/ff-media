# Episode 6 Short B: "When a £1,500 Boiler Repair Costs £1,690"

Built 23 Dec 2026 to the Shorts standard. Idea, key picture and narration approved by Darran in chat, 23 Dec 2026, 16:11 UK, with the card panel changed to 12 x £140.82. Version 1 (`E06_Short_B.mp4`, commit 119a47a) failed QA round 1. Version 2 moves the BROKEN label off the dial, clears the £500, £1,000 and £1,500 labels while the bank card is up, keeps dial labels in front of the needle, enlarges two panel lines and adds a sentence to the Reel caption. The 25.09% card rate was confirmed on the Bank of England series IUMCCTL (30 Nov 2026) in QA. The finished Short is NOT approved. Not published.

- `E06_Short_B_v2.mp4` / `.srt`: the current version, 40.7 s, 1080x1920, 30 fps, and its subtitles.
- `short.html`: the whole scene on a canvas; `frame(t)` draws any moment. It stops if the figures are wrong. `cues.js`: word timings.
- `figs.py` re-runs every figure. `check.py` steps through every frame: needle, total and month must agree, the assumption line must show, text must stay in the safe area, and nothing may cover any words. `align.py` makes the word timings (needs pocketsphinx). `shot.py` makes stills and `info.json`. `srt.py`, `render.py FIRST LAST OUT.mp4`, `audio.py` and `finish.sh` as in Short C.
- `voice.mp3`: Runway voice l30f87tf05uxyknGdDw6, Eleven v4, default settings, take 1 of 1.
- `title.txt`, `description.txt`, `tags.txt`, `pinned_comment.txt`, `reel_caption.txt`: drafts, not approved.
- `E06_ShortB_key_picture.png`: the picture as approved, before the panel change.

To rebuild: copy this folder, add chime, music, pop, sting, ticks and whoosh .mp3 from branch house-style (house-style/sfx), and install Anton, Oswald and Caveat from shorts/reference-e05c-vox (Inter is also needed). Then: align.py, shot.py, srt.py, render.py 0 610 p1.mp4, render.py 610 1221 p2.mp4, finish.sh.

The bucket, tank and tree on the end card are from ep6/full-episode; everything else is drawn in code.
