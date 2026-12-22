# Episode 6 "The money order": full episode

Status: built 22 Dec 2026 to the Long video standard. QA round 1 fixes made the same day; ready for the final QA round. Not approved, not published.

- `E06_full_episode.mp4` / `.srt`: the finished video, 6 min 53 s, 1920x1080, 30 fps, and its subtitles.
- 0:00 to 3:01 is the approved opening, redrawn from its own unchanged code and voice. The approved file in `ep6/trial-first-3-min` is untouched.
- `scenes2.js`: every scene after the opening. `scenes.js`: the opening; only its length, the logo label on the end card and an optional caption fade (unused in the opening) changed.
- `align_rest.py`: the narration from 3:01 as voiced, and its word timings. `cues_opening.js`: the approved opening's timings.
- `v6`-`v10.mp3`: new voice (same Runway voice as the opening). `sheet2.png`, `sprites2.py`: eight new pictures and how they were cut.
- `figs_full.py`: re-runs every figure. `still.py`: measures still spells. `audio.py`: sound mix.
- To rebuild: copy this folder over a copy of `ep6/trial-first-3-min` at /home/claude/e06, add chime, music, pop, sting and whoosh mp3s from branch house-style (sfx/), then `render.py FIRST LAST OUT.mp4` in parts, `audio.py`, and join.

- `segs.py`, `segs.json`, `assemble.py`: to change a few scenes, list them in `segs.py`, render those frame ranges as `seg_FIRST.mp4`, then `assemble.py` joins them to the master (`p1.mp4`, `p2.mp4`: full renders, not stored) and encodes once.

Money saved, as drawn: the £1,500 buffer is month one of the tank. It leaves the bucket as it enters the tank, so it is never counted twice. Month 23: £1,500 in the bucket. Month 38: £4,500 in the tank, bucket empty.

QA round 1 fixes: captions kept clear of the fixed labels in zooms; buffer and tank count to the spoken figure; minimum-payment rule on the label; savings and card interest named on the leak; bill, logo and captions kept clear.

Sources
- Card 25.09%: Bank of England database, series IUMCCTL, 30 Nov 2026 (read there directly on 22 Dec 2026).
- Savings 2.68%: Moneyfacts average easy-access rate, start of Dec 2026, https://moneyfactscompare.co.uk/news/savings/fixed-savings-rates-at-highest-in-over-two-years/
- Examples, not sourced rates: £200 a month spare, £1,500 a month of essentials, £3,000 card, 5% mortgage, pound-for-pound match.
- "Can take decades" (next-time line): 28 years if the minimum is 1% plus interest with a £5 floor, 15 years with a £25 floor. The label states the £5 rule. Episode 7 must state its rule too.
