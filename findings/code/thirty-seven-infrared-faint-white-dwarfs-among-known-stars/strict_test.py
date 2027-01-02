import json,math,numpy as np,csv,io,time,urllib.request,urllib.parse
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
S=json.load(open('irg/c.json')); ids=set(json.load(open('irg/scholz.json')))
def D(c): return (c['r']-c['i'])-(-.11+.6*(c['g']-c['r']))
def test(r):
    v=[]
    for k,c in r['c'].items():
        d=D(c); e=math.hypot(max(c['er'],.01)*1.6,max(c['ei'],.01),.01,.02)
        if d==d: v.append((e,d,k,c))
    if not v: return None
    e,d,k,c=min(v,key=lambda x:x[0]); iz=[(x[3]['i']-x[3]['z'],math.hypot(x[3]['ei'],x[3]['ez'],.02)) for x in v if x[3]['z']==x[3]['z']]
    ok=d<-.2 and d/e<-4 and all(x[1]<-.1 for x in v) and not any(a>.1+2*(b if b==b else .1) for a,b in iz)
    return dict(ok=ok,d=d,e=e,k=k)
for r in S: r['t']=test(r)
K=[r for r in S if r['known'] and r['t']]; print('Bergeron stars with gri',len(K),'pass',sum(r['t']['ok'] for r in K),'miss',[(round(r['MG'],1),round(r['t']['d'],2)) for r in K if not r['t']['ok']])
A=[r for r in S if r['t'] and not r['known']]; P=[r for r in A if r['t']['ok']]; print('others with gri',len(A),'pass',len(P),'in Scholz',sum(r['source_id'] in ids for r in P))
print('D histogram others',np.histogram([r['t']['d'] for r in A],[-2,-.8,-.6,-.4,-.3,-.2,-.1,0,.1,.2,1]))
json.dump([r for r in P],open('irg/pass.json','w')); json.dump(S,open('irg/e.json','w'))
def nm(r):
    d=F(r,'dec')-17.5*F(r,'pmdec')/3.6e6; a=F(r,'ra')-17.5*F(r,'pmra')/3.6e6/math.cos(math.radians(d)); h=a/15; x=abs(d); return f"J{int(h):02d}{int(h%1*60):02d}{'+' if d>=0 else '-'}{int(x):02d}{int(x%1*60):02d}"
for r in sorted(P,key=lambda r:r['t']['d']): print(nm(r),r['source_id'],f"{1000/F(r,'parallax'):.0f}pc M{r['MG']:.1f} D{r['t']['d']:.2f}±{r['t']['e']:.2f}",'Scholz' if r['source_id'] in ids else '', {k:(round(c['g'],2),round(c['r'],2),round(c['i'],2),round(c['z'],2)) for k,c in r['c'].items()})
print('REJECT',[(nm(r),round(r['t']['d'],2)) for r in A if r['s'] and not r['t']['ok']])
