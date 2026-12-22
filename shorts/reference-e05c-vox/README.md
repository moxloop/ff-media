# Reference Short (test only, never published)

The example that the Shorts standard points to, built 22 Dec 2026.

- `E05_Short_C_Vox_test.mp4`: the reference. `E05_Short_C_fresh_test_Opus_5.6.mp4`: the earlier cartoon version.
- `vox.html`: the whole scene, drawn on a canvas. `frame(t)` draws any moment. `cues.js`: word timings.
- `align.py` makes the word timings, `sprites.py` cuts out the pictures, `vshot.py` makes stills, `vrender.py START END OUT.mp4` renders frames, `audio.py` mixes voice, music and effects (the music file is in house-style/sfx).
- Scripts use the path /home/claude/new; change it to wherever the folder is copied. Install the three .ttf fonts first.
- To correct in real builds: groceries pass x 870 at their biggest; captions centre on x 490, not 540.
