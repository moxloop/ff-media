# Episode 7 "Minimum payment"

Status, 23 Dec 2026: full video built and checked by the video maker, QA round 1 fixes made the same day, ready for the final QA round. Not approved, not published. Darran approved the idea and five key pictures (11:01 UK), and the first 3 minutes and building the rest (11:27).

## Full video: `full-episode/`
- `E07_full_episode.mp4` / `.srt`: the finished video, 6 min 5.6 s, 1920x1080, 30 fps, and its subtitles.
- 0:00 to 2:39 is the approved opening. Its video stream is copied from `first-3-min`, not re-encoded, and every frame decodes the same. Its sound is the approved sound up to 2:36.7, then a 0.6 s crossfade after the last word so the music carries on instead of fading out.
- `narr2.py`: the new words. `v6`-`v9.mp3`: new voice (same voice and model). `v8b.mp3`, `patch8.py`: the two sentences voiced again after QA round 1, put into the same gap so nothing after them moved. `align2.py`: pauses, word timings (`cues2.js`, `cues_all.json`) and subtitles.
- `scenes2.js`: every scene after 2:39 (`RUN2`); `full.html` loads it all; `figs2.py`: the interest + 2.5% case. `s_phone.png` is from Episode 6.
- `check2.py`: drawn counts and labels against figures worked out separately, 10 times a second. `verify.py`: length, frames, loudness. `still2.py`: still spells. `subs.py`: subtitles against the voice.
- To rebuild: set up /home/claude/e07 from `first-3-min` as below (run `align.py` first, it makes n1-n5), copy this folder over it, run `align2.py` then `patch8.py`, `shot2.py` for stills (also writes info.json), `render3.py 4770 7800 mA.mp4` and `render3.py 7800 10968 mB.mp4`, then `render3.py 8328 9390 mC.mp4` (`join.sh` puts mC over those frames of mB, so scenes 4:37 to 5:13 can be changed alone), decode the approved sound with `ffmpeg -i E07_first_3_minutes.mp4 -ac 1 -f f32le appr.f32`, then `audio2.py`, `join_audio.py 1.05`, `join.sh`. Keep the file under 100 MB for the file host.

Start of each big moment: 0:00 heap and shovel; 1:02 first £86.49 counted; 1:46 shovel to teaspoon; 2:39 341 payments and the cake; 3:05 interest heap; 3:20 same payment, held; 3:53 interest compared; 4:18 honest limits; 4:37 UK 18-month test; 5:19 comment question; 5:28 recap; 5:43 next time; 5:53 end card.

Card rate re-checked on 23 Dec 2026 at the Bank of England (IUMCCTL): still 25.09%, 30 Nov 2026, the newest figure.

## Thumbnails and publish pack (23 Dec 2026, waiting for Darran, not approved)
- Darran approved the finished video on 23 Dec 2026 (16:04 UK). `publish_pack.md`: titles, description, chapters, tags, pinned comment, settings and big moments. `thumbnails/`: C (heap towering over a teaspoon) and D (close-up teaspoon, heap behind), 1280x720 for upload and 1920x1080 masters, and `description.txt`; `python3 thumbs2.py` redraws them from `first-3-min` (about 90 s). A and B are NOT USED: Darran turned them down on 23 Dec 2026; they and their code are in `thumbnails/not-used/`. `SHA256SUMS` in `thumbnails/` covers these files.

## First part
- `keys/`: the five approved key pictures and a contact sheet. Pictures 4 and 5 (341 payments, held payment) are for the next part.
- `first-3-min/E07_first_3_minutes.mp4` / `.srt`: the review video, 2 min 39 s, 1920x1080, 30 fps, and subtitles.
- `lib.js`: the drawing kit (from Episode 6). `keys.js`: heap, tools, tags and the five stills. `scenes.js`: the animated scenes and running order (`RUN`); `frame(t)` draws any moment. `film.html` loads it all.
- `align.py`: the narration as voiced, added pauses (`GAP`), word timings and subtitles. `v1`-`v5.mp3`: voice.
- `sheet.png`, `sprites.py`: new pictures and how they are cut. `s_letter.png` is spare, meant for the lender-letter scene. `s_bag.png` is from Episode 6.
- `figs.py`: works out every figure. `check.py`: tests the drawn counts and labels 10 times a second against it.
- `shot.py OUT.jpg COLS WIDTH t1 t2 a:b:step`: stills. `render.py FIRST LAST OUT.mp4`: frames. `audio.py`: sound mix. `stillness.py`: still spells.

To set up: copy `first-3-min` to /home/claude/e07, install the fonts, add chime, music, pop, sting, ticks and whoosh mp3s from branch house-style (house-style/sfx/), run `figs.py` and `align.py`.

Figures: £3,000 at 25.09% a year, monthly rate 1.2509^(1/12)-1, minimum = interest + 1% of balance, at least £5, no new spending, rounded to the penny each month. First payment £86.49 (£56.49 interest, £30 off). Year one £983 paid, £642 interest, £341 off. £47.80 at 5 years, £26.15 at 10, £5 from month 285. Half cleared at 5 years 9 months. 341 payments, 28 years 5 months, £5,433 interest.
Two things to keep right: say "the slow end", not "the slowest case" (a card with no £5 floor would take longer), and the held payment meets the persistent debt test for the first 18 months only. In months 19 to 36 the minimum still meets it (£780 interest against £414 off the debt) but the held payment does not (£667 against £889), so the second letter and the 36-month step apply to the minimum only.

Held at £86.49: 57 payments, 4 years 9 months, last one £65.89, £1,909 interest, £3,524 less. At month 57 the minimum side still owes £1,692 with 284 months to go. Interest + 2.5%: first payment £131.49, 160 payments, 13 years 4 months, £2,210 interest. First 18 months (both meet the test): minimum £935 interest against £496 off the debt; held £921 against £636.

Sources
- Card 25.09%: Bank of England, series IUMCCTL, 30 Nov 2026 (read at source on 22 Dec and again on 23 Dec 2026).
- Minimum rule: FCA Handbook CONC 6.7.5R, cards agreed since 1 April 2011. https://handbook.fca.org.uk/handbook/conc6/conc6s7 (copy stored 27 Oct 2026).
- Persistent debt letters: FCA Handbook CONC 6.7.27R (first 18 months), 6.7.29R (review 9 to 10 months later) and 6.7.30R to 6.7.37R (a second 18 months: options to repay sooner, or forbearance). https://handbook.fca.org.uk/handbook/conc6/conc6s7 (copy stored 27 Oct 2026).
- Free debt advice line: MoneyHelper, https://www.moneyhelper.org.uk/en/everyday-money/credit/persistent-debt (copy read 23 Dec 2026).

QA round 1 fixes (23 Dec 2026), 4:37 to 5:13 only: the voice and scene title now say the letters are for the minimum; on-screen source is the FCA Handbook; the 18-month test's label states the minimum rule; the envelopes slide in from the side, clear of the title.
