# Episode 14 "Rent or Buy: The Break-Even Year"

Status, 31 Dec 2026: full video, subtitles, two thumbnails and publish pack built and checked by the video maker, ready for QA. **Not approved, not published.** For E14 only, Darran waived the separate stops for the idea, key pictures and first 3 minutes (chat, 31 Dec 2026); the finished video still needs his approval. Proposed: Thu 11 Feb 2027, 16:00 UK. The Shorts are on branches ep14-short-a, -b and -c.

QA round 1 fixes, 31 Dec 2026 (first cut: commit 679c765): the main picture has one scale for the whole film (`MS`, 3.7 px a coin), so a taller stack is always more money, with a close-up lens (13 px a coin) on small gaps. The savings tin is counted: 30 coins for £30,000, then 12 bundles of £358 (£4,296). The 6% label is clear of the dashed line. The card at 4:05 follows the dial. The headline at 0:00 reads £250,000. Thumbnail F mark 130 px high, 70 px margins. Voice, timings and subtitles unchanged.

Point: buying is not ahead from day one; it wins after a break-even year, which depends on how long you stay and what prices do.
Main picture: the same house twice, buyer orange on the left, renter blue on the right, each standing on the money that side would walk away with (1 coin = £1,000, counted, one scale throughout). Whoever is higher is ahead.

## `full-episode/` (video and every build file)
- `E14_full_episode.mp4` / `.srt`: 6 min 20.0 s, 1920x1080, 30 fps.
- `narr.py`: the words as voiced (`TAGGED` = as sent). `v1`-`v9.mp3`: voice, Runway, Alistair, Eleven v4, stability 0.5, en, one take each. `align.py`: pauses, word timings (`cues.js`, `cues_all.json`) and subtitles.
- `scenes.js`: every scene and the running order (`RUN`); `frame(t)` draws any moment; `film.html` loads it. `kit14.js`: the sum itself (`sim`), coin towers, `mainT` (main picture), £50 notes, year row, price dial. `lib.js`, `kit7.js`, `kit9.js`: older kit.
- `figs.py`: the brief's model, worked out two ways, with checks. `check.py`: 10 times a second, drawn counts and labels against the figures, and all text against its card, the frame and other text.
- `people14.png`, `sheet14.png`: the two bought pictures; `sprites.py` cuts and tints them into `s_*.png`. Key, tin, letter and boiler are from earlier episodes.
- To rebuild: copy this folder to /home/claude/e14, install the three .ttf fonts, add chime, music, pop, sting, ticks and whoosh mp3s from branch house-style (house-style/sfx/), `pip install pocketsphinx`, then `figs.py`, `sprites.py`, `align.py`, `shot.py OUT.jpg COLS WIDTH t1 t2 a:b:step` (stills, writes info.json), `render.py 0 5699 mA.mp4`, `render.py 5699 11399 mB.mp4`, `audio.py`, `level.py`, `join.sh`. Keep the mp4 under 100 MB. `stillness.py FILE`: still spells. `subs.py`: subtitles against the voice.

## Others
- `keys/`: eight key pictures and a contact sheet (`keys.py OUT`). `thumbnails/`: A and B, 1280x720 to upload and 1920x1080 masters; `thumbs.py OUT` redraws them from the build folder. `publish_pack.md`.

Figures: see the brief tab on the hub; every one is asserted in `figs.py`. Year 1 £28,905 against £35,598; year 2 £38,155 against £40,998; year 3 £47,768 against £46,180; year 10 £126,862 against £74,239. Flat prices, year 10: £73,675 against £72,011. The coins roll between year-ends; only settled year-end amounts are results.
