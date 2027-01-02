import json,math,numpy as np; src=open('dk/d.py').read().split('S=[j for j in')[0]; exec(src.replace('range(200)','range(60)')); EP=2738.5
K=[]
for r in json.load(open('dk/k.json')):
    try: x=one(r)
    except Exception: continue
    if x: x['samp']*=math.sqrt(max(x['c']/(x['n']-2),1)); x['amp']=abs(x['amp']); x['chin']=x['c']/(x['n']-2); K.append(dict(r,**x))
D={}
for r in json.load(open('dk/d.json')):
    if r['source_id'] not in D or r['samp']<D[r['source_id']]['samp']: D[r['source_id']]=r
b=np.random.default_rng(0)
for lim in(.05,.08,.12):
    for n,R in(('control',K),('heavy',list(D.values()))):
        a=np.array([x['amp'] for x in R if x['samp']<lim and x['chin']<2.5 and x['c0']-x['c']>50]); m=[np.median(b.choice(a,len(a))) for _ in range(2000)]; print(lim,n,len(a),'median %.3f (%.3f-%.3f)'%(np.median(a),*np.percentile(m,[2.5,97.5])),'quantiles',np.round(np.percentile(a,[10,25,75,90]),2))
print('worst controls',[(x['source_id'],round(x['amp'],2),round(x['samp'],3),round(x['P']*365) if 'P' in x else round(float(x['period'])),x['n']) for x in sorted(K,key=lambda x:-abs(x['amp']-1)/x['samp'])[:10]])
