# Episode 15 "The Rule of 72: How Long Until Your Money Doubles"

Status, 31 Dec 2026: full video, subtitles, two thumbnails and publish pack built and checked by the video maker, ready for QA. **Not approved, not published.** For E15 only, Darran waived the separate stops for the idea, key pictures and first 3 minutes (chat, 31 Dec 2026); the finished video still needs his approval. Proposed: Thu 18 Feb 2027, 16:00 UK.

Point: 72 divided by a yearly percentage is roughly the number of years it takes to double.
Main picture: 72 wooden blocks on a year ruler. Height = the yearly rate, length = years, so the same 72 blocks always run out at the doubling year. A lower rate is a flatter, longer row.

## `full-episode/` (video and every build file)
- `E15_full_episode.mp4` / `.srt`: 6 min 2.2 s, 1920x1080, 30 fps.
- `narr.py`: the words as voiced (`TAGGED` = as sent). `v1`-`v9.mp3`: voice, Runway, Alistair, Eleven v4, stability 0.5, en, one take each. `align.py`: pauses, word timings (`cues.js`, `cues_all.json`) and subtitles.
- `scenes.js`: every scene and the running order (`RUN`); `frame(t)` draws any moment; `film.html` loads it. `kit15.js`: the blocks (`rect72`, `morph`), year ruler, flags, rate bracket, coin towers. `lib.js`, `kit7.js`, `kit9.js`: older kit.
- `figs.py`: every figure, worked out by formula and year by year. `check.py`: 10 times a second, drawn counts and labels against the figures, and all text against its card, the frame, other text and the pictures.
- `people15.png`, `sheet15.png`: the two bought pictures; `sprites.py` cuts and tints them into `s_*.png` and the block faces `k_*.png`. The house is from E14.
- To rebuild: copy this folder to /home/claude/e15, install the three .ttf fonts, add chime, music, pop, sting, ticks and whoosh mp3s from branch house-style (house-style/sfx/), `pip install pocketsphinx`, then `figs.py`, `sprites.py`, `align.py`, `shot.py OUT.jpg COLS WIDTH t1 t2 a:b:step` (stills, writes info.json), `render.py 0 5433 mA.mp4`, `render.py 5433 10865 mB.mp4`, `audio.py`, `level.py`, `join.sh`. `stillness.py FILE`: still spells. `subs.py`: subtitles against the voice.

## Others
- `keys/`: eight key pictures and a contact sheet (`keys.py OUT`). `thumbnails/`: A and B, 1280x720 to upload and 1920x1080 masters; `thumbs.py OUT` redraws them from the build folder. `publish_pack.md`.

Figures: see the brief tab on the hub. One correction to it: the exact answer at 3% is 23.4 to one decimal (23.45), not 23.5; the voice says "just under twenty-three and a half" and the screen shows 23.4. The brief's £14,215 is shown as "about £14,200", because the two rounded amounts on screen differ by £14,216.
