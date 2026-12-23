# Episode 6 Short C: "Double £100: One Payday, or Over 26 Years"

Built 23 Dec 2026 to the Shorts standard. Idea and key picture approved by Darran in chat, 23 Dec 2026, 15:32 UK, with the cake changed to a stack of 26 yearly calendars. Version 1 (`E06_Short_C.mp4`, commit 08b213a) passed QA round 1. Version 2 has three changes Darran agreed at 15:58 UK: the opening builds up with the voice, the end card arrives cleanly, and the title is new. The finished Short is NOT approved. Not published.

- `E06_Short_C_v2.mp4` / `.srt`: the current version, 37.3 s, 1080x1920, 30 fps, and its subtitles.
- `short.html`: the whole scene on a canvas; `frame(t)` draws any moment. It stops if the figures or the 26 calendars are wrong. `cues.js`: word timings.
- `figs.py` re-runs every figure. `align.py` makes the word timings (needs pocketsphinx). `shot.py` makes stills and `info.json`. `check.py` steps through every frame and checks that the calendars, the year and the total agree. `srt.py`, `render.py FIRST LAST OUT.mp4`, `audio.py` and `finish.sh` as in Short A.
- `voice.mp3`: Runway voice l30f87tf05uxyknGdDw6, Eleven v4, take 1 of 1.
- `title.txt`, `description.txt`, `tags.txt`, `pinned_comment.txt`, `reel_caption.txt`: drafts, not approved.

To rebuild: copy this folder, add chime, music, pop, sting, ticks and whoosh .mp3 from branch house-style (house-style/sfx), and install Anton, Oswald and Caveat from shorts/reference-e05c-vox (Inter is also needed). Then: align.py, shot.py, srt.py, render.py 0 560 p1.mp4, render.py 560 1120 p2.mp4, finish.sh.

The bucket, tank and tree on the end card are from ep6/full-episode; everything else is drawn in code.
