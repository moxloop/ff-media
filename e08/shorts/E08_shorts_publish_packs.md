# E08 Shorts: publish packs (prepared 30 Nov 2026; nothing uploaded, scheduled or approved)

Long video: "The 1% Fee That Quietly Eats Nearly a Quarter of Your Pension", public Thu 3 Dec 2026 16:00 UK, https://youtu.be/mnBDULo_I6I
Files: branch e08 of the repo, e08/shorts/. No earlier Short A pack was found in the repo; the Short A idea in the brief is reused and improved. The only earlier Metricool post format found (the 2 Dec YouTube Short already in Metricool) is mirrored for tags, category and description layout.

## Common settings (all three)
- Type: YouTube Short, vertical 1080x1920, under 60 s. Visibility: Public at the scheduled time. Not made for kids.
- Altered/synthetic content disclosure: Yes (AI voice). Same as the existing Metricool Short (isAiGeneratedContent true).
- Comments: on (hold for review off; no replies without Darran's approval). Category: Education. Language and caption language: English (UK), en-GB.
- Paid promotion: no. Notify subscribers: Metricool default is on; Darran to confirm (see decisions).
- Captions: burned into the video already. Also upload the .srt as a caption track (Studio: Subtitles, Upload file, With timing) so search and accessibility get text. Metricool cannot attach an .srt; it would be a Studio step after publishing. The .srt files match the burned-in text and end with the AI narration line.
- Pinned comment: none planned (the scripts end on "Check your fees", no viewer question). Shorts do not use chapters, playlist or end screen. Optional: add each Short to a "Shorts" playlist if one exists.
- Figures note: Short A's voice and captions use rounded figures (£199,000, £153,000, £46,500); B and C use the exact accepted ones. Descriptions below give exact figures and say "about" where A's video is rounded.

## Short A (e08_shortA.mp4, 36.4 s, commit a858415). Slot: Fri 4 Dec 2026 16:00 UK
Title (46 chars): A 1% pension fee costs £46,500 on £100 a month

Description:
```
One per cent sounds tiny, but over 40 years it takes nearly a quarter of a pension pot.

Example: £100 a month at 6% a year for 40 years. With no fee the pot reaches £199,149; with a 1% fee it reaches £152,602. That is £46,547 less (23.37%), shown in the Short as about £46,500. A steady example, not a promise.

Full video: https://youtu.be/mnBDULo_I6I

The narration is an AI-generated voice. General information only, not financial advice.

#PensionFees #UKPensions #PersonalFinanceUK
```
Tags: pension fees, 1% pension fee, UK pension, pension charges, annual management charge, Figures Forward
Cover/thumbnail: Shorts take a frame, not a custom image, in Studio on desktop. Choose about 21-23 s (the "£46,500 smaller" reveal, captions 20.69-23.57 s). Check on the actual frame before confirming.
Caption file: e08_shortA.srt (sha in SHA256SUMS), upload in Studio after the video is in.
Facebook Reel: waits for Darran's real phone screenshot of the logo; not part of this pack.
Decision for Darran: approve title and description; choose rounded "£46,500" in the title (matches the Short's own voice) or exact "£46,547" (matches the long video).

## Short B (e08_shortB.mp4, 47.6 s, commit 5969a55). Slot: Mon 7 Dec 2026 16:00 UK
Title (50 chars): What a 1% pension fee takes: £46,547 over 40 years

Description:
```
A 1 per cent pension fee sounds tiny. Over 40 years it can cost £46,547, and here is where that money goes.

Example: £100 a month at 6% a year for 40 years. No fee: £199,149. With a 1% fee: £152,602. The fees themselves take £20,920 and the growth lost on that money takes another £25,627, so £46,547 in all (23.37%, nearly a quarter). A steady example, not a promise.

Full video: https://youtu.be/mnBDULo_I6I

The narration is an AI-generated voice. General information only, not financial advice.

#PensionFees #UKPensions #PersonalFinanceUK
```
Tags: pension fees, 1% pension fee, UK pension, lost growth, pension charges, Figures Forward
Cover: about 26-30 s (the two pots with £152,602 and the £20,920 / £25,627 split, captions 22.14-36.59 s); confirm on the frame.
Caption file: e08_shortB.srt.
Decision: approve title and description; confirm the exact-figures wording.

## Short C (e08_shortC.mp4, 46.1 s, commit 9c916e2). Slot: Wed 9 Dec 2026 16:00 UK
Title (52 chars): Where to find your pension fee (it can cost £46,547)

Description:
```
A 1 per cent pension fee can cost £46,547 over 40 years, so where is your own fee shown?

Look on a yearly pension statement or in the provider's app for a line called total charges, ongoing charges or annual management charge. If there are several, add them up. If it cannot be found, the provider has to say when asked.

Example: £100 a month at 6% a year for 40 years; a 1% fee leaves £46,547 less (23.37%, nearly a quarter). A steady example, not a promise. Names and layout vary by provider.

Full video: https://youtu.be/mnBDULo_I6I

The narration is an AI-generated voice. General information only, not financial advice.

#PensionFees #UKPensions #PersonalFinanceUK
```
Tags: pension fee, annual management charge, ongoing charges, pension statement, UK pension, Figures Forward
Cover: about 12-16 s (statement card with the three charge names; middle section starts about 10.5 s); confirm on the frame. Fallback: the opening 1-4 s.
Caption file: e08_shortC.srt. Short C uses no 0.25% or 1.5% figures (checked in the srt).
Decision: approve title and description. Note the claim "the provider has to say when asked" is in the approved script; Darran may wish to confirm it is wording he is happy to stand behind.

## Pre-flight (run 30 Nov; repeat after any change)
| Check | A | B | C |
|---|---|---|---|
| sha256sum -c SHA256SUMS (mp4 and srt) | OK | OK | OK |
| Duration (container) | 36.43 s | 47.57 s | 46.09 s |
| Resolution / codec | 1080x1920 h264 30 fps, AAC | same | same |
| Integrated loudness | -16.1 LUFS | -16.0 LUFS | -16.0 LUFS |
| True-ish sample peak | -1.5 dBFS | -1.5 dBFS | -1.6 dBFS |
| File size | 7.0 MB | 8.1 MB | 7.7 MB |
| End card AI-narration line in srt | yes | yes | yes |
Also check at upload: file name unchanged, title under 70 characters (Studio limit is 100), AI-content toggle Yes, scheduled time 16:00 Europe/London, no Moxloop reference anywhere.

## Delivery routes
Metricool read-only check (December, brand FiguresForward): 1 scheduled post (the 2 Dec YouTube Short). Adding three Shorts makes 4 scheduled for December. Plan limit 20 a month with each network counted separately, so there is room, but publishing counts and any ff-social posts and the 3 Dec long video (if routed through Metricool) are not visible here; the Release plan keeps 2 spare. November was reported full.

| | Metricool | YouTube Studio via browser (Chrome tool) |
|---|---|---|
| File attach | Chrome tool cannot attach files over about 4 MB; Shorts are 7-8 MB, so needs Darran to upload manually or a hosted media URL | Same attach limit; Darran would need to select the file himself |
| Scheduling | Native, matches the existing 2 Dec post; all fields (type short, tags, category, AI flag, madeForKids) settable | Native Schedule option, exact 16:00 slot |
| Counts toward limit | Yes (3 of the monthly 20) | No |
| .srt caption track | Not possible; Studio step afterwards | Possible in the same session |
| Cover frame | Not controllable | Choose frame in Studio (desktop) |
| Control and audit | Visible in the Metricool planner | Visible only in Studio |
Recommendation: Studio for the upload and schedule (no post-limit use, caption track and frame choice), with Darran attaching each file. Use Metricool only if he prefers one calendar view; then he or a hosted media URL must supply the file. The Make Facebook Reels scenario and Upload-Post are not used for these Shorts (Upload-Post is linked to the other channel).

## Decisions for Darran
1. Short A title: rounded £46,500 (matches the Short) or exact £46,547.
2. Approve each pack separately (A, B, C): title, description, tags, slot, settings.
3. Route: Studio (recommended) or Metricool.
4. Notify subscribers on or off for each Short.
5. Confirm the Short C "provider has to say when asked" wording.
6. Slots: keep Fri 4, Mon 7, Wed 9 Dec at 16:00 UK, or change.
7. Cover frames: accept the suggested times or pick others.
8. Facebook Reel for A still waits for the real phone screenshot of the logo.
