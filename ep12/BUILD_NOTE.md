# E12 "APR, interest rate and the number lenders don't headline" — Producer build note, OPENING, STAGE 1 STILLS (Mon 21 Dec 2026)

Status: opening stills built and self-checked; ready for QA (QA round 1 of 2 for the opening). No video rendered, no mix, nothing uploaded,
nothing marked Approved. Built from hub tab "Script: E12 APR" (approved by Darran in chat Mon 21 Dec 2026, as written: 1,180 words).
Scope: first three minutes only, stills first (same cheaper cycle as E05). Render only after QA passes the stills and the coordinator says go.

## Where the cut ends
Scenes 1 to 6. The cut ends at the end of scene 6 (the fee and the term) at **3:02.53** ("...loans of the same length." + 1.2 s hold).
Scene 5 ends at 2:30.44 (too short for "about 3 minutes"); scene 6 is the scene end nearest 3:00.

## Files (branch ep12, folder ep12/)
- Stills: `out/stills/e12_open_NN_<scene>_<moment>_<m>m<ss.ss>s.jpg` (20 stills, 1920x1080, timestamp in the name) + `out/e12_open_stills_contact_sheet.jpg`; `out/SHA256SUMS`.
- Build: `build/build.py` (cues | check | texts | ring | stills | preview), `build/timing.py` (word alignment), `build/figures.py` (on-screen figures, asserted),
  `build/figures_check.py` (the script's, unchanged, extracted from the hub tab), `build/measure.py` (clearances), `build/pacing.py` (gaps between developments, glyph cover),
  `build/narration.json` (all 14 scenes, voiced text, REFRESH marker removed), `build/script_scene_plan.txt`, `build/timeline.json`, `build/measured_margins.json`.
- Kit: house-style kit at commit 8f07f90 (this branch was cut from house-style, so the kit is at ../house-style), imported unchanged.
- Voice clips: `audio/s01.mp3, s03.mp3, s04.mp3, s05.mp3, s06.mp3` + `voice_tasks.json`, `SHA256SUMS`.
- No new pictures: calculator, coins, calendar, scale from the kit's assets.

## Stills (absolute time in the opening)
| # | Still | Time |
|---|---|---|
| 01-03 | Hook sound-off frames: 4.9% + "THE RATE ON THE ADVERT" from frame 0 | 0.00, 1.00, 3.00 s |
| 04 | Hook: 6.6% landed, highlighter, label, aside | 0:06.06 |
| 05 | Hook: LOAN A / LOAN B tags, £188 MORE highlighted | 0:15.13 |
| 06 | Hook: late APR tag | 0:18.45 |
| 07 | Sting | 0:22.25 |
| 08 | Scene 3: CIRCLE-1 ring on 7.7%, note and arrow | 0:30.17 |
| 09 | Scene 3: roadmap, four picture cards, "A simple example, not advice." | 0:45.52 |
| 10 | Scene 4: example bill, two lines | 0:59.74 |
| 11 | Scene 4: FOCUS 1 (net line "THE BILL (APR) 6.6%") | 1:03.96 |
| 12-13 | Scene 4: note + arrow, "Not in APR" tag; scene end | 1:24.23, 1:31.26 |
| 14-15 | Scene 5: calc sheet rows | 1:47.26, 2:11.84 |
| 16 | Scene 5: 6.6% highlighter, push to 1.12 | 2:18.33 |
| 17 | Scene 5: NEXT WEEK tag | 2:26.94 |
| 18-20 | Scene 6: dashed 4.9% line + first bar; orange 3-year bar; tag, end | 2:45.99, 2:51.27, 3:01.63 |

## Producer self-check (measured; QA-1 list)
| Check | Result |
|---|---|
| Figures | PASS. Script's `figures_check.py` re-run unchanged (python3 -I): "Episode 12 figures: all pass". `figures.py` recomputes and asserts every on-screen figure: 4.9%, 5.9%, £400, £10,000, £10,400, 6.6%, 7.7%, 6.15% / 6.61% / 7.69%, £192.15, £1,529, £195.28, £1,717, £188. |
| On-screen text = scene plan | PASS. All 62 scripted strings (label included) for scenes 1-6 drawn word for word; 85 drawn strings, 0 not in the scene plan (sting tagline excepted). |
| Narration = script | 5 clips voiced from narration.json (script tab text; the scene 5 REFRESH marker removed, line kept as written because E06 is still Thu 31 Dec per the Decisions log): 59 / 61 / 136 / 159 / 86 words = 501; all 14 scenes = 1,180 words as the script. No digits, £ or % in the narration (asserted). Durations 19.15 / 22.36 / 43.65 / 56.69 / 30.59 s. |
| Voice | Alistair l30f87tf05uxyknGdDw6, Eleven v4, default settings (Runway task ids in audio/voice_tasks.json). Tone check against an Episode 01 clip NOT possible (no E01 audio on the hub or file host), as for E05 and E10. Same voice and settings as E05; reads at 2.91 words/s against E05's 2.82 (opening). |
| Timings / cues | Scenes: s01 0:00-0:20.65, sting 0:20.65-0:23.25, s03 0:23.25-0:47.11, s04 0:47.11-1:32.26, s05 1:32.26-2:30.44, s06 2:30.44-3:02.53. T1 first evidence: 4.9% on screen at 0.00 s (spoken 1.2 s); 6.6% lands 4.68 s (spoken 4.23 s; scene plan about 4.6 s). T2 hook end 0:19.45 (plan ~0:26). T3 roadmap end 0:45.91 (~0:56). T4 first body payoff 6.6% on the calc sheet 2:16.63, highlighter 2:17.33 (~2:55). FOCUS 1 1:01.33-1:07.43. Scene 6 moment (orange bar) 2:50.47. The voice reads faster than the script's 145 wpm, so the full video will run about 7:20, not 8:45. |
| Fit check | PASS: 1,826 samples every 0.1 s, camera applied. Slides are not sampled (as E05 and E10). |
| Margins (min measured) | text inside card 10.6 px (rule 6); picture to text 54.0 px (20); picture to card it sits outside 67.5 px (40); text to frame edge 35.0 px; text to logo 24.6 px; text to disclaimer 53.5 px. No text on a picture; no card over the scene 6 chart. |
| CIRCLE-1 ring (scene 3) | 22 px translucent orange marker, open ends (gap 37.1 px), 17.4 px clear of the 7.7% glyph ink, 76.0 px from the card label, inside the card; note arrow tip 24.4 px outside the ring. |
| Logo option C | Kit hud(): on-dark lockup on an ink label, 1.5 deg tilt, tape, box x 44-332, y 26-124 on every shot; hidden on the sting (still 07). |
| Disclaimer | "General information, not financial advice" from frame 0 (still 01) on every frame, box x 1367-1876, y 1006-1054. |
| Labels (30 Nov rule) | "Example figures, not today's rates" bottom left on every shot of scenes 1, 3, 4, 5 and 6 (not on the sting). No pots or returns, so no "Illustration, not real returns". No year labels. |
| Moments / focus | Hook exempt (transform, swipe on 6.6%, swipe on £188 MORE). One per body scene: s03 marker ring on 7.7%; s04 FOCUS 1 only (headline key word coloured, no highlighter); s05 highlighter on 6.6% + push to 1.12; s06 orange bar arrives whole with a chime. Focus count in the opening: 1 (scene 10 has the second). |
| Pacing (longest spell without a development) | hook 2.9 s, roadmap 3.8, seven 3.6, bill 4.6, calc 5.5, bars 4.8 s (all <= 6 s; hook <= 3 s). 69 entrance/marker events. |
| Wording | £ on screen, "pounds" in the narration; no ISA, SIPP or 401(k); no personal question to viewers; no real lender, document or advert (example bill stamped EXAMPLE, "Illustration only · not a real document"); no reference to the business name anywhere in ep12/. |
| Glyphs | Every character on screen exists in its font (Oswald, Caveat, Anton, Inter). |
| Not applicable at this stage | AI-voice disclosure (end card, description, captions: render and later stages); loudness (-16 LUFS / TP): no mix yet; captions; Shorts; thumbnails. |

## QA round 2 of 2 hand-off (Mon 21 Dec 2026, evening): QA round 1 FIX 1
Changed scene only: scene 5 (1:32.26-2:30.44), still 17 (2:26.94). Everything else unchanged (other 19 stills byte-identical to commit 193a94c).
- FIX 1: the "NEXT WEEK: what to sort first, second and third" tag is now a two-line paper tag ("NEXT WEEK:" / "what to sort first, second and third"), type 24 -> 40 (Oswald), capitals 33.1 px high in frame (were about 21-24). It pops 0.9 s after "next week's video", once the camera has pulled back from the 6.6% push, and hops on "what to sort first".
- Measured: fit check PASS (1,826 samples every 0.1 s); tag box x 1278-1894, y 749-870 at 2:26.94; text inside the tag 10.5 px settled (8.0 px smallest during its pop, rule 6); 26 px from the frame edge; 57 px below the side note; on-screen text check passes (62 strings, 0 extra; the tag text is the scripted string split over two lines); longest spell without a development in scene 5 still 5.5 s.
- Darran (chat): E06 on Thu 31 Dec stands (scene 5 line and tag unchanged); the bar settle is acceptable as "appears whole"; hook with three figures and the ~7:20 runtime are fine as approved.

## Paid generations
Runway: 5 speech generations (Eleven v4, 2+2+4+5+3 = about 16 credits by the published rate). E05's opening used 5 clips (about 15) plus 1 image. No image or video generation. vidIQ: none.

## Interpretations for QA / Darran
1. Cut length: scenes 1-6 (3:02.5); stopping after scene 5 would give only 2:30. Scene 6's clip had to be voiced now (about 3 credits), it is reused in the full video.
2. Scene 6 "orange bar grows on 'seven point six nine'": the locked rule says bars appear whole and never grow from a stub, so the bar arrives whole (0.35 s settle from 90% scale, no stub) with a chime on the cue.
3. Scene 4: the payslip component's highlighter on the headline key word is replaced by an orange key word (the focus is the scene's one moment), as E05 scene 6. Its ring note is drawn as a handwritten note with an arrow to the bill line, without a ring, so the scene keeps one moment.
4. Scene 3: the note "same 4.9% rate, same £400 fee" is written when "four point nine per cent" is spoken; its arrow joins once 7.7% lands.
5. Hook: the scene plan gives no headline for the hook, so none is drawn; the token keeps "4.9% / THE RATE ON THE ADVERT" top left after the transform.
6. Pictures with no scripted text, for pacing: coins (scenes 4 and 5), calendar (scene 6, "less time to spread it over"). Scene 4 and 6 name no picture in the scene plan.

## Opening render (Mon 21 Dec 2026, evening, coordinator GO after QA round 1 FIX 1): ep12/out/e12_opening.mp4
- Render: build/render.py all (reuses audio/s01-s06; no new paid generation). H.264 veryfast crf 19, 1920x1080 30 fps yuv420p, AAC 192k 48 kHz; 182.53 s (0:00-3:02.53, scenes 1-6), 79.1 MB.
- Review copy for Darran: out/e12_opening_review.mp4 (crf 32, preset slow, tune animation, AAC 96k), 11.5 MB, 182.55 s.
- Loudness -16.0 LUFS integrated, true peak -1.9 dBTP (two-pass linear loudnorm + limiter). 48 effects (pop 21, slide 9, marker 9, whoosh 6, ticks 1 trimmed to the count, chime 1, sting 1).
- Render against the stills: 20 stills, 28-41 dB at the still times; re-measured at the nearest frame (one-frame seek offset) the low ones are 38-40 dB (same picture). Frame 0 disclaimer and logo regions 35.9 / 34.6 dB against still 01.
- Captions: out/e12_opening.srt, 43 cues, word for word the narration (asserted), "per cent" as spoken; the last cue (scene 6 hold) is the AI disclosure line word for word.
- Checksums: out/RENDER_SHA256SUMS. Full measured results: out/e12_opening_checks.json.

## CORRECTION, opening pacing (Mon 21 Dec 2026, evening)
The pacing figures given earlier for the opening (longest spell 5.5 s; hook 2.9 s) were wrong: the count included spoken cues where nothing changes on screen.
Recounted with real on-screen changes only (camera moves not counted): hook 5.3 s (from 0:15.33), sting 2.6, scene 3 3.5 and 3.8, **scene 4 8.2 s (0:48.26-0:56.49)**, scene 5 6.0 s (from 2:24.40), scene 6 5.7 s.
Scene 4 is over the 6 s guide; scene 5 is on it. Drawing and render unchanged (all 20 opening stills reproduce byte for byte). Proposed: add one small pulse in scene 4 with Darran's opening changes.

## STAGE 2 STILLS, scenes 7 to 14 (FF_PART=full), ready for QA round 1 of 2; no full render
- 18 stills (21-38) in out/stills_full/, sheet out/e12_full_stills_contact_sheet.jpg, sums out/STILLS_FULL_SHA256SUMS. Full runtime 7:21.61.
- Figures: figures_check.py passes unchanged; figures.py asserts every stage 2 figure. Text: all scripted strings drawn; additions listed below.
- Fit check PASS, 4,417 samples every 0.1 s over the full video. Smallest margins in build/measured_margins.json.
- Pacing, real changes only: longest 5.85 s (scene 11); the end card is still by design.
- Focus 2 of 2: 4:54.70-4:57.54 (small print). T5 GBP 6,116 roll 4:22.29; T6 question 4:36.34.
- Moments: s07 ring; s08 counter roll; s10 focus and 51% ring (both scripted); s12 highlighter on key line 2; s13 stamp.
- Text not in the scene plan: "Example lender" (invented lender), VS disc, card numbers, end card lines.
- Choices: 0% year turns green on the timeline; span label and counter subline drawn without the kit's highlighter/underline (one moment per scene); page_turn into scene 7.
- Voice: s07-s14, 8 clips, about 21 credits; none re-voiced. Episode total about 37. No images, video or vidIQ.

## QA round 2 of 2 (scenes 7-14) and FULL RENDER (Mon 21 Dec 2026, evening)
- Opening approved by Darran 20:12 UK. Only change since: "OR THE BILL?" lands at 0:52.00 on "APR stands for" (was 0:47.56). Frames differ only 0:47.6-0:52.3 (compared every 0.1 s).
- Still open: scene 4 has a second still spell, 7.8 s, 1:07.96-1:15.77. Not changed (opening frozen).
- Scene 7 ring: figure 17.6 px, line above 16.0, "interest" 26.0, open ends 32. Scene 12 key words ink on tint, 11.5 to 1.
- out/e12_full.mp4 is stored as e12_full.mp4.part0 and part1: `cat e12_full.mp4.part? > e12_full.mp4`, check with e12_full.mp4.sha256. 7:21.61, -16.0 LUFS, -1.7 dBTP, 111 effects, 99 caption cues; disclosure cue covers the last 12 s.
- Review copy: out/e12_full_review.mp4. No new credits.

## Thumbnails, publish pack and Short A stills (Mon 21 Dec 2026, evening)
- Thumbnails: pack/thumbs/ (thumbs.py; pictures drawn in code, 0 credits). A 6.6%, B GBP 6,116, C GBP 188. Darran's 14 Dec rule wants fresh pictures, so the script's calculator and calendar are not used. B's number is first on screen at 4:22, outside the 30-second rule; C was added as the compliant pounds option. Checks: pack/thumbs/thumb_checks.json.
- Publish pack: pack/e12_publish_pack.md, e12_description.txt, e12_shortA_description.txt (pack.py rebuilds them).
- Short A (Sat 26 Dec 16:00 UK, manual in YouTube Studio): shorts/stills/, sheet e12_shortA_sheet.jpg, measured checks e12_shortA_stills_checks.json; build/shorts_build.py (E05 code adapted). NOT rendered: stills first. 38.0 s including a 4 s end card.
  Every frame (1,141 at 30 fps): fit check 0 problems; largest empty band 149 px (limit 150); picture to text 22.2 px, picture to outside card 40.8, text in card 7.2, text x 212-868 (safe 110-870); blocks within 2 px of 540 after scene 1 (scene 1 sway 535.0-544.4, accepted on E05); dwell before slides 1.01 / 0.99 / 0.83 / 1.00 s; planned mix -16.0 LUFS, -2.0 dBTP; longest spell without a change 4.25 s.
  Text not in the script table: "+ Fee" is split from the amount; "£10,000 · 5 YEARS", "+ £400 FEE", "Interest rate" as section 5. The menu and bill pictures are drawn in code.
- Credits: 3 (one voice clip). Episode total about 40.

## Short A render and pack fixes (Mon 21 Dec 2026, late evening)
- Darran: thumbnails A and C (B moved to pack/thumbs/not_used/; A and C are both number-led, his choice); title option 1; Short A length 38.0 s accepted; menu picture kept for now, to judge on the render.
- Chapters corrected to 0:00, 0:23, 0:47, 1:32, 2:30, 3:02, 3:48, 4:36, 4:50, 5:41, 6:08, 6:40.
- shorts/e12_shortA.mp4 (master, 6.6 MB) and e12_shortA_review.mp4 (2.3 MB), e12_shortA.srt (16 cues), render_frames/ (0, 1, 3 s), e12_shortA_render_checks.json. Rendered from the QA-passed stills with no layout change.
- 1080x1920, 30 fps, 1,140 frames, 38.0 s; -16.0 LUFS, -1.9 dBTP; no black frames; all 37 stills match at 38.8 to 41.3 dB. No new credits.

## Short A, QA final round 2 of 2 (Mon 21 Dec 2026, night): slides 2 and 4
- All four slides now go up. Changed frames only: 16.60-16.97 s and 33.63-33.97 s; every other frame matches round 1 (41.9 dB or better) and the soundtrack is bit-identical (MD5). All 37 stills unchanged, byte for byte.
- Changed frames, every 1/30 s: fit 0 problems, no caption during a slide. File: 38.0 s, -16.0 LUFS, -1.9 dBTP.
- Voice text: the task record for c2cbc5dd holds 424 characters, identical to the script (80 words). "436" in voice_tasks.json was a wrong note, now corrected; nothing extra was sent.

## Short A, livelier boxes: stills for Darran (Tue 22 Dec 2026). No render, no credits
- build/shorts_jazz.py overrides the hook slide and the bill slide only; shorts_build.py and the QA-passed render are untouched. Stills in shorts/jazz_stills/: compare_1_hook.jpg, compare_2_bill.jpg, 14 before/after pairs, jazz_checks.json.
- Hook: textured paper blocks, printed stripes on the fee, bank and coins cut-outs; block sizes and scale unchanged. Bill: torn receipt, two paper slips with bank and coins, stripes on the fee, hand-drawn double total line. All words unchanged.

## Short A re-render with the livelier boxes (Tue 22 Dec 2026, morning)
- Darran approved the new look for both slides (09:12 UK). build/shorts_jazz_render.py renders it; shorts_build.py unchanged. All four slides still go up.
- Changed frames: 0-217 (0.00-7.23 s) and 501-641 (16.70-21.37 s), 359 in all; every other frame draws identically (47.2 dB or better in the encoded file). 14 of 37 stills re-made, 23 byte-identical.
- Soundtrack copied bit for bit from f387f02 (MD5 617aba8890c2888df2f262dea4a211c7), so the coins landing at 1.30 s and the fee picture's hop at 18.57 s have no pop of their own.
- Every frame checked (1,140): fit 0 problems, empty band 149 px, -16.0 LUFS, -1.9 dBTP, 38.0 s. No credits. Waiting for QA, then Darran.

## Thumbnail A, realistic iceberg (Tue 22 Dec 2026, morning)
- Darran prefers A and asked for a more realistic iceberg; C is set aside. pack/thumbs/thumb_a_real.py + iceberg.py draw it in code (0 credits). Files: e12_thumb_A_real.png, _1280.png (upload), _250.png, compare_A_before_after.png, thumb_A_real_checks.json. The earlier A files are kept.
- Words, number, stamp, logo and positions come from the same calls as before; only the picture and the soft glow behind it changed. Waiting for Darran.

## Short A, QA round 1 fixes on the livelier boxes (Tue 22 Dec 2026)
- Spacing: hook slide's bank and coins are about 13% smaller and moved outwards; never closer than 41.2 px to the 4.9%/£400 block on any frame (was about 20). Text and block unchanged. The approved stills in jazz_stills/ show them slightly larger.
- Sound: pop at 1.30 s (coins) and 18.57 s (fee hop). The kit's pop.mp3 peaks at -41.5 dBFS, about 30 dB below the other effects, so at the usual setting it is inaudible; these two are raised to a -20 dBFS peak. The five earlier pops in this Short keep their approved, practically silent level. Applies to the kit file wherever it is used.
- Changed frames against 5da4fa6: 0-217 only (0.00-7.23 s). Sound differs only around the two pops (overall level 0.009 dB); same voice clips and timing. -16.0 LUFS, -2.0 dBTP. 1,140 frames checked, 0 fit problems, no credits.

## Shorts B and C, stills (Tue 22 Dec 2026). Not rendered
- build/shorts_bc.py (Short A's code, which stays frozen, with the approved paper look); build/kitchen.py draws assets/kitchen.png (ray-marched in code, 0 credits). `python3 shorts_bc.py B|C stills`; render needs FF_GO=1.
- Voice: B 519 characters, C 514 characters, one clip each, 6 credits. Script text word for word. The clips have not been listened to or transcribed.
- B 40.4 s, C 41.7 s, including the 4 s end card. Every frame checked: 0 fit problems, bands 149 and 147 px at most (limit 150), pictures 42 px or more from blocks, dwell about 1.0 s before every slide, planned mix -16.0 LUFS, -2.3 dBTP.
- Text split or added against the script table, all from the approved narration: B "£10,000 KITCHEN", "THEN 24%", "FOR 12 MONTHS", "£192 A MONTH", "£6,116 INTEREST" again on the timeline; C "£10,000 AT 5.9%", "£911 INTEREST", "TOTAL REPAYABLE".
- Mix: B's first test mix ran 50 ms ahead of the picture (ffmpeg dropped the opening silence); fixed and checked against the voice stem. One fixed gain plus limiter replaces loudnorm. Pops raised to a -20 dBFS peak on B and C (Producer's suggestion, Darran not yet asked).
- The not-equal sign on C's closing card is drawn bold: the font's own reads as "=" at phone size.

## Shorts B and C, QA round 1 fix (Tue 22 Dec 2026)
- Short C slide 2: "£911 INTEREST" moved from centre x 540 to x 622, in line with the two lines above (box 344.8-735.2 to 426.8-817.2; to the calendar 46.4 to 86.3 px). Nothing else moved. Changed stills: C 13.92, 14.00, 16.00, 17.48, 18.00, 19.88, 20.00, 21.19, 22.00, 22.15 s and the sheet; all other stills, B included, are byte-identical. 1,251 frames checked, 0 fit problems.
- Draft titles and descriptions for B and C: pack/e12_shortB_description.txt, e12_shortC_description.txt and the hub. Not approved.

## Shorts B and C rendered (Tue 22 Dec 2026)
- Darran said to continue with the other Shorts (10:10 UK) after QA passed the stills. build/shorts_bc.py B|C render (FF_GO=1), then shorts_bc_verify.py. Upload masters shorts/e12_shortB.mp4 (6.8 MB), e12_shortC.mp4 (7.6 MB); review copies _review.mp4; .srt; _render_checks.json. No credits.
- B 40.41 s, 1,212 frames; C 41.68 s, 1,250 frames. Both -16.0 LUFS, -2.2 dBTP, no black frames, all four slides up, voice within 1 ms of the plan. Same picture and audio encode settings as Short A.
- Every frame matches the drawn frame at 36.9 dB or better. All 81 stills match at 35.5 dB or better except B 23.12 s (32.0 dB), a still taken mid colour sweep, a fraction of a frame from the nearest video frame.
- Waiting for QA on the renders, then Darran. The voice has been measured, not listened to.

## Shorts B and C, sound-only re-mix after QA render round 1 (Tue 22 Dec 2026)
- 12 pops the voice masked, or nearly, or that landed late, now carry a brighter layer: the same kit pop pitched up into 1 to 3 kHz, where the voice is weak. Every one of the 17 pops is now 5.8 dB or more above everything else playing in its best band over the first 60 ms. Across all bands together, many are still below the voice (down to -8.1 dB).
- Fill pops moved to where QA measured the fill as finished: B 10.465 to 10.40 s, B 11.932 to 11.80 s, C 32.093 to 32.00 s. Other pop times unchanged.
- build/shorts_bc_remix.py copies the picture streams (decoded MD5 identical), same voice clips and timing, .srt unchanged. -16.0 LUFS, -2.2 dBTP. Before and after per pop: shorts/e12_shortB_pop_checks.json, e12_shortC_pop_checks.json. No credits. Not listened to.

## Short B, one pop moved (Tue 22 Dec 2026, QA render round 2 of 2)
- The pop on the orange 24% row moved from 11.80 to 11.87 s. Measured in the master: pop starts 11.871 s, 4 ms after the 11.867 s frame, the first with 90% of the orange drawn (92.6% by my pixel count; 88.7% the frame before).
- Mix before encoding: every sample outside 11.80-12.35 s is identical. In both files only AAC packets 552-581 (11.76-12.40 s) are new; the other 1,866 are the previous bytes, spliced back in (a plain shorts_bc_remix.py write re-encodes them all). Decoders fill hiss with generated noise, so decoded samples elsewhere can differ slightly although the stored sound is the same.
- Picture and .srt identical, voice offset 1.0 ms as before, 40.41 s, -16.0 LUFS, -2.2 dBTP (review -2.1). Short C untouched. Not listened to.
