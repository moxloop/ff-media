# E10 "Fixed or variable: who wins when rates move?" — Producer build note (30 Nov 2026)

Status: full episode built, Producer's own checks pass. Not QA'd, not reviewed by Darran, nothing uploaded or marked Approved.

## Full QA round 2 build (Mon 7 Dec 2026, evening) — after Darran's review of the opening (21:28)
- Scene 6: heading "DIFFERENCE OVER 2 YEARS"; "TRACKER CHEAPER BY" (blue, above the line) and "FIX CHEAPER BY" (orange, below) from the first bar; key "= TRACKER'S MONTHLY PAYMENT" for the boxed tags; direction asserted against figures.py. Still: out/e10_s06_chart.png. The chart appears in scene 6 only.
- Pictures (item 15, Darran's call): only scenes 8 (lock) and 15 (house), each until its figure lands. Title A and thumbnail thumbs_v2/e10_thumb_C2_1280.png set in the pack.
- Master re-rendered: out/e10_full.mp4.part0–4 (8:33.8, −16.0 LUFS, −1.7 dBTP, 126 effects), full review copy, audio, contact sheet, SHA256SUMS regenerated. Captions (160 cues) and chapters regenerate identically. Fit check PASS (2,056 samples); still-spell scan: nothing over 3 s except the 12 s end card. out/e10_opening_review.mp4 is the earlier opening cut (before the chart change), kept for the record.

## QA round 2 build (Mon 7 Dec 2026) — opening only, for Darran's review
- Darran asked (7 Dec 15:11) to see the opening before the full render: `out/e10_opening_review.mp4` = 0:00–3:11.1 (hook to the end of scene 6, the scene nearest 3:00), two-pass 3.5 Mb/s, 88 MB, −16.1 LUFS; checksum `out/e10_opening_review.mp4.sha256`. Build: `python3 build/build.py opening`.
- (Superseded the same evening: the full master was re-rendered, see above.)
- Item 1 (approved 7 Dec 15:11): scene 4 re-voiced whole (Runway task c46a2c7b-ae08-45de-a4f5-3667e603cfb5, Alistair l30f87tf05uxyknGdDw6, Eleven v4 defaults; median pitch 138 Hz vs 140 Hz for the old take); narration.json updated; 1,323 words; runtime 8:33.8 (+2.3 s).
- Items 2–14 fixed in the sources for the whole video (scenes 1–16): spoken-cue reveals, picture actions on their words, small pulses on re-spoken items, and camera reframes per design standard section 4 (zoom 1.0–1.06, none on the focus); scene 6 payment tags as drawn price tags hung on each bar and timed to the spoken payment, the arrow replaced by four ticks on the tracker-ahead bars; scene 13 underline removed; scene 14 focus line on a solid band; corner labels ride on their own sheet in every paper slide; scene 1 push in on the "?" to 1.27.
- Item 15 (held): `EXTRA_PICS` in build.py adds pictures per shot with no scene-code change. Item 18/19: tags cut to 5; MoneyHelper source dated (opened 23 Nov 2026, script section 4). Captions (160 cues), chapters, T1–T6 and end-screen times regenerated from the new timeline.
- Checks: fit check PASS on the whole video (2,056 samples, camera applied); figures 38 + 73 asserted; content scan (`camera removed, 4 per s, 0.02% pixel change, or a deliberate camera move`) finds no spell over 3 s with nothing new except the 12 s end card (plain by standard). Remaining soft spot: scenes 8 and 15 show a part-filled card (label and footer only) for about 5–8 s before their figure, which only a picture (item 15) or a script change would fill.

## Files (branch e10, folder e10/)
- Master: `out/e10_full.mp4.part0`–`part4` (byte split, under the 100 MB file limit). Rejoin: `cat e10_full.mp4.part* > e10_full.mp4`, then `sha256sum -c e10_full.mp4.sha256`. 1920×1080, 30 fps, H.264 crf 19, AAC 192k 48 kHz, 8:31.5.
- Review copy: `out/e10_full_review.mp4` (crf 30, AAC 96k).
- Final mixed audio: `out/e10_full_audio.flac`. Voice clips: `audio/s01.mp3`–`s16.mp3` (+ `voice_tasks.json`, `SHA256SUMS`).
- Build: `build/build.py` (kit: house-style branch, commit 8f07f90, imported unchanged), `build/figures.py`, `build/narration.json` (voiced text, italic REFRESH notes removed), `build/script_scene_plan.txt`, `build/timeline.json`, `out/contact_sheet.jpg`.

## Checks (all run in code)
- Figures: `figures.py` recomputes every figure in the script's section 4 and asserts them (ALL FIGURES OK). `build.py check` asserts that all 38 scripted on-screen figure strings are drawn word for word, and that every drawn string carrying a digit or £ (73) appears word for word in the script's scene plan (ruler tick labels £1,000–£1,400 excepted, generated from the asserted scale).
- Fit check: PASS, 2,047 samples every 0.25 s, camera applied (6 px card margin, pictures 20/40 px, no card over a chart, on-frame, logo/disclaimer/corner labels).
- Loudness: −16.0 LUFS integrated, true peak −1.6 dBTP (two-pass linear loudnorm + limiter).
- Narration: 15 clips, voiced verbatim (word counts match the script's narration check, 1,320 words); Alistair l30f87tf05uxyknGdDw6, Eleven v4 defaults.
- Cues: T1 £152.74 spoken and swiped at 0:09.0 (inside 10 s, on screen from frame 1); hook ends 0:33.2; roadmap ends 0:59.7; T4 "Four futures out of five" 3:04.4; T5 scene 8 at 3:46.7; T6 question card 6:18.0 (75.7% of the pre-end-card runtime); FOC-1 focus 7:17.5–7:27.3 (scene 14, line 3), the only focus moment.
- Sound: Episode 01 set only (pop 40, marker 30, slide 21, whoosh 19, chime 5, sting 1 = 116), music ducked under voice. No count-ups, so no ticks.
- Labels: "Example figures, not today's rates" bottom-left on scenes 1, 3 (opener), 4, 5, 7–10, 13–15; "Illustration, not real returns" on scene 6. AI disclosure on the end card exactly as script section 7 (two lines).

## Interpretations and open points for Darran
1. Scene 16: endcards.next_card has no approved Learnings row, so the script's fallback was built (reveals.stamp, stamp "NEXT TIME", "WHY SAVINGS SHRINK" in the figure slot, piggybank).
2. Runtime 8:31.5, not the script's 9:43 estimate: the voice reads at about 167 words a minute, not 145. Cue times moved accordingly (above).
3. Headline key-word highlighter kept only on scenes with no marked moment (4, 11, 12, 13), so every body scene has at most one highlighter.
4. The hook opens on the whole calculation sheet at zoom 1.10 (not tighter) so the sheet never runs under the disclaimer; the "?" push is gentle (1.14) so the sheet heading stays on frame. The house picture leaves before the push.
5. "example deal" handwritten tags added under the rates in scenes 4 and 5 (scene-plan rule "every rate on screen carries the tag 'example deal'").
6. Tone check against an Episode 01 clip not possible (no Episode 01 audio in the repo or hub); median pitch matches an earlier channel clip (137 Hz vs 134 Hz).
7. The script tab header still reads "draft awaiting Darran's approval"; built on the coordinator's word that Darran approved it in chat 30 Nov 19:37.
8. Repo branch is e10 / folder e10/ (as e08), while the STORE-1 row text says ep<N>.

## Shorts A, B, C (Tue 8 Dec 2026) — built for Darran's review, nothing approved, uploaded or scheduled
- Files (folder e10/shorts/): e10_shortA.mp4 (57.7 s, break-even 1.73 points), e10_shortB.mp4 (77.3 s, five futures £5,643 / £600),
  e10_shortC.mp4 (52.0 s, £3,928 exit charge); 1080x1920, 30 fps, captions burned in, .srt beside each; SHA256SUMS.
- Build: short_cuts.py -> cuts.json (cut points in pauses of the final long-video clips s01/s06/s07/s10, long-video caption cues),
  build_shorts.py A|B|C check|preview|render, qa_shorts.py (still-spell scan, pacing table, frames e10_shortX_frames.jpg).
- Voice: six new lines from script section 5 (hook + ending per Short), Alistair l30f87tf05uxyknGdDw6, Eleven v4 defaults,
  audio/voice_tasks.json (about 6 Runway credits). Everything else is the long video's final audio.
- Look: current Vox paper style (E22 Short template), colour cut-outs + E10 thumbnail artwork (assets/). Darran's notes: 0.85 s dwell
  after the last word + 0.4 s slide-up + 0.3 s land at every scene change; still scan (camera removed, captions masked) finds no spell
  over 3 s in any Short; Short A's chart says "ABOVE THE LINE: FIX CHEAPER" / "BELOW THE LINE: TRACKER CHEAPER"; Short B's chart
  "TRACKER CHEAPER BY" above / "FIX CHEAPER BY" below (as the approved long video).
- Checks: figures asserted from figures.py; fit check PASS (A 289, B 387, C 261 samples); -16.1/-16.1/-16.0 LUFS, TP -2.0/-1.9/-2.0;
  frame 0 shows the figure + noun label, first change by 1.0-1.5 s; FOC-1 focus only in Short C (aside 1.0-2.5 s);
  labels "Example figures, not today's rates" / "Illustration, not real returns"; AI disclosure on each end card and last caption.
- Open for Darran: hook A voiced "one point seven three points" as the table's hook line (QA note says spoken "nearly one and
  three-quarter points"); endings voiced as standalone lines (table shows them as continuations); B is 77 s; voice tone by ear;
  Facebook phone-screenshot logo check not done (logo as E08 A / E22, visible top y 168).

## Short A revision (Tue 8 Dec 2026, evening) — highlighter circle + ending "The cushion"; B and C NOT re-rendered
- Circle (Darran: "that orange line is crap ... like a highlighter pen ... doesn't completely join"): new hring() in build_shorts.py
  replaces the kit's thin ring() in the Shorts only (kit and the approved long video untouched; build/build.py still uses kit ring()
  at its lines 483 and 696). 22 px (20 px at the end card) house-orange stroke, multiplied onto the paper at 70% so the ink under
  it stays black; rounded-rectangle path, slight tilt, low-frequency wobble fixed per seed; starts top-left, runs 392 degrees and
  spirals out, so the tail crosses over and past the start (colour builds up where they cross). Same draw-on timing (0.6 s from
  h_far). hring_clear() asserts at least 6 px between the stroke edge and every text box (opening 10.0 px, end card 13.5 px).
  "POINTS" on the opening card moved 26 px lower to make room for the loop. Shorts B and C use no circle (B: underlines, swipes,
  ticks; C: underline), so they need no change.
- Ending: shA_close replaced by shA_cushion, voiced word for word "That head start is a cushion. Wiping it out takes nearly seven
  quarter-point rises in half a year. So the fix only pays off after a big, fast jump." (Alistair l30f87tf05uxyknGdDw6, Eleven v4
  defaults, Runway task 2d0cb0c5-9f9d-4480-a6d0-b4752829775b, about 1 credit). End card: "6-MONTH HEAD START" over £916 (the new
  circle at "a cushion"), then "≈ 7 QUARTER-POINT RISES" / "IN 6 MONTHS" at "nearly seven" (asserted: 1.73 / 0.25 = 6.92 rounds to 7),
  then the kraft small-print strip "Example deals: 5.97% fix vs 4.68% tracker, £200,000, early-Nov 2026 averages · one move, then
  held · a stress case, not a forecast" at "So the fix", underline at "big, fast jump". AI disclosure end card unchanged.
- Join at about 44 s: the head-start -> cushion scene change is a bridge (BRIDGE in build_shorts.py): 0.05 s dwell, slide lands
  0.1 s into the first word; voice to voice about 0.47 s, music bed continues underneath (no dead air). All other joins keep 0.85 s.
- "example deal" note added on the right of the 5.97% and 4.68% header strips (scene 7.3-21.9 s, QA minor).
- Result: e10_shortA.mp4 59.32 s (was 57.7), -16.1 LUFS, TP -2.0; fit check PASS (297 samples); still scan none over 3 s;
  .srt and SHA256SUMS updated; circle stills in shorts/review_circle/.

## Short A revision 2 (Tue 8 Dec 2026, evening) — coordinator's three fixes
- QA must-fix: the "Break-even rise / about 1.73 points" row on the calculation sheet (it faded in on the last word at about 43.7 s
  and flashed before the slide) is removed from Short A.
- Circle redrawn (the first version read as a closed rounded rectangle): now an irregular oval, tilted -3.5 degrees and lopsided
  (fuller right, flatter bottom), with low-frequency wobble and pressure (width varies about +/-15%). It starts top right, goes
  round once and finishes above and outside its start with a clear gap, then flicks off up and out with a tapered end; the ends never
  meet. Same 0.6 s draw-on timing. Clearance asserted at least 6 px from every text box (opening 6.1 px, end card 8.5 px). To make room,
  "ABOUT" on the opening card moved up 38 px and "POINTS" down 60 px (from the original); on the end card "6-MONTH HEAD START"
  moved up 18 px and £916 down 30 px.
- End card heading "THE CUSHION" (was "THE BREAK-EVEN RISE").
- Re-rendered: 59.32 s, -16.1 LUFS, TP -2.0, fit PASS, still scan none. Frame comparison with revision 1: scenes from 7 s to 43.7 s
  are unchanged (differences are encoder noise only); changes are on the opening card, the end of the calculation sheet, and
  the end card. The join still has about 0.47 s voice to voice.

## Shorts B and C new endings (Tue 8 Dec 2026, after Darran's 20:17 "b and c can be changed")
- Voice (Alistair l30f87tf05uxyknGdDw6, Eleven v4 defaults, about 2 Runway credits), word for word:
  shB_pay "So the fix's extra cost buys one thing: a payment that can't jump. Nobody knows which future arrives." (task a45d103f-...)
  shC_trade "That's the trade: a fix buys a steady rate, and leaving early is part of the price. The real charge is in each mortgage
  offer." (task e32d97e4-...). They replace shB_close / shC_close (spoken small print).
- B ending card: RATES -1 £5,643 AHEAD / RATES +2 £600 BEHIND cards, on-screen "Over 2 years · £200,000 example" and "one move
  six months in, then held", tag "the fix's extra cost buys / A PAYMENT THAT CAN'T JUMP" at "a payment that", scales at "Nobody knows".
- C ending card: "LEAVE THE FIX AFTER A YEAR", "Example 2% charge on a £200,000 loan", £3,928.48, "charged on what's still owed:
  2% of £196,423.95" (basis kept clear), tags "a fix buys / A STEADY RATE" and "leaving early is / PART OF THE PRICE" on the words,
  card "The real charge is in each mortgage offer" with an underline on "each mortgage offer" (keeps the last 3 s moving).
- Lessons from A applied: both endings bridged (BRIDGE: 0.05 s dwell, slide lands 0.1 s into the first word), voice to voice
  about 0.59 s (B, s06's own tail) and 0.48 s (C), music under, no dead air; no element enters within 1 s of any slide-out;
  one-word caption lines removed by _no_orphans() in the caption splitter (B had "£1,189.34," / "ahead." / "example.", C had
  "offer."); C's bare stretch 7-11 s fixed (the exit card arrives at "leaving a fixed deal" with "EARLY REPAYMENT CHARGE" until the
  example starts); B's chart payment tags enlarged (20 -> up to 27, sized to the bar slot) and the key (24 -> 30). Rates on screen
  already carry "example deal" (B context cards); C shows no rates.
- Results: e10_shortB.mp4 77.77 s (-16.1 LUFS, TP -2.0), e10_shortC.mp4 52.1 s (-16.0 LUFS, TP -2.0); fit check PASS (B 389, C 261
  samples); still scan none over 3 s in both; .srt, frame sheets, qa_B/qa_C, SHA256SUMS updated.
- Note: the caption orphan fix is in shared code; Short A was not re-rendered, so A's burned-in captions still show "jump." and
  "start." on their own. A re-render of A would pick the fix up (nothing else in A changes).

## Short B v3 (Tue 8 Dec 2026, after Darran's 20:36 note on bare "-1" / "+2") — Short A untouched (scheduled)
- Rate moves now say what moves and by how much: opening cards "BANK RATE FALLS 1 POINT" / "BANK RATE RISES 2 POINTS"; the second
  card shows "£600" large with "TRACKER BEHIND" below (matching "TRACKER AHEAD"). Five-futures bar labels "NO CHANGE", "+0.5 POINT",
  "+1 POINT", "+2 POINTS", "-1 POINT" (number over unit), with the axis label "BAR LABELS: CHANGE IN BANK RATE, SIX MONTHS IN"
  under the key ("4 of 5: tracker ahead" moved 20 px lower). Ending cards "BANK RATE -1 POINT" / "BANK RATE +2 POINTS" with
  "TRACKER AHEAD" / "TRACKER BEHIND". No new audio.
- e10_shortB.mp4 77.77 s, -16.1 LUFS, TP -2.0; fit check PASS (389 samples); still scan none; stills in shorts/review_B/.
