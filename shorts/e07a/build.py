"""Re-runs every figure (figs.py), writes figs.js, and joins the drawing kit (kit.js) and scene (scene.js) into short.html."""
import json
from figs import run
m,h=run(),run(held=86.49)
assert (len(m),len(h),m[0][0],h[0][0])==(341,57,86.49,86.49)
assert (round(sum(x[1] for x in m)),round(sum(x[1] for x in h)))==(5433,1909)
assert [round(m[k-1][3]) for k in(60,120,216)]==[1641,898,342] and m[59][3]>1500 and m[-1][3]==h[-1][3]==0
json.dump(dict(min=[[r[0],r[3]] for r in m],held=[[r[0],r[3]] for r in h]),open('figs.json','w'))
open('figs.js','w').write('const FIG='+open('figs.json').read()+';')
open('short.html','w').write('<!doctype html><meta charset=utf8><style>body{margin:0}</style><canvas id=c width=1080 height=1920></canvas><script src="cues.js"></script><script src="figs.js"></script><script src="kit.js"></script><script src="scene.js"></script>')
