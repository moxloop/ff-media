"""Thumbnail A with the realistic iceberg (Darran, 22 Dec 2026). Text, number, stamp and layout come from the same calls as thumbs.py; only the picture changes.
python3 thumb_a_real.py"""
import os, json, re, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(HERE, "thumbs.py")).read(); __file__ = os.path.join(HERE, "thumbs.py"); exec(src[:src.index("# ---- A (percentage)")])
import iceberg
R, A, M = iceberg.render(); can = base(1390, 330); c = np.asarray(can, np.float32) * (1 - A[..., None]) + R; can = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))
line = next(l for l in src.splitlines() if l.startswith('text(d, (90, 100), "THE 4.9% LOAN"')); pm = ((M > .12) | (A > .35)).astype(np.uint8) * 255      # ice plus any clearly visible water
d = ImageDraw.Draw(can); exec(line.replace('"A_percent"', '"A_real"'))
json.dump(REP["A_real"], open(HERE + "/thumb_A_real_checks.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(REP["A_real"], ensure_ascii=False))
o = Image.new("RGB", (1960, 660), INK); f = F("a", 44); q = ImageDraw.Draw(o)
for i, (n, s_) in enumerate((("A_percent", "BEFORE"), ("A_real", "AFTER"))): o.paste(Image.open(f"{HERE}/e12_thumb_{n}.png").convert("RGB").resize((960, 540), Image.LANCZOS), (10 + 980 * i, 90)); q.text((490 + 980 * i, 44), s_, font=f, fill=CREAM, anchor="mm")
o.save(HERE + "/compare_A_before_after.png", optimize=True)
