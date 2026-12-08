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
