# E10 full video, QA report (independent check, round 1 of 2 as requested by the caller)

> **Scope warning (added after pushing):** my local clone was at bea6d7e, the head named in the hub. Remote branch e10 had already moved on (1cf4843 "E10 QA round 2: fixes 2-14, scene 4 re-voiced (item 1), opening review cut", plus thumbnails and pack commits, 7 Dec). This report checks the build at bea6d7e only (the 30 Nov master). I did NOT check the build in 1cf4843. Items below may already be fixed there; do not treat this file as a verdict on the current head.

Build checked: branch e10, head bea6d7e. Master rejoined from the five parts: sha256 969f8231...6ab matches e10_full.mp4.sha256; every file in out/SHA256SUMS and audio/SHA256SUMS verifies. Review copy is 511.5 s, same length as the master.

**VERDICT: FAIL.** Seven fixes below (1 to 7). Two flags (8, 9) need Darran's decision, not a rebuild.

Process note for the chief: the hub tab "Episode 10 production notes" already carries a "QA round 1 of 2: video FAIL (Mon 7 Dec 2026)" entry for this same head (bea6d7e). This run therefore duplicates that round. Please make sure the next check on the fixed build is counted as round 2 and is the last one (QA-1, QA-2). My list overlaps with the earlier one (items 1, 2, 3, 4, 5, 6) and was derived from the frames and audio, not copied.

## Limits of this check
- I cannot judge voice tone or delivery. No Episode 01 reference audio, and tone is a human call.
- No speech recognition was available offline, so I could not transcribe the audio. "Narration verbatim" is verified at text level (narration.json against the script, word for word) plus audio structure (clip durations 133 to 184 words per minute, no clip with an implausible length; speech and pause positions in s01.mp3). Anything the voice actually said that differs from narration.json would not be caught. Darran should listen to scene 4 in particular (item 1).
- Frames were extracted with ffmpeg and viewed (4 s contact sheets across the whole video, then full-resolution frames at the moments below). The Producer's own fit check was not re-run; I looked for overlaps and margins by eye.

## Fix list (all issues in one list)

1. **Scene 4 narration does not include the approved 7 Dec change.** The script tab carries the Producer note "Change, Mon 7 Dec 2026 ... as approved by Darran in chat at 15:11": the voiced build replaces "Right now, the average fix sits about one point three points above the average tracker. So today, the promise has a visible price." with "In early November, the average fix sat about one point three points above the average tracker. So at those rates, the promise has a visible price." (scene 4 becomes 127 words, narration 1,323). The build still has the old sentence: narration.json scene 4 ends with "Right now ... So today ...", the scene 4 clip e10/audio/s04.mp3 was generated 30 Nov (hash unchanged), word count is 124 (not 127), and the master was built 30 Nov. On screen the card says "Moneyfacts averages, 1 Nov 2026" while the voice says "Right now" and "today" (about 1:30 to 1:45 in the master; scene 4 runs 60.9 to 105.0 s). Fix: re-voice scene 4 with the approved wording, rebuild, then redo cue times, captions, chapters and end-screen times. Rule broken: narration verbatim to the approved script; on-screen facts must match real events.

2. **Scene 14 focus moment overprints other text.** At 437.5 to 447.3 s (frame at 441 s) the enlarged line 3 "The highest payment £1,369.16 (+2 future)" is drawn over the faded text and tick box of line 2 ("The rise that wipes it out" still visible behind "The highest payment"); the faded line 1 and its box also show. Rule: fit check, text clear of other items; FOC-1 (focus is for one call-out, not for stacking text). Fix: hide line 2 text and box completely during the focus, or move the grown line clear of them.

3. **Scene 6 (charts.diverging_bars) payment tags and callout.** Script says "Small payment tag by each" bar. In the build the five monthly payments (£1,132.20 ... £1,022.36) sit in one detached grey row at y about 883, far below the bars and under the heading "TOTAL PAID OVER 2 YEARS", so they read as two-year totals (frame at 186 s; same throughout 144 to 188 s). Also the handwritten arrow "4 of 5: tracker ahead" (from 184.4 s) points only at the -1.0 bar. Passes: whole bars (checked every 0.4 s around 144 to 149.6 s, no growth from a stub), one highlighted bar (+2.0), bar heights proportional (£3,666 = 168 px, £5,643 = 256 px, £600 = 25 px at 1080p), baseline label "FIX = TRACKER", corner label "Illustration, not real returns" only, no year labels. Fix: put each payment tag next to its own bar with a "a month" noun, and aim or widen the callout so it covers the four tracker-ahead bars.

4. **Scene 13 has a second marked moment.** The headline highlighter on "LIMITS" is on from the start, and from about 410 s a blue underline is drawn under "in 4 of 5 futures the tracker also owes less" (frames at 410, 414, 417 s). The script gives scene 13 no moment. Rule: one highlighted moment per body scene (standard section 3; the hook exemption does not apply here). Fix: remove the underline (or the headline highlight).

5. **Dead air and long holds in the body gear.** Standard section 3: a new visual development about every 3 to 6 s. Measured in frames:
   - Scene 5 opens with nothing on screen but background, logo and the two labels from 105.0 to about 110.5 s (frames 105, 107, 109 s); the first element lands about 110.5 s.
   - Scene 8: headline only 228 to about 236 s, then an empty card until the figure at about 240 s (frames 229 to 239 s).
   - Scene 10: headline, then an empty card, 303.5 to about 320 s (aside appears 312 s, figure about 320 s, stamp about 324 s). The stamp card then holds unchanged to about 345 s.
   - Scene 15: headline only 453 to about 464 s, empty card to about 469 s, figure about 470 s.
   - Scene 4: tracker card holds only the bank picture from about 66 to 86 s (4.68% lands about 88 s).
   - Static holds with only camera drift: scene 8 about 241 to 262 s, scene 10 about 324 to 345 s.
   Fix: add motion or build-up that adds no words (eased card reveal, labels drawn on, picture arrivals), or ask Darran to waive.

6. **Corner labels overlap and are unreadable at two transitions.** "Example figures, not today's rates" and "Illustration, not real returns" cross-fade on top of each other at 140.6 to 141.4 s (scene 5 to 6) and 188.4 to 189.2 s (scene 6 to 7). LABEL-RATES says both labels together only where a scene shows both. Fix: cut the label at the slide, not a cross-fade.

7. **Hook (scene 1) minor points, for the Producer to confirm or correct.** (a) At 20 s and 31 s the "about £3,666" highlight is as strong as the "£152.74" one; the script calls the second swipe lighter so one number stays dominant (hook exemption). (b) A blue up-arrow beside "Tracker 4.68%" and a bracket joining rows 1 and 2 appear from about 12 s; neither is in the script's on-screen list for scene 1. (c) The scripted "calm push in on the ?" is 1.14 to 1.15 zoom (build.py lines 184-185), which is barely visible (the Producer noted this). Passes: first frame shows "£200,000" with the two rates; "£152.74 a month cheaper" is on screen from frame 1; swipe starts about 9.0 s (frame at 9.5 s highlighted, 9.0 s not); speech structure of s01 puts "one hundred and fifty-two pounds seventy-four" at about 9 s, inside 10 s; the hook speaks only two figures (£152.74, about £3,666) and not the rates (HK-6); second row has its own camera (frames 12 and 20 s).

## Flags for Darran (not rebuild items)

8. **Scene 16 fallback, endcards.next_card has no approved Learnings row.** The build uses the script's fallback: reveals.stamp, stamp "NEXT TIME", "WHY SAVINGS SHRINK" in the figure slot, piggybank picture, 488.5 to 499.5 s (frames 492 to 496 s). Layout is clean and nothing touches. The stamp is green (the palette's "positive" colour); Darran may want orange or neutral. The standard end card follows (499.5 to 511.5 s): logo and "Click the logo to subscribe" on the right, left half empty, logo hidden on the card as the standard says.
9. **Scene 12 question** ("which matters more, certainty or flexibility, and why?" and on-screen "And why? Tell us in the comments.") is verbatim from the script and asks about a preference, not about the viewer's own finances or life. I do not read it as a personal question, but the rule is Darran's to interpret. Also not verified by me: the Channel bible "picture or icon on every slide" rule (the hub notes say scenes 6 to 11, 13, 15 and the roadmap have none and that the script lists none, so Darran may waive).

## What passed (evidence)
- **Duration:** 511.5 s = 8:31.5 (ffprobe).
- **Loudness:** integrated -16.0 LUFS, true peak -1.6 dBTP (ffmpeg ebur128 on the master; standard allows at or below -1.5, caller asked under -1). Loudness range 3.1 LU.
- **Figures (recomputed independently, and figures.py prints ALL FIGURES OK):** fix 5.97% £1,284.94 a month; tracker 4.68% £1,132.20; gap £152.74; two-year gap £3,665.76 spoken "about three thousand six hundred and sixty-six"; Bank Rate 4.00% on screen ("BANK RATE 4.00% + 0.68") and spoken "four per cent"; futures £2,637 / £1,583 / -£600 / £5,643 and payments £1,189.34 / £1,247.91 / £1,369.16 / £1,022.36; break-even 1.7296 points shown "about 1.73 points", spoken "nearly one and three-quarter points"; move a year in 2.5872 shown "about 2.59", spoken "about two point six"; payment-equal rise 1.3101 shown "about 1.31"; head start £916.44; exit charge 2% of £196,423.95 = £3,928.48 (my loop with rounded payments gives £196,423.92, the script's figure is the asserted one; no issue); swing £346.80. All of these match the script's figures section and the on-screen text.
- **Narration:** narration.json equals the script's Section 2 word for word for all 15 voiced scenes, except scene 4 (item 1: the script's 7 Dec change is not applied). No digits or £ in narration. "per cent" is used; "percent" never.
- **LABEL-RATES:** "Example figures, not today's rates" is on scenes 1, 3 (opener only), 4, 5, 7 to 10, 13 to 15, and absent on 2, 3 roadmap, 11, 12, 16 and the end card, as scripted. Scene 6 carries only "Illustration, not real returns" (apart from item 6's overlaps).
- **One highlight per body scene:** scene 3 (£1,583 AHEAD), 5 (£3,666), 6 (+2.0 bar), 7 (1.73), 8 (ring), 9 (swing span), 10 (stamp), 15 (ring); headline key words only on 4, 11, 12, 13. Exception: scene 13 (item 4). Hook exemption applied to scene 1.
- **FOC-1:** the only focus moment is scene 14, 437.5 to 447.3 s (item 2 for its overlap).
- **AI narration disclosure:** end card shows "The narration is an AI-generated voice." and "General information only, not financial advice." on two lines, exactly as script section 7; visible from about 502 s (frame at 504 and 508 s). Disclaimer "General information, not financial advice" is bottom right from frame 1.
- **Wording and banned terms:** no Moxloop, ISA, SIPP or 401(k) in the build files, narration or any frame viewed; no lender named; no video metadata tags beyond encoder.
- **Cues:** T1 about 9.0 s, T2 hook end 33.2 s, T3 roadmap end 59.7 s, T4 184.4 s, T5 226.7 s, T6 question card 378.0 s (75.7% of pre-end-card runtime); these follow the built audio's alignment, but see item 1 (they will shift about 1 s after scene 4 is re-voiced).
- **Roadmap and transitions:** four markers placed in spoken order, handwritten line "A simple example. General information, not advice." present.

## Open items outside this video check
- Script tab header still reads "draft awaiting Darran's approval" (build note point 7).
- Branch is e10 not ep<N> (STORE-1 text); the hub notes already accept it.
- The REFRESH note in the hub says the two-year tracker average moved to 4.88%; the script rule (Darran, 23 Nov) is to keep the 1 Nov figures and date labels, which the build does.
