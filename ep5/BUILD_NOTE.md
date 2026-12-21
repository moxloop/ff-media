# E05 "Why your savings are quietly shrinking" — Producer build note, OPENING, STAGE 1 STILLS (Mon 14 Dec 2026)

Status: opening stills built and self-checked; handed to QA (QA round 1 of 2 for the opening). No video rendered, no mix, nothing uploaded,
nothing marked Approved. Built from hub tab "Script: E05 inflation" (approved by Darran 14 Dec 2026 15:28).
Scope (Darran, 14 Dec): first three minutes only, stills only. Render only after QA passes the stills and the coordinator says go.

## Where the cut ends
Scenes 1 to 6. The cut ends at the end of scene 6 (bank rate) at **2:57.34** ("...Your rate is another." + 1.2 s hold).
Scene 5 ends at 2:10.75; scene 7 would end at about 3:44 (est.), so scene 6 is the scene end nearest 3:00.

## Files (branch ep5, folder ep5/)
- Stills: `out/stills/e05_open_NN_<scene>_<moment>_<m>m<ss.ss>s.jpg` (19 stills, 1920x1080, timestamp in the name) + `out/e05_open_stills_contact_sheet.jpg`; `out/SHA256SUMS`.
- Build: `build/build.py` (cues | check | texts | stills | preview), `build/timing.py` (word alignment), `build/figures.py`, `build/figures_check.py`
  (the script's, unchanged), `build/measure.py` (clearances), `build/pacing.py` (gaps between developments, glyph cover), `build/make_pictures.py`
  (new pictures), `build/narration.json` (voiced text, REFRESH markers removed), `build/script_scene_plan.txt`, `build/timeline.json`, `build/measured_margins.json`.
- Kit: branch house-style, commit 8f07f90, imported unchanged (FF_KIT defaults to ../house-style).
- Voice clips: `audio/s01.mp3, s03.mp3, s04.mp3, s05.mp3, s06.mp3` + `voice_tasks.json`, `SHA256SUMS`.
- New pictures (drawn in code, 0 image credits): `assets/trolley.png`, `assets/loaf_y00.png` ... `loaf_y10.png` (year 0 to 10).

## Stills (absolute time in the opening)
| # | Still | Time |
|---|---|---|
| 01-03 | Hook sound-off frames | 0.00, 1.00, 3.00 s |
| 04 | Hook: highlighter on £9,101 | 0:10.14 |
| 05 | Calc sheet: £12,838 highlighted ("never once goes down"), own camera | 0:12.99 |
| 06 | Calc sheet: rate rows highlighted (HK-6) | 0:16.31 |
| 07 | Calc sheet: push on the total | 0:20.45 |
| 08 | Sting | 0:23.53 |
| 09 | Scene 3: ring on £7,089 | 0:33.62 |
| 10 | Scene 3: roadmap, four picture cards | 0:48.92 |
| 11 | Scene 4: basket collage, three-line card, ONS source | 1:22.99 |
| 12 | Scene 4: counter £103.50 after the roll | 1:33.88 |
| 13 | Scene 5: number transform £20 -> £14.18 | 1:55.35 |
| 14-15 | Scene 5: loaf at just over 14 slices; with the £20 tag | 2:05.24, 2:09.75 |
| 16 | Scene 6: Bank Rate tag, headline | 2:28.38 |
| 17 | Scene 6: versus cards before the focus | 2:39.16 |
| 18 | Scene 6: FOCUS 1 (real-figures tag) | 2:45.36 |
| 19 | Scene 6: end state (AHEAD, note) | 2:56.44 |

## Producer self-check (measured; QA-1 list)
| Check | Result |
|---|---|
| Figures | PASS. Script's `figures_check.py` re-run unchanged (python3 -I): "Episode 05 figures: all pass". `figures.py` asserts every on-screen figure: £10,000, £12,838, £9,101, £7,089, £103.50, £14.18, 2.53%, 3.5%, 3.6%, 2.68%, 3.75% -> 4.00%; loaf 20/1.035^10 = 14.18 slices drawn to scale (asserted in make_pictures.py). |
| On-screen text = scene plan | PASS. 62 scripted strings for scenes 1-6 all drawn word for word; 117 drawn strings, 0 not in the scene plan (sting tagline and the component's "VS" disc excepted). |
| Narration = script | 5 clips voiced from narration.json (script tab text, REFRESH markers removed): 58 / 62 / 129 / 97 / 126 words = 472; whole narration 1,173 words as the script. No digits, £ or % in the narration text (asserted). Durations 20.43 / 24.53 / 43.55 / 33.65 / 45.09 s. |
| Voice | Alistair l30f87tf05uxyknGdDw6, Eleven v4, default settings (Runway task ids in audio/voice_tasks.json). Tone check against an Episode 01 clip NOT possible (no E01 audio on the hub or file host), as for E10. |
| Timings / cues | Scenes: s01 0:00-0:21.93, sting 0:21.93-0:24.53, s03 0:24.53-0:50.56, s04 0:50.56-1:35.60, s05 1:35.60-2:10.75, s06 2:10.75-2:57.34. T1 £9,101 drops in at 0.6 s, fully on screen 0.9 s (script: inside 2.6 s), spoken 7.97 s, swipe 8.1 s. T2 hook end 0:20.73 (script ~0:24). T3 roadmap end 0:49.36 (~0:54). T4 £103.50 roll 1:30.16-1:31.4 (~1:44). FOCUS 1 2:39.56-2:47.8 (script ~3:05; the voice reads faster than 145 wpm). |
| Fit check | PASS: 1,774 samples every 0.1 s, camera applied (also PASS at 0.25 s, 710 samples). Slides are not sampled (as E10). |
| Margins (min measured) | text inside card 10.6 px (rule 6); picture to text 26.6 px (20); picture to card it sits outside 48.2 px (40); text to frame edge 27.9 px; text to logo 17.6 px; text to disclaimer 120.2 px. No text on a picture; no card over a chart (no charts in the opening). |
| Logo option C | Kit hud(): on-dark lockup on an ink label, 1.5 deg tilt, soft shadow, tape top right; box x 44-332, y 26-124, same size every shot; hidden on the sting (still 08). |
| Disclaimer | "General information, not financial advice" from frame 0 (still 01) on every frame, box x 1367-1876, y 1006-1054. |
| Labels (30 Nov rule) | Hook myth part: "Illustration, not real returns" + "Example figures, not today's rates" (corner, from 0.0 s); calc sheet: both as the sheet footer (as scene plan); s03 circled card footer "Illustration, not real returns"; s04: "Example figures..." corner; s05 number transform: both (its aside shows 3.5%); s05 loaf: "Illustration..."; s06: "Example figures..." corner. No year labels anywhere. |
| REFRESH | As in the script, dated: CPI 3.6% "12 months to Oct 2026" + "ONS, consumer price inflation, released 18 Nov 2026" (s04), "CPI 3.6% (ONS, 12 months to Oct 2026)" (s06); Moneyfacts 2.68% "(Moneyfacts, Dec 2026)"; Bank Rate "3.75% -> 4.00% (5 Nov 2026)". Nothing about the 17 Dec decision. Not re-checked live (instruction: as in the script). |
| Moments / focus | One per body scene: s03 marker ring on £7,089; s04 counter roll (component underline removed from the sub line); s05 number transform with its swipe; s06 FOCUS 1 only (headline key word coloured, no highlighter). Hook exempt. Focus count in the opening: 1 (scene 13 has the second). |
| Pacing (no development longer than) | myth 3.8 s, sheet 2.8, s03 5.0, roadmap 4.2, basket 4.5, counter 2.1, note 5.4, loaf 4.0, bank 5.7 s (all <= 6 s; hook <= 3.8 s). |
| Wording | £ on screen, "pounds" in the narration; no ISA, SIPP or 401(k); no personal question to viewers; no Moxloop anywhere in ep5/. |
| Glyphs ("digits issues") | Oswald and Caveat have no "->" glyph: the Bank Rate tag is set in Inter Bold; the loaf note "20 slices -> just over 14" has its arrow drawn as a marker stroke. All other characters on screen are in their fonts. |
| Not applicable at this stage | AI-voice disclosure (end card, description: later stages); loudness (-16 LUFS / TP): no mix yet; captions; Shorts; thumbnails (later, locked approach). |
| Learnings log | Not re-read in this run (coordinator limited the tabs). Rules the script names (HK-1/5/6/11/12, FOC-1, 30 Nov labels, QA-1, QA-3, STORE-1) applied. QA checks the full Approved list. |

## Paid generations
Runway: 5 speech generations (scene narration, Eleven v4, about 15 credits by the published rate: 2+2+4+3+4). No image or video generation. vidIQ: none.

## Interpretations for QA / Darran
1. Hook frame 0 shows the myth card (myth_vs_reality opener); £9,101 lands at 0.6 s. The scene plan asks for it inside 2.6 s; the skill's generic "number in the first frames" is met from 0.6 s, not frame 0.
2. Loaf drawn in code in colour (duotone made it read as a grey block); trolley drawn in code, duotone like the library pictures. Bag stays the same size, bread shrinks one year at a time to 14.18 slices.
3. Pictures without text added for pacing: shrinking coins (s05 opening), trolley (s06 part one, s04 "Same trolley").
4. Focus: while the real-figures tag grows and returns, the rest is dimmed and treated as background in the fit check.
5. Highlighter colours on the calc sheet: green on 2.53% and £12,838, orange on 3.5% a year and £9,101.
6. Picture index on the hub: trolley and loaf still to be added (script hand-off asks for it).

## QA round 2 of 2 hand-off (Mon 14 Dec 2026, evening): fixes for QA round 1 + Darran decisions 1 and 2
Changed scenes only (everything else unchanged; timings unchanged; previous stills are in commit 56e57bb for comparison):
- FIX 1 (scene 3, still 09, 0:24.53-0:34.52): the kit ring is replaced by `hring()` in build.py: 22 px house-orange marker multiplied onto the
  paper at 72% (ink under it stays dark), rounded-oval path with wobble and pressure taper, starts top right, runs about 340 deg and ends
  above and outside its start (open gap 54.7 px between the stroke ends). Clearance measured on the glyph ink (comma tail included):
  17.5 px from the stroke edge to the nearest ink; 76.0 px to the card label; 17.0 px to the footer; stroke inside the card.
- FIX 2 (hook, stills 02-04, 0:00-0:11.16): "in today's money" now fades in with the figure (0.9 s), so it is on screen by the swipe (8.1 s).
- DECISION 1 (scene 5 loaf shot, stills 14-15, 1:56.40-2:10.75): loaf rebuilt as a fanned sliced loaf on a bread board. Each slice is one
  Runway picture of a bread slice (`build/runway_src/bread_slice.png`, task 16313acc-2b00-47c9-99bd-3c74107ff108); the loaf is assembled in
  `build/make_loaf.py`: year k shows floor(n) whole slices + a part slice frac(n) x slice thick, n = 20 / 1.035**k (year 0: 20, year 10:
  14 + 0.18 = 14.18; asserted). The board keeps its length, so the empty board shows what has gone. Colour cut-out with the house border.
- DECISION 2 (scene 4 basket shot, still 11, 0:50.56-1:23.99; scene 6, stills 16-19, 2:10.75-2:57.34): the corner label
  "Example figures, not today's rates" is removed from those two shots; each figure is tagged instead with a small paper tag:
  **"Example"** (peach) on example figures and **"Real, dated"** (grey) on real figures. Scene 4 card: "Example" over "Our example: 3.5%";
  "Real, dated" over "Real CPI, 12 months to Oct 2026: 3.6%" and "Bank of England target: 2%". Scene 6: "Real, dated" on the Bank Rate tag
  and on the real-figures tag; the example cards keep their "EXAMPLE" sub-line. The corner label stays on the hook, the scene 4 counter
  shot (example figures only) and scene 5.
Measured (changed stills): fit check PASS, 1,774 samples every 0.1 s, camera applied; on-screen text check: all scripted strings drawn,
0 strings outside the scene plan except the two new tags; smallest text-in-card margin 7.4 px (the new tags), picture-text 26.6 px,
picture-card 48.2 px; pacing unchanged (longest gap 5.7 s).
Paid generations this round: 1 Runway image (seedream-5-pro, 1K, transparent). No video, no vidIQ.

## Extra fix batch after QA round 2 (Darran authorised, Mon 14 Dec 2026, about 16:30)
Changed stills only: 09 (scene 3), 11 (scene 4 basket), 14-15 (scene 5 loaf), 17 and 19 (scene 6; 18 shows the same new tags under the focus dim).
1-2. Still 11: three tags, one per line: "Example" / "Real, dated" / "Real, standing target" (the 2% line; Darran, 14 Dec ~16:16). Measured: tag to the
     line above 22.7 px (both lower tags; the top tag has only the card edge above it), tag to its own line below 7.8 / 7.8 / 6.2 px.
3. Still 09: ring narrowed on the right only (thickness 22 px and open ends kept): ring right edge x 1127.4, arrow tip x 1149.5, arrow to ring 19.1 px;
   glyph ink clearance 17.5 px; open gap 47.1 px; footer 17.0 px.
4. Stills 14-15: the 0.18 part slice is a thin slice seen side-on (0.18 x the slice width = 56 px, crust both edges, rounded top, no lobes or notch),
   standing 14 px clear of the front face; 14 whole slices + 0.18 at year 10, 20 at year 0 (asserted). Loaf in colour, approved by Darran (14 Dec ~16:17);
   no duotone version made.
5. Stills 17 and 19: "Example" tag on both example cards (above the picture, beside the header): about 19 px below the header strip (QA measured; my
   37-38 px figure was wrong), 151-154 px clear of the
   line above on card A; picture 40+ px clear (fit check).
Checks: fit check PASS, 1,774 samples every 0.1 s; on-screen text check passes (new tag strings allowed: Example, Real, dated, Real, standing target);
smallest text-in-card margin 7.4 px. Paid generations in this batch: none.

## Opening render (Mon 14 Dec 2026, after the stills GO): ep5/out/e05_opening.mp4
- Stills 03, 04, 12, 13, 16 restored from 75e93ec; 01-08, 10, 12, 13, 16 byte-identical to 75e93ec. The build now forces PYTHONHASHSEED=0
  (the kit seeds tag paper shapes with hash()), so every run draws the same frames.
- Render: build/render.py all (reuses audio/s01-s06 clips; no new paid generation). H.264 preset veryfast crf 19, 1920x1080 30 fps yuv420p,
  AAC 192k 48 kHz; 177.34 s (0:00-2:57.34, scenes 1-6). Measured results in out/e05_opening_checks.json:
  loudness -16.0 LUFS integrated, true peak -2.0 dBTP (two-pass linear loudnorm + limiter); 58 effects (pop 21, marker 11, slide 10, whoosh 9,
  chime 3, ticks 3 trimmed to their counts, sting 1); every one of the 19 stills matches the render at its timestamp (PSNR 35.3-41.1 dB, i.e. same
  picture, only codec/JPEG noise); frame 0 disclaimer and logo regions match still 01 (35.9 / 34.6 dB).
- Captions: out/e05_opening.srt, 41 cues, word for word the narration (asserted), timed from the word alignment, "per cent" as spoken;
  the last cue (2:56.14-2:57.34) is the AI disclosure line word for word. In the full episode it also goes on the end card and in the description.
- Longest spell with nothing new (build event scan): 5.7 s (scene 6); hook <= 3.8 s.

## STAGE 2 stills (Mon 14 Dec 2026, evening): scenes 7-15, end card, Shorts first frames, thumbnails. Opening frozen (approved 19:30).
- Approved opening untouched: the opening stills, out/e05_opening.mp4 and its build functions are unchanged. The full timeline adds a paper slide
  out of scene 6 at 2:56.54-2:57.34 (the opening cut simply ended there); the opening part of the full render uses the same seed as the approved render.
- Voice: s07-s15 voiced (Alistair l30f87tf05uxyknGdDw6, Eleven v4 defaults; tasks in audio/voice_tasks.json; about 24 credits). s01-s06 reused.
  Narration 1,173 words over 14 clips (asserted, = script). Full runtime 7:33.77 (453.77 s) including the 12 s end card.
- Stills: out/stills_full/e05_full_20 ... 38 (19 stills, timestamps in the names) + out/e05_full_stills_contact_sheet.jpg.
- Checks (whole video, measured): fit check PASS, 4,538 samples every 0.1 s, camera applied; on-screen text: every drawn string is in the script's
  scene plan or is one of the approved tags (Example / Real, dated / Real, standing target), and every stage-2 scripted string is drawn (three are
  drawn only mid-scene and are checked in their stills: the NEXT tag (still 22), the real-figures tag line 1 (still 27), the focus note (still 34));
  figures asserted in figures.py (all stage-2 values) and figures_check.py passes; smallest clearances: text in card 7.4 px, picture-text 26.6 px,
  picture-card 48.2 px, text-logo 13.9 px, text-disclaimer 11.0 px; longest spell without a development per shot <= 5.9 s (end card 12 s plain by
  standard); focus moments 2 (scene 6, scene 13); CIRCLE-1 ring also on scene 8's -1%.
- Labels: corner "Example figures, not today's rates" only where only example figures show (scenes 7, 8, 10, 14; 10 also "Illustration, not real
  returns"). Scene 9: "Example" tag beside the headline, "Real, dated" on the real-figures tag, the chart's own "Illustration, not real returns".
  Scene 12: "Real, standing target" over the 2% TARGET card, "Example" before the limit note.
- End card: "Click the logo to subscribe" and the disclosure word for word ("The narration is an AI-generated voice." / "General information only,
  not financial advice.") from the first frame of the card, 14.5 s in all (2.5 s of "Thanks for watching" + the 12 s end card); nothing at x < 960.
- Shorts: shorts/stills/e05_short{A,B,C}_t0.0s/1.0s/1.5s/3.0s.jpg and _endcard.jpg (build/shorts_frames.py, FF_ORIENT=v): frame one shows the £ figure
  with its noun label (A £9,101 "WHAT £10,000 IN SAVINGS / BUYS AFTER 10 YEARS"; B "£97 SHORT" + "AFTER A YEAR OF INTEREST"; C the myth
  "A £20 NOTE IS ALWAYS WORTH £20"), no count-up; first change from 1.0 s (A stamp "BALANCE: £12,838"; B row "Interest earned £253"; C myth crossed
  out and £14.18 dropping in), landed by 1.5 s; end cards carry the "Next:" line and the disclosure word for word; fit check 0 problems on all 15 frames.
  Hook lines (script): A 17, B 16, C 17 words. Captions and voice come at the Shorts render.
- Thumbnails: pack/thumbs/e05_thumb_{A_pounds,B_percent,C_picture}.png (+ _1280 upload, _250 preview), thumbs.py, thumb_checks.json, src/ (3 Runway
  images, seedream-5-pro 2K). Bottom-right corner empty on all three; text 41.2 / 28.0 / 143.9 px clear of the picture; uploads 0.77 / 0.66 / 0.54 MB.
  Numbers in the first 30 s: £9,101 (0:00.6), 3.5% and 2.53% (calc sheet 0:11), £12,838 (0:11).

## Stage 2 QA round 2 of 2 hand-off (Mon 14 Dec 2026, late): A (video) and B (Shorts) fixed in one batch; thumbnail A stamp moved (C1)
Changed: video stills 31, 32, 34 (only); all 15 Shorts frames; thumbnail A. Opening, other video stills and thumbnails B and C unchanged.
- A1 still 34: focus card 245-1685 px wide (clears the dimmed row's value past x 1665). A2: "this is the line to find" is a paper tag
  (ink on card) at x 336-793, left of the statement (x 1060+). A3 still 31: limit note raised 32 px: underline at y 950 (56 px above the
  disclaimer top 1006), "Example" tag y 892-934. A4: the kit's blue blob behind card 3 is drawn kraft (no blue in scene 12).
  A5: scene 12's two shots share one still camera: headline cap top y 178 in stills 31 and 32.
- B1: Shorts HUD moved to the approved position (Learnings row 188): logo y 168-232, disclaimer label centred on the logo's line.
  B2: layouts centred on x 540 (content centre 525-540 px in all frames) and filled from frame one; largest empty band in y 290-1340:
  A 114/52/65/65, B 144/144/133/132, C 124/124/52/52 px at 0/1/1.5/3 s, 10 px on end cards (all <= 150). The picture on screen from frame one
  slides aside as the first change lands. B3: the standard label "Example figures, not today's rates" on all three from frame one and on the
  end cards (the handwritten "example figures" removed). Fit check 0 problems on all 15 frames.
- C1 thumbnail A: stamp moved 45 px down: 41 px clear of the £9,101 ink, 30 px clear of its drop shadow. B and C byte-identical.
- Video fit check PASS (4,538 samples every 0.1 s); text check passes. No paid generation in this batch.

## Full video render (Mon 14 Dec 2026, after the GO): out/e05_full.mp4.part0-2 (rejoin: cat e05_full.mp4.part* > e05_full.mp4; sha256 in e05_full.mp4.sha256)
- build/render.py all (prefix f, 24 segments), PYTHONHASHSEED=0. H.264 veryfast crf 19, 1920x1080 30 fps yuv420p, AAC 192k 48 kHz; 453.77 s (7:33.77).
  Review copy out/e05_full_review.mp4 (crf 30, 27 MB). Voice: the 14 existing clips (no new generation). Checks: out/e05_full_checks.json,
  out/e05_full_voice_alignment.json.
- Loudness -16.0 LUFS, true peak -1.7 dBTP. 112 effects (pop 39, marker 22, slide 22, whoosh 20, chime 5, ticks 3, sting 1).
- All 38 stills match the render at their timestamps (PSNR 35.2-41.6 dB; scene 8 ring 40.4, scene 13 FOCUS 2 41.6, end card start/last 40.8/40.9).
  Frame 0 disclaimer / logo regions 35.9 / 34.6 dB against still 01. The opening part matches the approved opening render (identical to 10 s, then
  41-44 dB: encoder segment boundaries only).
- Voice: each clip starts at scene start + 0.30 s; measured onsets on a voice-only stem 0.03-0.09 s after that (the clips' own lead-in).
  Captions: out/e05_full.srt, 102 cues, word for word the narration (asserted); each scene's first cue at the planned voice start (0.03-0.09 s
  before the measured onset); last cue = the AI disclosure line word for word, 7:21.77-7:33.77 (the whole 12 s end card).

## Shorts A, B, C video build (Tue 15 Dec 2026): Short C £14.18 block centred; video build BLOCKED on narration
- Existing Short videos: none. Branch ep5 holds only the 15 Shorts stills (shorts/stills/), the sheet and build/shorts_frames.py; no Short mp4, voice
  clip, captions or render script; the hub notes record none either. Nothing to reuse beyond the stills build.
- Darran (15 Dec 09:00, "go for your recommendation"): Short C's £14.18 block ("10 YEARS LATER" tag, "WHAT IT BUYS, IN TODAY'S MONEY", £14.18, "at 3.5% a year")
  is centred on x 540 like A and B. Measured centres: tag 535, line 535.5 (x 276-795), £14.18 535 (x 311-759), note 538. Coins now land at
  (825, 1165), 110 px (box x 779-863, y 1106-1220): 40.2 px from the nearest text at 1.5 s, 43.5 px at 3.0 s; 47.9 px from the label card.
  Coins slide 1.0-1.25 s (was 1.0-1.5 s) and the "10 YEARS LATER" tag pops at 1.1 s (was 1.0 s) so the slide never crosses text.
  Fit check Short C 0-3 s every 0.01 s (301 samples): 0 problems (before: transient problems at 1.05-1.1 s). Text x range 165-855 (safe area 110-870).
  Changed stills: shortC_t1.5s, shortC_t3.0s (+ the sheet). A, B and all other C stills byte-identical. Largest empty band C: 124/124/48/48 px.
- BLOCKED: the Shorts' scripted spoken lines (Script tab section 5 hook lines, bridges, endings) are not in any existing voice clip, and the middle
  of each Short is not written out (endings start with "..."). Building from the long-video clips alone would reword the script. Needs Darran's
  decision (new voicing, about 6 Runway credits) and the Script writer's full Short narration. No paid generation made; no Short rendered.

## Shorts A, B, C finished videos (Tue 15 Dec 2026, about 09:45 UK): QA round 1 of 2 for each Short
Built from "Script: E05 inflation" section 5, "Shorts narration for approval (Script writer, Tue 15 Dec 2026)", approved by Darran in chat 15 Dec ~09:15.
- Files (shorts/): e05_short{A,B,C}.mp4 (1080x1920, 30 fps, H.264 crf 19, AAC 192k 48 kHz), e05_short{A,B,C}.srt, e05_short{A,B,C}_checks.json,
  audio/sh{A,B,C}_{hook,end}.mp3 + audio/voice_tasks.json; stills/ and the first-frames sheet rebuilt (logo strip only, see below).
  Build: build/shorts_build.py (A|B|C plan | check | sheet | render); build/shorts_frames.py (stills; logo fix).
- Voice: only the NEW lines voiced (hook + bridge as one clip, ending as one clip, per Short): Runway Eleven v4, Alistair l30f87tf05uxyknGdDw6,
  default settings, 6 calls, about 6 credits. VERBATIM lines cut from the long-video clips inside the pauses around them (A: s09 8.85-12.77,
  s01 13.31-17.44; B: s07 11.95-15.14 and 16.99-25.54; C: s05 1.64-10.71 and 31.14-33.47); each cut asserted word for word against the
  scene narration and its word alignment. No other generation; vidIQ none.
- Lengths: A 28.89 s (end card 3.5 s), B 28.75 s (3.5 s), C 29.95 s (end card 2.25 s: what is left of 30 s).
- Frame one to 3.0 s and the end cards are the approved still build, unchanged (rendered frames identical to shorts_frames.py at 0.0/1.0/1.5/3.0 s
  and the end card; render vs still JPEGs 38.5-41.9 dB above the caption band).
- On screen after frame one (script section 5 on-screen implications): A rows "Prices rising / 3.5% a year" and "Interest rate / 2.53%" on their
  spoken cues (20.04 s, 22.61 s) under the scene 1 card line "£10,000 in an average easy-access account"; B keeps "AFTER A YEAR OF INTEREST" on
  screen, rows "Interest earned / £253", "Balance after a year / £10,253" (8.95 s), "Same goods now cost / £10,350" (label 15.42 s, value 17.93 s),
  scene 7 footnote "Example: prices up 3.5%" (12.98 s), "£97 SHORT" with the CIRCLE-1 ring in the ending; C: trolley, "£20" shrinking on
  "a little less" / "quietly shrinking" / "just a smaller one", then "10 YEARS LATER / £14.18" with "Example" + "Our example: 3.5%" (22.49 s) and
  "Real, standing target" + "Bank of England target: 2%" (24.72 s). Standard label "Example figures, not today's rates" throughout (pulses on
  "These are example figures").
- Fixes found by the self-check (frame-one animation only, stills unchanged): B calculator slide 1.0-1.1 s (was 1.0-1.5 s) and the
  "Interest earned / £253" tag pops at 1.06 s (was 1.0 s), so the slide never comes within 40 px of the tag; B headline words drop in no higher
  than y 296 (were briefly above the safe area at 1.35-1.45 s).
- Logo: Learnings row 188 puts the visible logo label at y 168-232 (as E08, E22, E10). The 14 Dec stills had the HUD box (tape included) at 168,
  so the visible label sat at y 194-256. shorts_frames.py now moves the HUD up 26 px: measured visible label y 168-230 in all three renders;
  disclaimer stays centred on the logo's line. The 15 stills differ from cf830e8 only in rows y 164-264.
- Self-check (measured): fit check PASS, every 0.1 s (A 289, B 288, C 300 samples) plus frame one every 0.01 s 0-3.2 s (321 each);
  content centre 525-545 px; largest empty band (y 290-1340) after 3 s: A 80, B 132, C 120 px; frame-one stills 48-144 px (unchanged);
  loudness A -16.1, B -16.1, C -16.0 LUFS; true peak A -2.0, B -1.9, C -2.0 dBTP; voice segments levelled to -20 LUFS before the mix
  (raw spread -18.9 to -21.1); captions .srt word for word (asserted), 13 narration cues + the disclosure word for word over the end card;
  burned-in captions one line, Oswald 40, band y 1352-1436, no one-word lines; longest spell with nothing new A 3.26 s, B 3.04 s, C 3.12 s;
  effects 14 / 14 / 15 (Episode 01 set); figures from figures.py (asserted) and figures_check.py passes.
- Not possible here: tone check against an Episode 01 clip (no E01 audio on the hub or file host, as before); automatic speech recognition
  of the new clips (model host blocked). New clips are the same voice, model and settings; pause structure and length match the text.

## Shorts A, B, C round 2 STILLS (Tue 15 Dec 2026, about 11:40 UK): QA round 2 of 2, stills-first (QA-3); NO final render yet
Darran (chat ~10:55): A's bridge reworded "Here's where the other money goes." (1 new Runway clip shorts/audio/shA_bridge.mp3, about 1 credit;
shA_hook now used only up to "worth."); 30 s is a guide, not a hard stop, so every slide keeps the full dwell. Darran (~10:57): stills first,
render only after QA passes the stills. The round 1 renders (e05_short{A,B,C}.mp4, commit d1aece4) stay in shorts/ for comparison; they are superseded.
Correction to the round 1 note: B's calculator slide was shortened from 1.0-1.5 s to 1.0-1.1 s and the tag pop moved 0.06 s (1.0 -> 1.06 s).
- Stills: shorts/stills_r2/ (A 26, B 29, C 31 frames, timestamps in names; per Short a sheet and e05_short{X}_r2_stills_checks.json with the
  pacing table, cues, captions, per-block centres, fit and band values). Frame one 0-3 s and the end cards are unchanged from the approved stills.
- Fix 1 (SHORTS-4): timeline rebuilt: every slide starts 0.85 s after the last spoken word, lands 0.40 s later; next voice 0.06 s after landing.
  Lengths: A 31.18 s, B 30.60 s, C 34.00 s (end cards 4.0 s each).
- Fix 2 (A 14.7-21 s): the trolley and coins fill the two row slots, centred, from the start of scene 2; each slides left and shrinks as its
  figure is spoken and the row lands beside it (picture + row one block, centred on 540). Hops on "prices just rise", "than the interest",
  "no statement shows it".
- Fix 3 (B 8.6-18.5 s): rows at 465/575/685 (x 220-860, centred); the trolley holds slot 3, steps right for the label (16.02 s) and leaves
  before the value (18.53 s); "£97 SHORT" sits in the lower card from the start of scene 2 (no longer pops in the ending); the calculator
  fills the bottom slot and slides right when "Example: prices up 3.5%" lands beside it (13.58 s).
- Fix 4 (B ring): CIRCLE-1 ring gap 70/70/58/58 px: measured 29.2 px from the ring stroke to the "£97 SHORT" ink (frame-one ring 27 px).
- Fix 5 (centring): every scene-2/3 block recorded and asserted within 2 px of x 540 on every 0.1 s frame; camera sway removed after frame
  one (frame one keeps the approved stills' sway: centres 534.7-540.4 px).
- Empty bands now count text and pictures only (a blank card is empty): A 146 px, B 142 px after frame one; C scenes 2: 103 px; C scene 3
  over 150 px only from 22.0 to 26.3 s (the small card before the 2% line lands; QA round 1 item 8 accepted it; the coins now hold it until 23.9 s).
- Fit check 0 problems every 0.1 s (A 312, B 306, C 340 samples) and on every still; longest spell without a development 3.23 / 3.04 / 3.12 s.

## Round 2b (Tue 15 Dec 2026, about 15:00 UK): A and B FINAL renders; C card fix as stills (no C render)
Darran (chat 14:20, recorded by the Chief of staff): (1) scene 1 camera sway ACCEPTED as in the approved frame-one stills. Correction: the
earlier hand-off range 534.7-540.4 px was wrong (it sampled only 0-3 s). Measured now from 3.0 s to each first slide, every 0.1 s
(shorts_build.py scene1_blocks(), asserted 530-550): A 535.0-545.4, B 534.7-545.4, C 535.1-547.4 px. (2) C scene 3 card fixed. (3) GO for A and B.
- A and B final: shorts/e05_shortA.mp4 (31.18 s), shorts/e05_shortB.mp4 (30.60 s), .srt, _checks.json. Rendered from the round 2 stills build,
  unchanged (render vs stills_r2 38-42 dB above the caption band; one still sits on a caption change). Loudness A -16.1, B -16.0 LUFS; true peak
  A -1.7, B -1.9 dBTP; captions word for word incl. "Here's where the other money goes." and the AI disclosure as the last cue (14 cues each);
  joins click-free (largest sample step at any join on the placed voice 0.0008 A / 0.0001 B); fit 0 problems; scene 2 blocks 539.6-540.4 px;
  empty band after scene 1 A 146, B 142 px; dwell measured on the placed voice (last sound -50 dB to slide start): A 0.838 / 0.990 s,
  B 0.832 / 0.974 s.
- C: scene 3 card now holds two picture slots from its first frame: coins (our example) and the bank (Bank of England); each steps right and
  shrinks as its line is spoken, the line landing beside it (24.14 s, 26.37 s). No new words; audio unchanged. C's dwell widened 0.85 -> 0.95 s
  (measured on the voice it was 0.79-0.80 s): measured now 0.897 / 0.890 / 1.124 s; C is 34.30 s. Scene 3 checked every 0.01 s: largest empty
  band 137 px, fit PASS. Stills: shorts/stills_r2b/ (21 frames: every 0.5 s 21.5-27.5 s, both sides of the 2->3 slide and of each picture step,
  end slide, end card) + sheet + e05_shortC_r2b_stills_checks.json. C's round 2 stills in stills_r2/ are superseded.

## Short C FINAL render (Tue 15 Dec 2026, about 16:00 UK, after the coordinator's GO; QA passed C's stills_r2b)
- shorts/e05_shortC.mp4 (34.30 s), .srt, _checks.json REPLACE the superseded 29.95 s round 1 files of the same names (they were deleted; the
  old version remains only in git history, commit d1aece4). Only change after the passed stills: a paper-slide sound on each scene 3 picture
  step (23.79 s, 26.02 s); picture frames unchanged (render vs the 21 stills_r2b 34.3-41.3 dB above the caption band; the lowest is the frame
  in mid-step, a seek of one frame).
- Loudness -16.1 LUFS, true peak -2.0 dBTP; joins click-free (largest sample step 0.0001); captions 70 words word for word + the AI disclosure as
  the last cue (14 cues), disclosure also on the end card; logo label y 168-230; fit 0 problems (343 samples); blocks after scene 1 within 2 px of 540;
  scene 1 sway 535.1-547.4 px (accepted 14:20); largest empty band after scene 1 137 px; 18 effects (marker 3, slide 3, pop 9, whoosh 3).
- SHORTS-4 measured on the FINAL MIX (build/measure_mix_pacing.py): music and effects rebuilt without the voice and subtracted from the master
  (48-sample limiter delay corrected; residual fit 7%), voice end at -50 dB: dwell 0.92 s (scene 1->2), 0.91 s (2->3), 1.13 s (3->end card);
  planned 0.95 s. Files: shorts/e05_shortC_pacing_on_final_mix.json, shorts/e05_shortC_final_checks_extra.json.

## STANDALONE Shorts A, B, C: STILLS for QA (Tue 15 Dec 2026, evening): QA round 1 of 2; NO video rendered
Darran approved new standalone narration in chat 15 Dec 16:06 (A with his two edits; B, C as written; hub 'Script: E05 inflation' section 5,
'Standalone Shorts rewrite'). He rejected the stitched Shorts (15:32/15:35). **Superseded and removed from the tree (git history only, last in
commit f9e0bbd):** shorts/e05_short{A,B,C}.mp4/.srt/_checks.json, e05_shortC_*extra/pacing json, shorts/audio/sh*.mp3 (old clips),
shorts/stills, stills_r2, stills_r2b, the first-frames sheet, and the old build/shorts_build.py (rewritten in place). Current files only:
- Voice: shorts/audio/A01-A10, B01-B12, C01-C10.mp3 (one clip per sentence; 32 Runway Eleven v4 calls, Alistair l30f87tf05uxyknGdDw6, default
  settings, neighbouring sentence passed as context only; task ids in shorts/audio/voice_tasks.json; 32 credits). Nothing cut from the long video.
- Build: build/shorts_build.py (A|B|C plan | check | stills | boxes | ring; render refuses without FF_GO=1), build/make_sa_pictures.py
  (payslip, birthday-card envelope: drawn in code -> assets/payslip_generic.png, envelope_card.png, envelope_front.png). shorts_frames.py is
  now a library only (HUD at logo label y 168-230, label, end cards, ring, B's approved frame one); its own still writer exits.
- Stills: shorts/stills/e05_short{X}_t<time>s_<moment>.jpg (A 39, B 42, C 42), e05_short{X}_sheet.jpg, e05_short{X}_stills_checks.json
  (pacing planned + measured, mix, every-0.1 s checks, per-still band and block centres, cues, captions).
- Lengths: A 44.35 s, B 49.68 s, C 46.91 s (end card 4.0 s each). Voice runs slower than the script estimate (A 32 s of speech).
- Layout: frame one A = whole bars on graph paper 'SAVINGS +28%' / 'SHOPPING +41%' (noun over figure), £100 bases at 1.0 s; B = approved
  round-1 frame; C = '£14.18' block 'WHAT A £20 NOTE IS / WORTH IN 10 YEARS' + 'at 3.5% a year', £20 note card slides into the envelope at 1.0 s,
  'SAME £20 NOTE' at 1.1 s. Later scenes: rows are a picture + its text stacked and centred on x 540 (picture fills the row from the scene's
  first frame, shrinks and rises as its line is spoken; text lands under it). A's bars grow from £100 on their cues ('about £128' / 'about
  £141'); 'pulled ahead' = dashed guide + orange bracket (no ring in A). B: calc sheet ('Example: £10,000 at 2.53%', +£253, 'Same shopping now
  costs' +£350 'prices up 3.5%', 'Worse off by £97', CIRCLE-1 ring on £97), then payslip / trolley rows. C: trolley / coins rows + INFLATION,
  chart / piggybank rows, closing rows '£20 NOTE' -> drawn arrow -> 'WORTH £14.18'.
- Measured (all asserted in the build): fit 0 problems (A 444, B 497, C 470 samples every 0.1 s); SHORTS-4 on the MIXED track (final.wav,
  music+effects rebuilt and subtracted, -50 dB): A 1.03/1.00/1.01/1.00, B 1.00/1.00/0.99, C 1.00/1.00/0.99/0.99 s (planned 1.00);
  blocks after scene 1 within 2 px of 540; scene 1 sway A 535.0-543.2, B 534.6-545.4, C 534.6-545.0 px (asserted 530-550); largest empty
  band (text, pictures, drawn graphics; cards count as empty) A 128, B 146, C 148 px; inside the 0.4 s picture moves (motion, excluded
  like slides, reported) A 302, B 236, C 307 px; min margins text-in-card 7.2, picture-text 22.9, picture-to-card outside 41.4 px;
  text x 214-859; B ring 23.4 px from '£97' ink, 81 px from 'Worse off by'; mix -16.0 LUFS, -2.0 dBTP; joins max step 0.025.

## Standalone Shorts: QA round 2 of 2, STILLS (Tue 15 Dec 2026, late); NO video rendered
QA stills round 1 failed all three (hub, 'Episode 05 production notes'). Whole list fixed in one batch; audio and timeline unchanged
(same 32 clips, same slide times). Round 1 stills kept for comparison in shorts/stills_r1/; round 2 stills in shorts/stills/.
- FIX 1 (A, B, C): no motion exception. Every frame now passes the 150 px band rule, checked every 0.1 s and every 1/30 s (A 1344,
  B 1506, C 1422 frames) with nothing excluded: true maximum A 143, B 148, C 148 px (0.1 s: 135 / 146 / 148). How: each row's text lands
  DURING its picture's move, line by line from the bottom as soon as the rising picture is 21 px (text) / 40.5 px (tag, pill) clear;
  the row's big picture is anchored to the row's top and fills the row; rows are sized with one factor to fill y 326-1240 with
  42 px between them; a row whose cue is within 0.5 s of the scene's first frame is landed from that frame; B's total row lands
  as soon as the shrinking calculator is 28 px clear of both texts. Layout consequences: B scene 3 notes sit between the picture and
  its tag; C scene 2 has three rows (the INFLATION row's slot is held by the envelope until "That is inflation"); C scene 3
  '= how fast prices rise' and '= shrinking' land with their rows and get an orange underline on their spoken cue; C scene 4's
  arrow is on the card from its first frame. SHORTS-4 unchanged: dwell on the mixed track A 1.03/1.00/1.01/1.00, B 1.00/0.99/0.99,
  C 0.99/0.99/0.99/0.99 s.
- FIX 2 (A scene 3): bracket removed; two thin (3 px) orange leader lines at the two bar-top heights mark the gap.
- FIX 3 (B scene 2): total rule moved to y 950: 40.5 px below the 'prices up 3.5%' text box (was 3 px).
- Decision: 'OVER 10 YEARS' (Oswald 30) on A's bar card, centred between the two pictures, 22 px clear of each.

## Short A FINAL render (Tue 15 Dec 2026, after the GO for A only, Darran 21:16): QA round 1 of 1 final (render)
- shorts/e05_shortA.mp4 (44.35 s, 1080x1920 30 fps H.264 veryfast crf 19, AAC 192k 48 kHz; written to .tmp.mp4, renamed on exit 0),
  shorts/e05_shortA.srt (19 cues), shorts/e05_shortA_render_checks.json, shorts/render_frames/ (0.0, 1.0, 3.0 s from the mp4).
  Rendered from commit 90ccf17's passed stills build, no layout change (build/shorts_build.py A render; FF_GO=1). B and C not rendered.
- Measured on the mp4: -16.0 LUFS, true peak -2.0 dBTP; SHORTS-4 on the mp4's own audio (music+effects rebuilt and subtracted, 48-sample
  limiter lag): 1.03 / 1.00 / 1.01 / 1.00 s at -50 dB; captions word for word + the disclosure as the last cue (40.35-44.35 s, the end card),
  every sentence's first cue 0.05 s before its voice onset; frames 0.0/1.0/3.0 s vs the build 39.5-39.6 dB; render vs the 39 passed
  stills 35-40.5 dB (the two lower are stills timed between frames during a bar growth; the exact frames match the build at 39.8-39.9 dB);
  empty band: 135 px max by the build's boxes every 0.1 s (fit 0 problems); a pixel scan of the decoded frames finds no blank band over 18 px.

## Short B FINAL render (Mon 21 Dec 2026, GO for B only; SHORTS-ONEFIRST-1): QA round 1 of 1 final (render)
- shorts/e05_shortB.mp4 (49.68 s), .srt (24 cues), e05_shortB_render_checks.json, render_frames/e05_shortB_render_t{0.0,1.0,3.0}s.jpg. From the
  passed round 2 stills build (90ccf17), no layout change; same encode and mix as A. Only change: B/C caption cues now end exactly at the
  next cue's start at a join (gap < 0.5 s), so the pill never blinks (A keeps its approved timing). C not rendered or touched.
- Measured on the mp4: -16.0 LUFS, true peak -1.8 dBTP (mix -2.0; AAC adds 0.2; limit -1.5); dwell on the mp4's audio 1.00 / 1.00 / 0.99 s
  (-50 dB); captions word for word, disclosure last (45.68-49.68 s, end card), sentence cues 0.05 s before the voice, joins 0.000 s;
  first frames 0.0 / 1.0 / 3.0 s vs build 40.6 / 40.4 / 39.7 dB; render vs the 42 passed stills 38.9-41.3 dB; largest empty band 149 px
  (build boxes at every 1/30 s frame the render was drawn from; fit 0 problems).

## Short C FINAL render (Mon 21 Dec 2026, GO after Darran approved B 12:50): QA round 1 of 1 final (render)
- shorts/e05_shortC.mp4 (46.91 s), .srt (22 cues), e05_shortC_render_checks.json, render_frames/e05_shortC_render_t*.jpg. From the passed
  round 2 stills build (90ccf17), no layout change; same method and encode as B; caption cues end at the next cue's start. Only audio
  change: limiter ceiling 0.77 (A/B 0.79) so the AAC true peak stays under -1.8. A and B files untouched.
- Measured on the mp4: -16.1 LUFS, true peak -2.2 dBTP; dwell on the mp4's audio 1.00 / 1.00 / 0.99 / 0.99 s (-50 dB); captions word for
  word, disclosure last (42.91-46.91 s), joins 0.000 s, sentence cues 0.05 s before the voice; first frames vs build 40.8 / 40.7 / 39.6 dB;
  render vs the 42 passed stills 38.7-40.8 dB; largest empty band 148 px by the build's boxes at every 1/30 s frame (fit 0) and
  142 px (16.57 s) by a pixel scan of all 1407 decoded frames (y 290-1340, x 150-930; a row is content if > 6 pixels differ from the
  row's median colour by > 90).
