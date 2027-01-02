# Episode 16, full video (2 Jan 2027)

Status: **built and checked by the video maker, awaiting QA.** Not approved, not published. The brief, idea, key pictures and first 3 minutes are approved (Darran, chat, 2 Jan 2027: 18:02, 19:28, 19:56 UK).

- `E16_full_episode.mp4` / `.srt`: 6 min 48.8 s, 1920x1080, 30 fps, -16.0 LUFS, peak -1.8 dBTP, longest still spell 2.0 s, 106 subtitles.
- The picture up to 2:53 is the approved first 3 minutes, frame for frame (16 moments compared, identical; same rendered files used). Voice and words there are unchanged.
- `narr.py`: the words as voiced. `v1`-`v9.mp3`: Runway, Alistair, Eleven v4, stability 0.5, en, one take each. `align.py`: pauses, word timings, subtitles.
- `scenes.js`: everything up to `second half helpers` is the approved part; the rest is new. `RUN` and `RUN2` are the running order. `figs.py`: every figure, asserted. `check.py`: 10 times a second, drawn counts against the figures, and text against cards, frame, other text and pictures.
- `sheet16b.png`: the one new bought picture (safe, crate, lender's clerk, shop, factory, office); `sprites.py` cuts and tints all sheets. `k_big.png`: the big stone, 1,169 px wide (1 px = £1).

Scenes after 2:53: savings account grows to £6,413; monthly's lead falls from about £2,000 to about £990, the other from about £2,200 to about £1,070; £5.00 against £2.68 in pennies, then 4.59% and equal rates; catch 1 (one tower in ten, £25,000 over the line, 15 coins of £10 = £150, charge beside the £50,686 saving); catch 2 (shorter path or cheaper stones, £35.08 cut off one stone, £4,521 against £14,108); limits; question; recap; E17; end card. Blue appears only in the E17 teaser.

`check.py` still lists ten items, all looked at: a scene sliding away (89 s, 241 s), value labels standing on the path (163 s, 371 s), and £990 appearing as the last coin clears (200 s).

To rebuild: copy this folder to /home/claude/e16c, install the .ttf fonts, add chime, music, pop, sting, ticks and whoosh mp3s from branch house-style (house-style/sfx/), `pip install pocketsphinx`, then `figs.py`, `align.py`, `shot.py OUT.jpg COLS WIDTH t1 t2 a:b:step` (stills, writes info.json), `render.py` for frames 0-2604 mA, 2604-5196 mB, 5196-8730 mC, 8730-12263 mD, `audio.py`, `level.py`, `join.sh`. `stillness.py FILE`, `subs.py`: checks.

Runway credits for E16: about 61 of 70 (31 before; 20 voice, 6 picture, 4 checking a take).
