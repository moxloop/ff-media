# Episode 11 "How Big Should an Emergency Fund Be?"

Status, 28 Dec 2026: full video, thumbnails and publish pack built and checked by the video maker, ready for QA. Darran approved the idea and five key pictures (10:24 UK) and waived the separate first-3-minutes stop for this episode. He has not approved the first 3 minutes, the finished video or anything public. Planned: Thu 14 Jan 2027, 16:00 UK.

Update, 28 Dec 2026, 11:48 UK: Darran approved the three Shorts. The full video is not approved: he wants a livelier voice. Samples and settings are in `voice-test/`.

Second cut, 28 Dec 2026: at 11:58 UK Darran chose the tone of sample B with the extra words of sample C ("I prefer B, however, I do like the extra words in C. So can we take the tone and the warmth from B but with the flair from c?"). The whole video is re-voiced, re-timed and re-rendered. **Not approved, not yet through QA.** The first cut is commit 34fb98b.

- Voice: `narr.py` (`TAGGED` = as sent, with delivery tags). Runway, Alistair, Eleven v4, stability 0.5, en, one call per section. `takes/`: raw takes; `_notused` ones drifted from sample B. `prep.sh` makes `v1`-`v9.mp3` and slows sections 3, 4, 6 and 7 by 2.5 to 5% (pitch kept) to B's pace. `compare_takes.py` measures takes against B (`pip install praat-parselmouth`).
- Pauses added after sentences: 23 s in the whole video, down from 50 s.
- Pictures: same scenes, moved to the new words. Changed: the Shorter and Longer labels leave before the next point, and the "too long" scene opens with its three planks landing.

## Full video: `full-episode/`
- `E11_full_episode.mp4` / `.srt`: 5 min 43.1 s, 1920x1080, 30 fps, -16.0 LUFS, peak -1.8 dB. Longest still spell 3.1 s.
- `narr.py`: the words as voiced. `v1`-`v9.mp3`: voice (Runway, Alistair, Eleven v4). `align.py`: pauses, word timings and subtitles.
- `scenes.js`: every scene and the running order (`RUN`); `frame(t)` draws any moment; `film.html` loads it. `figs.py`, `figs2.py`: every figure, with checks.
- `check.py`: 10 times a second, tests drawn counts against figures worked out separately, and all text against its card, the frame and other text. The only items it lists are the green post labels sliding up into the frame at 4:18 and 5:17, which is intended.
- To rebuild: copy `build/` then `full-episode/` to /home/claude/e11, install the three fonts, add chime, music, pop, sting, ticks and whoosh mp3s from branch house-style (house-style/sfx/), `pip install pocketsphinx`, run `figs.py`, `figs2.py`, `prep.sh`, `align.py`, `shot.py OUT.jpg COLS WIDTH t1 t2 a:b:step` (stills, also writes info.json), `render.py 0 5100 mA.mp4` and `render.py 5100 10294 mB.mp4`, `audio.py`, `level.py`, then join the two parts with `final.f32` (stereo, 48 kHz) using ffmpeg concat. Keep the file under 100 MB.
- `thumbnails/`: A, B and C (1280x720 to upload, 1920x1080 masters); `thumbs.py OUT BUILD_FOLDER` redraws them. `publish_pack.md`: titles, description, chapters, tags, pinned comment, settings, big moments.
- Settled: the FCA's other 58 is 49 who could cover 3 months or more and 8 who didn't know (published bands are rounded). It is on screen at 0:14.

## Idea stage
- `keys/`: the five key pictures (1920x1080) and a contact sheet.
- `build/`: `lib.js` (drawing kit, Episode 6), `kit7.js` (coin heap and tags, Episode 7), `keys.js` (banks, planks, people and the five stills), `tex.py` (draws wood and rock, tints the two house people), `figs.py` (every figure, with checks), `still.py` (renders and compares drawn counts with `figs.py`).
- To carry on: copy `build` to /home/claude/e11, install the three fonts, run `figs.py`, `tex.py`, `still.py`.

Main picture: a plank bridge over a gap in pay. One plank = one month of essential bills (£1,800, example).

Figures, all re-checked at source on 28 Dec 2026: card 25.09% (Bank of England IUMCCTL, 30 Nov 2026); unemployed Aug to Oct 2026: 921k up to 6 months (ONS YBWF), 290k over 6 and up to 12 (YBWG), 476k over 12 (YBWH), total 1,687k = 55, 17, 28 in 100; easy access 2.68% (Moneyfacts, start of Dec); CPI 3.6% (ONS, Nov); New Style JSA £95.55 a week, up to 182 days (gov.uk); 42% (FCA Financial Lives 2024).
Sums: £3,600 over 12 payments of £337.97 = £455.69 interest. JSA £414.05 a month, 23% of a plank. £5,400 earns £144.72 and needs £194.40.
