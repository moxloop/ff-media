# Extra figures for the rest of the film, worked out from the same rule as figs.py.
import json
from figs import run
P25=run(pct=.025);json.dump(P25,open('figs2.json','w'));open('figs2.js','w').write('const P25='+json.dumps(P25)+';')
