# E10 "Fixed or variable: who wins when rates move?" — Producer build note (30 Nov 2026)

Status: full episode built, Producer's own checks pass. Not QA'd, not reviewed by Darran, nothing uploaded or marked Approved.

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
