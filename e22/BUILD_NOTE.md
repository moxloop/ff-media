# E22 energy price cap special: Producer build note (Revision 1 build, Wed 2 Dec 2026 ~08:00 UK)

Status: script REVISION 1 (approved by Darran, Tue 1 Dec ~20:00 UK, relayed by the chief of staff; the tab heading still reads
"NOT APPROVED, awaiting Darran") applied on top of the QA round 1 fixes. Producer's full QA-1 checklist re-run: PASS. For QA round 2
(the last round). Not approved; nothing uploaded or scheduled.

## Change round from Darran's review (Wed 2 Dec 2026 ~09:50 UK). QA waived by Darran for this round (chat, 09:43)
- Long video (still 4:16.2, timing unchanged): scene 5 (1:28-1:46), the cards Darran flagged, now fill as the use is spoken
  ("2,500 kWh electricity", "9,500 kWh gas" with marker underlines in both cards) before the £1,723 / about £2,167 figures land.
  Scene 4: rates panel builds on "the unit rate" (per-kWh prices) and "daily standing charge" (a-day charges), camera moves onto it
  for the petrol pump with ticks on the per-unit prices, header underlined on "under the cap". Extra marker beats on scripted words in
  the hook (UP 26%, Ofgem line, bracket on the unit rates), scene 3 (£443, £143.63 → £180.55), scene 8 (arrow on "the units are
  the part that moves"), scene 9 (calendar and "due by 23 Feb" on the date), scene 10 (£100, the note), scene 11 (card 1 on its cue,
  ticks for the two numbers, camera onto card 1). No new figures or wording. Still scan (build/still_scan.py) re-run.
- QA minor notes: scene 3 dangling middle dot removed and 24 px under £443; 18 px under the £308 row; hook sentence +2.3 dB (now
  within 0.6 dB of its neighbours); long .srt 75 cues, two lines at most, split at commas over 56 characters.
- Short 37.7 s (was 33.8): a 1 s hold at each scene change (3) and before the end card; first change (UP at 1.0 s) and captions kept;
  no caption runs over a hold.
- Thumbnails A and B redone in the new Shorts look (paper, taped card, Anton capitals, stamp) with fresh Runway pictures (radiator,
  gas burner; nano-banana-2.1 + background removal, metadata stripped). Big numbers kept; A "our calculation", B Ofgem's 26%.
- Runway: about 10 credits this round (2 images + 2 cut-outs; 1,309 → about 1,299). 37 for E22 in total.

## What changed since commit 77e9be4
- Hook: hooks.calc_sheet_zoom, headline "OFGEM: TYPICAL BILLS UP 26% FROM 1 JANUARY" (Anton caps of the scripted line), +26% with
  "Ofgem, typical household, Direct Debit" from frame 0, rows 26.32p → 32.69p, 7.97p → 10.96p, "Standing charges: no rise"
  (the one swipe, on "none of that rise"). No £ in the hook.
- Narration: 4 sentences re-recorded (R1 hook sentence; R3 three sentences), spliced into s01.mp3 and s03.mp3 (originals kept as
  s01_v1/s03_v1, clips r1, r3a-c). 630 words. Levels matched within 1 dB.
- Scene 3: £443 with stamp EXTRA A YEAR and label "our calculation"; aside in two lines. £443 on screen at about 22.6 s (< 30 s).
- Scene 4: three paper strips (formula) + rates panel. "our calculation" on every calculated £ figure (scenes 3, 5B, 6 x3, 7, 8 footer,
  10, 11 card 2). "Typical household, example · Source: Ofgem" on figure scenes.
- QA round 1 items: scene 6 label; scene 8 ring clearance (ring now in the fit check); roadmap cards on the page at once; flame redrawn;
  pack source links; captions in cues of at most two lines; Short captions one size.
- Short rebuilt to R5 (33.8 s): frame 0 headline + hero +26%, stamp UP at 1.0 s; rows STANDING CHARGE no rise / UNIT RATES all of the
  rise; +£443 A YEAR with "our calculation"; GAS +£284 a year · 64% of the rise · our calculation with one eased 1.2x zoom on +£284;
  end card with the R7 disclosure line word for word. Nothing else on screen.
- Thumbnail B: OFGEM: TYPICAL BILLS / +26% / stamp FROM 1 JANUARY / "dual fuel, Direct Debit, typical use" / flame.
- Runway: 4 more credits this round (about 1,313 → 1,309); 27 in total for E22.

## Files (branch e22, folder e22/)
- Master: out/e22_full.mp4.part0-2 (byte split under the 100 MB limit). Rejoin: `cat e22_full.mp4.part* > e22_full.mp4`, then `sha256sum -c e22_full.mp4.sha256`. 4:16.2, 1920x1080, 30 fps, H.264 crf 19, AAC 192k 48 kHz.
- Review copy: out/e22_full_review.mp4 (crf 30, AAC 96k, 19 MB). Contact sheet: out/contact_sheet.jpg.
- Short: short/e22_short.mp4 (33.8 s, 1080x1920, captions burned in), short/e22_short.srt. Same file is the Facebook Reel.
- Thumbnails: pack/e22_thumb_A.png / _1280.png (+£443 A YEAR, calendar), pack/e22_thumb_B.png / _1280.png (OFGEM: TYPICAL BILLS +26% FROM 1 JANUARY, gas flame).
- Captions: pack/e22.srt (67 cues, at most two lines). Publish pack: pack/e22_publish_pack.md.
- Voice: audio/s01-s12.mp3 + short_close.mp3, voice_tasks.json (Runway task ids), SHA256SUMS.
- Build: build/build.py (kit: house-style branch commit 8f07f90, imported unchanged), figures_check.py (script section 4, verbatim),
  narration.json, script_scene_plan.txt, make_pictures.py + assets/flame.png, plug.png (drawn in code, 0 credits), short_cuts.py,
  short_cuts.json, srt.py, timeline.json; short/build_short.py; pack/thumbs.py.

## Producer full QA-1 checklist (re-run Wed 2 Dec on the Revision 1 files): PASS, no known failure
| Check | Result |
|---|---|
| Figures in code vs script section 4 and Revision 1 | PASS: figures_check.py all pass; 26% asserted; build check: 36 scripted figure strings drawn word for word, all 40 drawn strings with a digit or £ in the scene plan (incl. Revision 1) |
| Fit: 6 px card margin, pictures 20/40 px, no text on pictures, no card over a chart, on frame, rings 6 px clear | PASS: long 1,025 samples (camera applied); Short 170 samples incl. safe area; thumbnails asserted |
| "our calculation" on every calculated £ figure; £1,723 labelled Ofgem | PASS (frames checked) |
| Focus (FOC-1) | Long: none; one swipe per body scene. Short: one 1.2x zoom on +£284 |
| Narration = script word for word | PASS: per-scene word counts asserted (630); Runway prompts = script text |
| £ on screen, pounds spoken, per cent in captions | PASS |
| AI disclosure, exact R7 line | PASS: long end card, last caption cues, Short end card, both descriptions |
| Hook | PASS: +26% and headline on frame 0, 26 per cent spoken at 5.3 s; no £ in the hook |
| Short frame 0 / first change / sound-off 0, 1, 3 s | PASS: headline + +26% on frame 0, UP stamp at 1.0 s; frames checked |
| Thumbnails | PASS: Stamp style, assumption line, bottom-right empty (asserted), nothing touching text, < 2 MB |
| No ISA/SIPP/401(k); no personal questions; no internal business name in anything public | PASS |
| Loudness / silence | Long -16.1 LUFS, -1.9 dBTP; Short -16.1 LUFS, -2.0 dBTP; no silence over 0.8 s |
| Sound | Episode 01 set only, 78 effects; music ducked |

## Cues
T1 26 per cent spoken 5.3 s (+26% on screen from frame 0); T2 hook end 16.7 s; T3 roadmap end 48.0 s; T4 about £2,167 at 1:46;
T5 scene 7 total line 2:34.8; T6 question card 3:01.7 (74% of the pre-end-card runtime).

## For QA and Darran
1. Runtime 4:16 (voice about 168 words a minute, not the script's estimate). Short 37.7 s with the 1 s holds.
2. Hook headline and the Short headline are drawn in Anton capitals (house style) from the scripted sentence case.
3. Scene 4 still holds on the strips and panel while the petrol-pump analogy is spoken (advisory, as before).
4. Still owed (Darran): voice tone by ear incl. the four new clips and the two splice points (s01 about 3.7 s and 8.3 s; s03 about 16.4 s);
   Facebook phone-screenshot logo check for the Reel.
5. Script tab: the Revision 1 heading still says "NOT APPROVED"; section 5/7 disclaimer wording superseded by R7 (Script writer to tidy).
