# Episode 13 "How a pension pot turns into an income"

Status, 30 Dec 2026: full video, subtitles, thumbnails and publish pack built and checked by the video maker, ready for QA. **Not approved, not published.** For E13 only, Darran waived the separate stops for the idea, key pictures and first 3 minutes (chat, 30 Dec 2026); the finished video still needs his approval. Proposed: Thu 28 Jan 2027, 16:00 UK.

Main picture: a glass pot of 250 coins (1 coin = £1,000, counted) paying a stack of coins onto each age of a ruler, 65 to 100. A flag marks the first age the pot can't pay the full year.

QA round 1 fixes, 30 Dec 2026 (first cut: commit 2e763f2): while the years run, the pot's label, its coins and the card at 2:03 now all show what is left after that year's income (72: £196,344), everywhere the pot runs down; the pots at 4:17 step between real balances; the chip at 0:53 reads “NORMALLY LESS TO PASS ON”; the voice is lifted 2 dB, with music and effects lowered, on “by eighty” (1:57, 4:31) and “eighty-five” (6:21). Words, timings and subtitles are unchanged.

## `full-episode/` (video and every build file)
- `E13_full_episode.mp4` / `.srt`: 6 min 51.1 s, 1920x1080, 30 fps.
- `narr.py`: the words as voiced (`TAGGED` = as sent). `v1`-`v10.mp3`: voice, Runway, Alistair, Eleven v4, stability 0.5, en, one take each. `align.py`: pauses, word timings (`cues.js`, `cues_all.json`) and subtitles.
- `scenes.js`: every scene and the running order (`RUN`); `frame(t)` draws any moment; `film.html` loads it. `kit13.js`: pot, coin stacks, ruler, flags, and the drawdown sum. `lib.js`, `kit7.js`, `kit9.js`: older kit.
- `figs.py`: every figure, worked out two ways, with checks. `check.py`: 10 times a second, drawn counts against figures and all text against its card, the frame and other text (the 2 faults it lists are labels passing during a slide between scenes).
- `people13.png`, `sheet13.png`: the two bought pictures; `sprites.py` cuts and tints them into `s_*.png`. Glass, basket, hands, house and envelope pictures are from Episodes 6 to 9.
- To rebuild: copy this folder to /home/claude/e13, install the three .ttf fonts, add chime, music, pop, sting, ticks and whoosh mp3s from branch house-style (house-style/sfx/), `pip install pocketsphinx`, then `figs.py`, `sprites.py`, `align.py`, `shot.py OUT.jpg COLS WIDTH t1 t2 a:b:step` (stills, writes info.json), `render.py 0 6167 mA.mp4`, `render.py 6167 12333 mB.mp4`, `audio.py`, `level.py`, `join.sh`. Keep the mp4 under 100 MB for the file host. `stillness.py`: still spells. `subs.py`: subtitles against the voice.

## Others
- `keys/`: eight key pictures and a contact sheet. `thumbnails/`: A, B and C, 1280x720 to upload and 1920x1080 masters; `thumbs.py OUT` redraws them from the build folder. `publish_pack.md`.

Figures: £250,000 at 65, income at the start of each year rising 2.5%, growth after fees. Run-out ages at 3%, 5%, 7%: £10,000 91, past 100, past 100; £12,500 85, 91, past 100; £15,000 82, 85, 93; £20,000 77, 79, 82. £15,000 is £21,724 at 80. At 85 the pot holds £24,075 and £24,579 is needed. Bad years (−20%, −10%) at 65: out at 78; at 80: out at 84. At 67: £155,363 (exactly £155,362.50) against £242,944, £87,581 apart. Paid out by 80 £268,979 of £383,170.
