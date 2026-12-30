# Episode 9 "Start at 25 or start at 35"

Status, 30 Dec 2026: full video, subtitles, thumbnails and publish pack built and checked by the video maker, ready for QA. **Not approved, not published.** For E09 only, Darran waived the separate stops for the idea, key pictures and first 3 minutes (chat, 30 Dec 2026, 12:35 UK); the finished video still needs his approval. Planned: Thu 21 Jan 2027, 16:00 UK.

Main picture: two piles of £1,000 bundles, 8 to a row, drawn to scale. Blue = invested money. Orange = the first ten years. The orange lifts off the early pile, leaves 166 (the late pile exactly) and fills the gap.

## `full-episode/` (video and every build file)
- `E09_full_episode.mp4` / `.srt`: 5 min 57.8 s, 1920x1080, 30 fps.
- `narr.py`: the words as voiced (`TAGGED` = as sent). `v1`-`v9.mp3`: voice, Runway, Alistair, Eleven v4, stability 0.5, en, one take each. `align.py`: pauses, word timings (`cues.js`, `cues_all.json`) and subtitles.
- `scenes.js`: every scene and the running order (`RUN`); `frame(t)` draws any moment; `film.html` loads it. `kit9.js`: bundles, walls, people, slips. `lib.js` (Episode 6) and `kit7.js` (Episode 7): older kit.
- `figs.py`: every figure, worked out two ways, with checks. `check.py`: 10 times a second, drawn counts against figures and all text against its card, the frame and other text. 0 faults.
- `people.png`, `sheet.png`: the two bought pictures; `sprites.py` cuts and tints them into `s_*.png`. House, bag, bus and envelope pictures are from Episodes 6, 7 and 11.
- To rebuild: copy this folder to /home/claude/e09, install the three .ttf fonts, add chime, music, pop, sting, ticks and whoosh mp3s from branch house-style (house-style/sfx/), `pip install pocketsphinx`, then `figs.py`, `sprites.py`, `align.py`, `shot.py OUT.jpg COLS WIDTH t1 t2 a:b:step` (stills, writes info.json), `render.py 0 5368 mA.mp4`, `render.py 5368 10735 mB.mp4`, `audio.py`, `level.py`, `join.sh`. `stillness.py`: still spells. `subs.py`: subtitles against the voice.

## Others
- `keys/`: six key pictures and a contact sheet. `thumbnails/`: A and B, 1280x720 to upload and 1920x1080 masters; `thumbs.py OUT` redraws them from the build folder. `publish_pack.md`.

Figures: £200 at each month end, 5% ÷ 12 a month. From 25 £305,204 (£96,000 in); from 35 £166,452 (£72,000 in); gap £138,752. First ten years left alone: 24,000 in, 31,056, 51,150, 84,245, 138,752 at 65. Growth in year 1 £56, year 40 £14,791; one year later £17,191 less. Catch-up £366.72 a month, £132,018. From 45 £82,207 (£48,000 in): £51,150 from the first ten years, £31,056 from the last ten. Gap at 3% £68,665, at 7% £280,968. 2% inflation for 40 years: about £138,000 in today's money; never put that next to the gap.
