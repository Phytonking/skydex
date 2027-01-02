import json,re,csv,gzip,numpy as np
F=lambda x:float(x) if x not in('',None) else np.nan
P=[p for p in json.load(open('dwd/c.json')) if p['t'] in('both','pcwd','close')]; near={}
for p in P:
    for k in 'af': near[p[k]['source_id']]=(p['sep'],abs(p['MA']-p['MF']))
S={}
for r in csv.DictReader(gzip.open('dsp/lit/DESI_DR1_catalogue_1.0.csv.gz','rt')):
    if r['primary']=='True' and 5000<F(r['TEFF'])<20000 and F(r['distance'])<200: S[r['designation'].split()[-1]]=F(r['mass'])
K={}
for l in open('dsp/lit/2606.25377/table1.txt'):
    t=l.split(); i=next((k for k,x in enumerate(t) if re.fullmatch(r'\d{15,20}',x)),None)
    if i is None: continue
    v=[x for x in t[i+2:] if re.fullmatch(r'-?\d+(\.\d+)?',x)]
    try:
        if 5000<float(v[0])<20000: K[t[i]]=float(v[4])
    except Exception: pass
A={r['source_id'] for r in json.load(open('dwd/a.json'))}
for n,C in(('Swan',S),('Kilic',K)):
    al={i:m for i,m in C.items() if m==m and i in A}; s=np.array([m for i,m in al.items() if i not in near]); print(n,'single',len(s),'median %.3f'%np.median(s),'below 0.45: %.3f'%np.mean(s<.45))
    for lo,hi in((.15,.8),(.8,1.5),(1.5,2.5),(2.5,5)):
        q=[(m,i) for i,m in al.items() if i in near and lo<=near[i][0]<hi]; 
        if q: m=np.array([x[0] for x in q]); print(f'   {lo}-{hi}"',len(m),'median %.3f'%np.median(m),'below 0.45: %d'%sum(m<.45),np.round(np.sort(m)[:12],2))
