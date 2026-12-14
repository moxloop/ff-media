"""Gaps between visual developments (entrances, marker strokes, counts) per shot, from the build's own event record; and glyph coverage."""
import sys, json
sys.dont_write_bytecode = True
import build as B
from PIL import ImageDraw, Image
from fontTools.ttLib import TTFont
rows = []; nev = 0
for sh in B.SHOTS:
    B.V.COLLECT = []; base = Image.new("RGB", (B.CW, B.CH), B.PAPER); sh["fn"](base, ImageDraw.Draw(base), 9999.0, (960, 540, 1))
    ev = sorted({round(sh["scene_start"] + t, 2) for t, nm, d in B.V.COLLECT if sh["start"] - .05 <= sh["scene_start"] + t < sh["end"]}); B.V.COLLECT = None
    pts = [sh["start"]] + ev + [sh["end"]]; gaps = [(round(b - a, 2), a) for a, b in zip(pts, pts[1:])]; nev += len(ev)
    g = max(gaps); rows.append((sh["name"], round(sh["start"], 2), round(sh["end"], 2), len(ev), g[0], round(g[1], 2)))
for r in rows: print("%-8s %7.2f-%7.2f  events %3d  longest gap %5.2f s from %.2f" % r)
print("entrance/marker events in the opening:", nev)
chars = set("".join(B.SCRIPT_SCREEN))
for f in ["Oswald.ttf", "Caveat.ttf", "Anton-Regular.ttf"]:
    cm = TTFont(B.KIT + "/fonts/" + f).getBestCmap(); print(f, "missing:", sorted(c for c in chars if ord(c) not in cm and c != " "))
cm = TTFont("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf").getBestCmap(); print("Inter", "missing:", sorted(c for c in chars if ord(c) not in cm and c != " "))
