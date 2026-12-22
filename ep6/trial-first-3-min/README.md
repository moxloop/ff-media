# Episode 6 "The Money Order": first 3 minutes, new style TRIAL (22 Dec 2026)

Status: style approved by Darran 22 Dec 2026 ("brilliant"). It is the reference build for the Long video standard. Not published; the full episode still needs QA and his approval.

To carry on with the full episode: keep these files, add the next scenes to `scenes.js` and re-render. Nothing here needs redoing.

- `E06_first_3_minutes_trial.mp4` / `.srt`: the review video, 182 s, and its subtitles.
- `lib.js`: the drawing kit (paper, cut-outs, coins, jar with an exact number of coins, bucket, tap, titles). Reusable by any episode.
- `scenes.js`: the scenes and running order (`RUN`). `frame(t)` draws any moment. `page.html` loads it all.
- `align.py`: holds the narration as voiced and makes the word timings (`cues.js`). `v1`-`v5.mp3`: voice.
- `sprites.py`: cuts and tints the pictures in `sheet.png` into `s_*.png`.
- `figs.py`: re-runs the sums. `audio.py`: mixes voice, music, effects (music, pop, whoosh, chime, sting mp3s are in branch house-style, sfx/).
- `shot.py OUT.jpg COLS t1 t2 ...`: stills. `render.py FIRST LAST OUT.mp4`: renders frames at 30 fps.
- Scripts use the path /home/claude/e06. Install the .ttf fonts first. Join parts with ffmpeg concat, then loudnorm to -16 LUFS.

Story so far: hook (savings bucket, card leak underneath), sting, one tap and five jobs, £1,000 counted in coins (27, 50, 251, 1,000), the buffer and the boiler, closing the leak. Next scene: free money (employer match), then full fund, growth, limits, recap, end screen.

Main picture: a tap running £200 a month over five jobs. It comes back between the big moments, changed each time.

Figures (rates re-checked 22 Dec 2026): savings 2.68% (Moneyfacts, Dec 2026), card 25.09% (Bank of England average quoted rate, Nov 2026, read from a statistics site). £200 a month saved for a year earns £29.70. £3,000 card costs £677.89 a year in interest; paying £200 a month off it on top of the interest makes that £429.33, cleared in month 15. £1,500 repair over 12 payments of £140.82 = £1,689.87 (190 extra). These replace the 24.71% and 2.53% figures in the old script.
