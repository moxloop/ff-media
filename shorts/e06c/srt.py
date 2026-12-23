"""Subtitles from the burned-in caption groups."""
import json
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
c=json.load(open('info.json'))['caps']
open('E06_Short_C_v2.srt','w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{s}\n' for i,(a,b,s) in enumerate(c)))
