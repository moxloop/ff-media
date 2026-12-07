# E10 "Fixed or variable: who wins when rates move?": publish pack (Producer, Mon 7 Dec 2026)

Status: QA round 2 build (Mon 7 Dec 2026): video, captions, chapters and pack regenerated after Darran's review of the opening. NOT approved. Nothing uploaded or scheduled.
Files: repo file host, branch e10, folder e10/ (video: see ../BUILD_NOTE.md; this pack: pack/).

## Long video (YouTube, planned Thu 10 Dec 2026 16:00 UK)
- File: out/e10_full.mp4 (rejoin: `cat e10_full.mp4.part* > e10_full.mp4`, then `sha256sum -c e10_full.mp4.sha256`). 8:33.8, 1920x1080, 30 fps (QA round 2 build: full master pending Darran's go-ahead on the opening; times below are from build/timeline.json).
- Captions: pack/e10.srt (160 cues, at most two lines, £ figures, "per cent"; the last cue is the AI-narration line over the end card). Upload as English (United Kingdom).
- Thumbnail (Darran's choice, 7 Dec 2026 21:28; the only thumbnail, no Test & Compare): pack/thumbs_v2/e10_thumb_C2_1280.png: "THE TRACKER STARTS", £152.74, "A MONTH CHEAPER", stamp "UNTIL RATES JUMP?", "example: £200,000; early-Nov 2026 average rates". £152.74 is on screen from the first frame and spoken at 0:09.

### Title (Darran's choice, 7 Dec 2026 21:28: script option A)
Fixed or Variable: Who Wins When Rates Move?  (44 characters)

### Description
Same £200,000 mortgage, same day: the tracker starts £152.74 a month cheaper than a two-year fix. So how far would rates have to rise before fixing pays? We run the same loan through five futures and find the break-even: a rise of nearly one and three-quarter points, six months in.

Example assumptions
- £200,000 repayment mortgage over 25 years, two-year deals compared on the total paid over 24 months.
- Example deals at early-November 2026 averages: two-year fix 5.97%, two-year tracker 4.68% (Moneyfacts, as of 1 Nov 2026). Real deals depend on the deposit, the lender and the day, and change often; these are not quotes.
- The tracker follows Bank Rate (4%) plus a fixed margin. In each future the Bank moves once, at the start of month 7, then holds; the payment is recalculated on the remaining balance and term.
- No fees. The 2% early repayment charge is an example; the real charge and any overpayment allowance are in the mortgage offer.
- Totals compare what is paid, not what is left owing.

Sources
- Bank of England, Monetary Policy Summary and minutes, November 2026 (Bank Rate 4%, published 5 Nov 2026): https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy-summary-and-minutes/2026/monetary-policy-summary-and-minutes-november-2026.pdf
- Moneyfacts average rates as of 1 Nov 2026 (two-year fix 5.97%, two-year tracker 4.68%): Moneyfacts Compare, 5 Nov 2026: https://moneyfactscompare.co.uk/news/banking/bank-of-england-base-rate-november-2026/ and Mortgage Introducer, 4 Nov 2026: https://www.mpamag.com/uk/mortgage-types/residential/mortgage-rates-hit-three-year-high-as-lenders-reprice-aggressively-ahead-of-base-rate-rise/596193
- MoneyHelper, mortgage interest rate options, opened 23 Nov 2026 (how fixed and tracker deals work, early repayment charges, the standard variable rate): https://www.moneyhelper.org.uk/en/homes/buying-a-home/mortgage-interest-rate-options

The narration is an AI-generated voice. General information only, not financial advice.

Chapters
0:00 Fix or tracker: the same loan, £152.74 a month apart
0:38 If rates rise a full point
1:01 What each deal promises
1:48 The price of the promise
2:24 Five futures
3:12 The break-even
3:50 Paying for the rise up front
4:29 What the budget could carry
5:06 The exit
5:50 Fair to both deals
6:30 Honest limits
7:01 Three numbers to work out
7:35 In short
8:11 Next time

#mortgages #fixedrate #ukmoney

### Tags
fixed or variable mortgage, fixed rate vs tracker, tracker mortgage, mortgage rates UK, break-even interest rate

### Settings
- Altered or synthetic content: YES (AI-generated narration voice). Disclosure line is in the description, on the end card and in the captions.
- Made for kids: No. Category: Education. Language en-GB. Paid promotion: No.
- Playlist: Mortgages, drawn out (script section 8).
- End screen (from 8:21.8 to 8:33.8, the 12 s end card): video element over the empty left half (Episode 08 or 04, script section 8); Subscribe element over the logo on the right.
- Schedule: Thu 10 Dec 2026 16:00 UK, native YouTube Studio scheduling, only after Darran's yes. Publisher records cue times T1 to T6 before scheduling: T1 0:09.0, T2 0:33.2, T3 0:59.7, T4 3:06.7, T5 3:49.0, T6 6:20.3 (BUILD_NOTE.md; build/timeline.json).

### Pinned comment (script section 8, word for word)
In a mortgage, which matters more, certainty or flexibility, and why?

## Not in this pack
Shorts, Facebook Reel and posts: not built yet (Producer and Social, later stage).

## Producer checks (QA-1 checklist, items that apply to this pack)
| Check | Result |
| --- | --- |
| Figures | PASS: the thumbnail's £152.74 matches build/figures.py (all figures re-asserted: ALL FIGURES OK); every £ figure in the captions is a spoken figure turned back word for word |
| Thumbnail number in the first 30 s (locked) | PASS: £152.74 on screen from frame 1, spoken 0:09 (C2 made by the thumbnail helper; its own checks are in thumbs_v2/) |
| Captions = narration word for word | PASS, asserted per cue and per scene (1,323 words, every word once); timed from the same alignment as the master; at most two lines; "per cent", no "%", no "pounds" |
| AI-narration disclosure | PASS: description, end card (in the video), captions (last cue) |
| Chapters | PASS: start 0:00, 14 chapters, each at least 10 s, each inside its scene |
| £ and "pounds"; no ISA, SIPP or 401(k); no personal questions | PASS |
| 1 Nov 2026 figures kept and dated (Darran, 23 Nov) | PASS: description says "as of 1 Nov 2026"; thumbnail C2 "early-Nov 2026 average rates" |
| No internal business name in any public text or image | PASS |
