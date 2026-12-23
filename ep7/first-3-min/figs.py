from decimal import Decimal as D, ROUND_HALF_UP
import json
R=float(1.2509**(1/12)-1)
r2=lambda x:float(D(repr(x)).quantize(D('.01'),ROUND_HALF_UP))
def run(pct=.01,floor=5,held=None,B=3000.):
    rows=[];b=B
    while b>0.004:
        i=r2(b*R);p=held if held else max(r2(i+pct*b),floor);p=min(p,r2(b+i));b=r2(b+i-p);rows.append((p,i,r2(p-i),b))
    return rows
def ym(n):return f'{n//12}y{n%12}m'
if __name__=='__main__':
    print('monthly',R)
    for nm,k in dict(min1={},floor25=dict(floor=25),p2=dict(pct=.02),p25=dict(pct=.025),held=dict(held=86.49)).items():
        a=run(**k);print(nm,a[0],len(a),ym(len(a)),'int',round(sum(x[1] for x in a),2),'paid',round(sum(x[0] for x in a),2),'last',a[-1])
    a=run();h=run(held=86.49)
    for m in(1,12,18,57,60,69,120,180,240,300,340,341):print('min',m,a[m-1],'cum paid',round(sum(x[0] for x in a[:m]),2),'int',round(sum(x[1] for x in a[:m]),2),'off',round(sum(x[2] for x in a[:m]),2))
    for m in(12,18,56,57):print('held',m,h[m-1],'int',round(sum(x[1] for x in h[:m]),2),'off',round(sum(x[2] for x in h[:m]),2))
    print('half at',next(i+1 for i,x in enumerate(a) if x[3]<=1500),'first floor month',next(i+1 for i,x in enumerate(a) if x[0]==5))
    json.dump(dict(min=a,held=h),open('/home/claude/e07/figs.json','w'));open('/home/claude/e07/figs.js','w').write('const MIN='+json.dumps(a)+',HELD='+json.dumps(h)+';')
