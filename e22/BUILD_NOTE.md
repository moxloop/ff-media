# E22 energy price cap special: Producer build note (Tue 1 Dec 2026, evening)

Status: long video, companion Short, two thumbnails, captions and publish pack BUILT. Producer's own full checklist passes.
Not yet QA'd, not reviewed by Darran, nothing uploaded, scheduled or marked Approved.
Built from hub tab "Script: E22 energy price cap" (approved as written by Darran, Tue 1 Dec ~19:45 UK, relayed by the chief of staff;
the tab header still says "awaiting approval").

## Files (branch e22, folder e22/)
- Master: out/e22_full.mp4.part0-2 (byte split under the 100 MB limit). Rejoin: `cat e22_full.mp4.part* > e22_full.mp4`, then `sha256sum -c e22_full.mp4.sha256`. 4:14.0, 1920x1080, 30 fps, H.264 crf 19, AAC 192k 48 kHz.
- Review copy: out/e22_full_review.mp4 (crf 30, AAC 96k, 18 MB). Contact sheet: out/contact_sheet.jpg.
- Short: short/e22_short.mp4 (36.4 s, 1080x1920, captions burned in), short/e22_short.srt. Same file is the Facebook Reel.
- Thumbnails: pack/e22_thumb_A.png / _1280.png (+£443 A YEAR, calendar), pack/e22_thumb_B.png / _1280.png (£143.63 → £180.55 FROM 1 JAN, gas flame).
- Captions: pack/e22.srt (61 cues). Publish pack: pack/e22_publish_pack.md.
- Voice: audio/s01-s12.mp3 + short_close.mp3, voice_tasks.json (Runway task ids), SHA256SUMS.
- Build: build/build.py (kit: house-style branch commit 8f07f90, imported unchanged), figures_check.py (script section 4, verbatim),
  narration.json, script_scene_plan.txt, make_pictures.py + assets/flame.png, plug.png (drawn in code, 0 credits), short_cuts.py,
  short_cuts.json, srt.py, timeline.json; short/build_short.py; pack/thumbs.py.

## Runway
23 credits (about 1,336 -> 1,313): 22 for the 11 narration clips (628 words), 1 for the Short's closing line. No images generated
(flame and plug drawn in code instead of about 6 credits). Voice l30f87tf05uxyknGdDw6, Eleven v4, default settings, languageCode en.

## Producer full QA checklist (learnings row QA-1): result PASS, no known failure
| Check | Result |
|---|---|
| Every figure verified in code against the Script's Figures section | PASS: figures_check.py (script verbatim) prints "E22 figures: all pass"; build.py asserts every drawn figure; check reports 37 scripted on-screen strings drawn word for word and all 40 drawn strings with a digit or £ found in the scene plan. Thumbnails and Short assert their figures from the same file. Ofgem re-checked 1 Dec: still no Ofgem annual level for Jan-Mar 2027, so "about £2,167 · our calculation" stands |
| All on-screen text fits inside its box; 6 px card margin; pictures 20 px from text, 40 px from cards; no text on a picture; no card over a chart; text on frame | PASS: long video fit check 1,017 samples every 0.25 s, camera applied; Short 182 samples every 0.2 s incl. safe area x 110-870, y 290-1440; thumbnails asserted (picture 40 px from all text and the mark) |
| Focus/zoom only on items the script calls out; FOC-1 count | PASS: long video none (as script). Short: one eased 1.2x zoom on "−33p a year" only. Highlighter moments: scene 4 "unit rate", scene 7 total line; ring on −£186; stamp on £443; callout on 64% |
| £ on screen, "pounds" in narration, "per cent" in captions | PASS (captions checked word for word against the narration in srt.py; no "%" in captions) |
| Narration, on-screen text and figures match the Script word for word | PASS: 628 words, per-scene word counts asserted; Runway prompts = narration.json |
| AI-narration disclosure exactly as the script | PASS: end card (two lines), last caption cue, Short end card, publish pack description; altered content YES on both |
| Hook: figure spoken inside 10 s and on screen in the first frames | PASS: £143.63 on frame 0; £180.55 formed by 0.95 s; +£443 tag by 1.6 s; £143.63 spoken at 7.9 s |
| Short: first frame number + noun label, no count-up from zero; sound-off 0 / 1 / 3 s | PASS: "TYPICAL ENERGY BILL / OCT TO DEC £143.63 a month / FROM 1 JAN £180.55 a month" on frame 0 (frames checked at 0, 1, 3 s) |
| Short logo position | As E08 Short A (Darran-approved look, visible label top y 168). Facebook phone-screenshot check STILL OWED (needs Darran's phone) |
| Illustrative-chart label | n/a: no illustrative charts (all figures are Ofgem rates or our calculation); "Typical household, example" on every figure scene |
| No ISA/SIPP/401(k); no personal questions | PASS: scene 9 asks for a prediction about the next cap, not about the viewer |
| Thumbnails: Stamp style, assumption shown, bottom-right empty, nothing touching text | PASS (asserted; corner x 1440-1920, y 830-1080 plain ink); upload PNGs under 2 MB |
| Never any reference to Moxloop | PASS: none in frames' source text, captions, packs, build files or mp4 metadata |
| Loudness | Long video -16.1 LUFS, true peak -1.9 dBTP; Short -16.0 LUFS, -2.0 dBTP. No silence over 0.8 s |
| Sound | Episode 01 set only: 84 effects (pop 27, slide 20, marker 17, whoosh 12, chime 6, ticks 1, sting 1); music ducked |

## Cues (HK-5)
T1 £143.63 on screen 0.0 s, spoken 7.9 s; T2 hook end 21.5 s; T3 roadmap end 45.8 s; T4 first payoff (about £2,167) 1:43.8;
T5 scene 7 total line 2:32.7; T6 question card 2:59.5 (74% of the pre-end-card runtime).

## For QA and Darran
1. Runtime 4:14, not the script's 4:50-5:05 estimate: the voice reads at about 168 words a minute, not 130-145. The Short is 36.4 s, not 29-31 s, because the scripted clips are longer when voiced.
2. The Short's end card uses title option 1 (the working title). If Darran picks option 2 or 3, the end card is re-rendered (no credits).
3. Flame and plug pictures were drawn in code (no Runway images); thumbnail B uses the flame.
4. Scene 4 holds about 10 s on the sheet and rates panel while the petrol-pump analogy is spoken (no on-screen text for it in the script). Advisory.
5. Scene 5 has no headline (none in the script); the versus cards carry the old and new levels. Scene 11 cards are text-only (the script's card texts carry no separate figure).
6. Tone check against an actual Episode 01 clip was not possible (no Episode 01 audio in the repo or hub); same voice ID and settings as every episode.
7. Facebook phone-screenshot logo check for the Reel still owed (Darran).
