"""E12 publish pack: chapters from the build's own scene starts; description, titles and settings; checks. python3 pack.py"""
import os, sys, json, re
os.environ["FF_PART"] = "full"; os.environ["PYTHONHASHSEED"] = "0"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "build")); sys.dont_write_bytecode = True
import build as B
CH = [("s01", "The 4.9% loan that costs 6.6%"), ("s03", "What APR shows, and what it misses"), ("s04", "Interest rate against APR"), ("s05", "Two loans side by side"), ("s06", "Same fee, shorter loan"),
      ("s07", "Blind spot one: time"), ("s08", "Blind spot two: deals that change"), ("s09", "A question for the comments"), ("s10", "What representative means"), ("s11", "Some honest limits"), ("s12", "Three numbers to line up"), ("s13", "In short")]
rows = [(int(B.SBY[k]["start"] + .4), t) for k, t in CH]                    # nearest second, never more than 0.6 s before the scene
assert [f"{s//60}:{s%60:02d}" for s, _ in rows] == ["0:00", "0:23", "0:47", "1:32", "2:30", "3:02", "3:48", "4:36", "4:50", "5:41", "6:08", "6:40"]; assert rows[0][0] == 0 and all(b[0] - a[0] >= 10 for a, b in zip(rows, rows[1:]))
chap = "\n".join(f"{s//60}:{s%60:02d} {t}" for s, t in rows)
DISC = B.DISCLOSURE; T1 = "APR vs Interest Rate: Why the 4.9% Loan Costs More Than the 5.9% One"
desc = f"""{T1}: a loan advertised at 4.9% with a £400 fee really costs 6.6% a year, and £188 more than a 5.9% loan with no fee. This video shows how APR catches the fee, the two things even APR can't see, and three numbers to line up on any loan offer.

Example assumptions
- All loans are invented examples: £10,000 borrowed over 5 years unless stated. They are not quotes or today's rates.
- Loan A: 5.9%, no fee. Loan B: 4.9% with a £400 arrangement fee added to the loan. Loan C: 0% for 12 months, then 24%, paying £192.15 a month.
- Rates are yearly effective rates, and the total repayable assumes no early repayment, missed payments or other fees.

Sources
- FCA policy statement PS26/24 on consumer credit promotions, November 2026 (the 51% representative APR threshold): https://www.fca.org.uk/publication/policy/ps26-24.pdf
- FCA research note, 29 April 2026 (what APR and representative APR mean): https://www.fca.org.uk/publication/research-notes/navigating-disclosure-trade-off-balancing-flexibility-standardisation-cost-credit-information.pdf

Chapters
{chap}

{DISC}

#APR #loans #ukmoney
"""
assert len(desc) < 5000 and DISC in desc and not re.search(r"moxloop|\bISA\b|SIPP|401", desc, re.I)
PIN = "If a loan advert could show only one number in big print, which should it be: the APR, the monthly payment, or the total repayable? And why?"
assert "A question for the comments. " + PIN == B.TEXT["s09"]
TAGS = "apr vs interest rate, what is apr, apr explained, representative apr, loan fees, personal loan uk, 0% finance, total amount repayable, cost of borrowing, figures forward"; assert len(TAGS) < 500
TITLES = [T1, "APR, Drawn Out: The Number Lenders Don't Headline", "The Lowest Rate Isn't the Cheapest Loan. Here's the Sum"]; assert all(len(t) <= 100 for t in TITLES)
open(HERE + "/e12_description.txt", "w").write(desc); m = lambda x: f"{int(x)//60}:{x%60:04.1f}"; e = B.SBY["s14"]["start"]
SA = f"""4.9% Loan, Really 6.6%: a loan advertised at 4.9% with a £400 fee added really costs 6.6% a year. Here's why the APR is the number to compare.

Example: £10,000 over 5 years. Example figures, not today's rates.
Full video on the channel: {T1}

{DISC}

#APR #loans #ukmoney"""
open(HERE + "/e12_shortA_description.txt", "w").write(SA + "\n")
md = f"""# E12 publish pack (Producer, Mon 21 Dec 2026)

Not approved. Nothing uploaded or scheduled.

## Long video, Wed 23 Dec 2026 16:00 UK
- File: ep12/out/e12_full.mp4 (rejoin `cat e12_full.mp4.part? > e12_full.mp4`, check with e12_full.mp4.sha256), 7:21.6. Captions: ep12/out/e12_full.srt, English (United Kingdom).

### Title (Darran's choice, 21 Dec 2026: option 1)
{T1} ({len(T1)} characters)

### Thumbnails, Test & Compare (Darran's choice, 21 Dec 2026: A and C; B dropped)
- A, thumbs/e12_thumb_A_percent_1280.png: 6.6%, TRUE APR, iceberg. On screen at 0:04.7.
- C, thumbs/e12_thumb_C_bait_1280.png: £188, COSTS MORE, baited hook. On screen at 0:{B.Wt('s01','a hundred and eighty'):04.1f}.
- Both are number-led, so the rule that the test compares different ideas is not fully met. That is Darran's choice.

### Description
Paste e12_description.txt (it opens by restating the chosen title).

### Tags
{TAGS}

### Settings
- Altered or synthetic content: Yes. Made for kids: No. Category: Education. Language: English (United Kingdom). Public, not a Premiere.
- Playlist: Debt and credit (create it if missing, with Darran's yes).
- End screen, {m(B.TOTAL-12)} to {m(B.TOTAL)}: video element on the empty left half (Episode 10, Fixed or variable), Subscribe element over the logo on the right.
- Cue times: T1 0:00.0, T2 0:19.5, T3 0:45.9, T4 2:16.6, T5 4:22.3, T6 4:36.3.

### Pinned comment (scene 9, word for word)
{PIN}

## Short A, Sat 26 Dec 2026 16:00 UK
- Scheduled by hand in YouTube Studio, after Darran approves it in chat. Not through Metricool.
- Title (Darran's choice, 21 Dec 2026 21:20 UK): 4.9% Loan, Really 6.6%
- Description: e12_shortA_description.txt. Related video: the E12 long video (set once it is public). Same synthetic-content, kids and language settings.
- Short B Mon 28 Dec and Short C Wed 30 Dec, both 16:00 UK, wait for Short A's QA and review.
"""
open(HERE + "/e12_publish_pack.md", "w").write(md); print(chap); print([len(t) for t in TITLES], len(desc), len(TAGS))
