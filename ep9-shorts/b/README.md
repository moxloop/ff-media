# Episode 9 Short B: starting at 35 takes £367 a month to match £200 from 25

v2, 30 Dec 2026: the opening now says "start saving", as Darran asked (voice, headline, title, texts). Built 30 Dec 2026 to the Shorts standard. NOT approved, awaiting QA, not published. The idea-and-picture stop was waived for E09 (Darran, chat, 30 Dec 2026).

- `E09_Short_B.mp4` / `.srt`: 1080x1920, 30 fps. `E09_Short_B_key_picture.png`: the key picture.
- `figs.py`: every figure, month by month, writes `figs.js`. `scene.js`: the whole scene; `frame(t)` draws any moment. Tree height = pot value at that age; can face area = monthly payment.
- `sprites.py`: cut-outs from `tree_raw.png` and `can_raw.png` (new pictures). `trim.py`: shortens pauses in `voice_raw.mp3` (made by `splice.py`: new first sentence plus take 2; Runway voice l30f87tf05uxyknGdDw6, Eleven v4, take 2) and plays it 6% faster.
- `check.py`: every frame, amounts, scale and text limits.
- Text files are drafts. Replace [E09 LINK].

To rebuild: copy to /home/claude/e09b/s09b, install Anton, Oswald, Caveat and Inter. Then figs.py, sprites.py, trim.py, align.py, shot.py, check.py, srt.py, render.py in two halves (p1.mp4, p2.mp4), finish.sh.
