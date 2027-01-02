# Episode 16, first 3 minutes (2 Jan 2027)

Status: **approved by Darran in chat, 2 Jan 2027, 19:56 UK**, and now part of `../full-episode/`. Not published. Idea and key pictures approved by Darran in chat, 2 Jan 2027, 19:28 UK.

- `E16_first_3_minutes.mp4` / `.srt`: 2 min 53.6 s, 1920x1080, 30 fps, -16.0 LUFS, peak -1.8 dBTP, longest still spell 2.0 s.
- `narr.py`: the words as voiced (`TAGGED` = as sent). `v1`-`v4.mp3`: voice, Runway, Alistair, Eleven v4, stability 0.5, en, one take each. `align.py`: pauses, word timings, subtitles.
- `scenes.js`: scenes and running order (`RUN`); `frame(t)` draws any moment; `film.html` loads it. `kit16.js`: stones, path, pile, portraits, coins, pennies. `lib.js`, `kit7.js`, `kit9.js`: older kit.
- `figs.py`: every figure, asserted. `check.py`: 10 times a second, drawn counts against the figures, and text against its card, the frame, other text and pictures.
- `people16.png`, `sheet16.png`: the two bought pictures; `sprites.py` cuts and tints them. Three people: a = all at once, b = monthly, c = waits. Barrow, bay tree and gate are cut but not used yet.

Scenes: hook (three arrival times, last 24 stones, 17/15/13 lifted); sting; the 300-stone path and £6,000 at the start; why (one £1, 235 against 164 pennies); money arriving monthly (path against tin, about £2,000 more); the pattern (£6,000 paid at month 1 and years 5, 10, 15, 20 saves £14,108, £9,854, £6,429, £3,732, £1,612; the last three are new to the brief, worked out in `figs.py`); then the question that leads into the fair check.

Changes from the key pictures: "mortgage" is in the opening headline; no blue anywhere (blue means investing). Keep that for "cheaper stones" in the next part.

Still to make: fair check (£2,200 gap shrinks to about £1,070; the other way round, about £990), two catches, honest limits, comment question, recap, subscribe line (E17), end card (this is where the AI voice line goes, 12 s).

To rebuild: copy this folder to /home/claude/e16b, install the .ttf fonts, add chime, music, pop, sting, ticks and whoosh mp3s from branch house-style (house-style/sfx/), `pip install pocketsphinx`, then `figs.py`, `sprites.py`, `align.py`, `shot.py OUT.jpg COLS WIDTH t1 t2 a:b:step` (stills, writes info.json), `render.py 0 2604 mA.mp4`, `render.py 2604 5209 mB.mp4`, `audio.py`, `level.py`, `join.sh`. `stillness.py FILE`, `subs.py`: checks.

Release-week checks: Bank Rate (4 Feb 2027), average mortgage and savings rates (2.68% not re-checked on 2 Jan: the source page refused the fetch), the 10% wording and the charge example.
