# Episode 7 "Minimum payment"

Status, 23 Dec 2026: idea and five key pictures approved by Darran in chat (11:01 UK). First 3 minutes built and waiting for him. Not published; the full video still needs QA and his approval.

- `keys/`: the five approved key pictures and a contact sheet. Pictures 4 and 5 (341 payments, held payment) are for the next part.
- `first-3-min/E07_first_3_minutes.mp4` / `.srt`: the review video, 2 min 39 s, 1920x1080, 30 fps, and subtitles.
- `lib.js`: the drawing kit (from Episode 6). `keys.js`: heap, tools, tags and the five stills. `scenes.js`: the animated scenes and running order (`RUN`); `frame(t)` draws any moment. `film.html` loads it all.
- `align.py`: the narration as voiced, added pauses (`GAP`), word timings and subtitles. `v1`-`v5.mp3`: voice.
- `sheet.png`, `sprites.py`: new pictures and how they are cut. `s_letter.png` is spare, meant for the lender-letter scene. `s_bag.png` is from Episode 6.
- `figs.py`: works out every figure. `check.py`: tests the drawn counts and labels 10 times a second against it.
- `shot.py OUT.jpg COLS WIDTH t1 t2 a:b:step`: stills. `render.py FIRST LAST OUT.mp4`: frames. `audio.py`: sound mix. `stillness.py`: still spells.

To carry on: copy this folder to /home/claude/e07, install the fonts, add chime, music, pop, sting, ticks and whoosh mp3s from branch house-style (house-style/sfx/), run `figs.py` and `align.py`. Add scenes to `scenes.js`, then `check.py`, `render.py` in parts, `audio.py`, join with ffmpeg and loudnorm to -16 LUFS.
Next scenes: 341 payments and the cake, the held payment, the honest limits, question, recap, subscribe line, end card.

Figures: £3,000 at 25.09% a year, monthly rate 1.2509^(1/12)-1, minimum = interest + 1% of balance, at least £5, no new spending, rounded to the penny each month. First payment £86.49 (£56.49 interest, £30 off). Year one £983 paid, £642 interest, £341 off. £47.80 at 5 years, £26.15 at 10, £5 from month 285. Half cleared at 5 years 9 months. 341 payments, 28 years 5 months, £5,433 interest.
Two things to keep right: say "the slow end", not "the slowest case" (a card with no £5 floor would take longer), and both the minimum and the held payment meet the 18-month persistent debt test.

Sources
- Card 25.09%: Bank of England, series IUMCCTL, 30 Nov 2026 (read at source on 22 Dec 2026 for Episode 6).
- Minimum rule: FCA Handbook CONC 6.7.5R, cards agreed since 1 April 2011. https://handbook.fca.org.uk/handbook/conc6/conc6s7 (copy stored 27 Oct 2026).
