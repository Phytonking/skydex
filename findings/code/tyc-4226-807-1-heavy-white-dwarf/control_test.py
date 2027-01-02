import json,numpy as np,math; src=open('dk/d.py').read().split('S=[j for j in')[0]; exec(src); EP=2738.5
R=[]
for r in json.load(open('dk/k.json')):
    try: x=one(r)
    except Exception: continue
    if x: x['samp']*=math.sqrt(max(x['c']/(x['n']-2),1)); x['amp']=abs(x['amp']); x['chin']=x['c']/(x['n']-2); x['id']=r['source_id']; R.append(x)
G=[x for x in R if x['samp']<.1 and x['chin']<2.5 and x['c0']-x['c']>50]; a=np.array([x['amp'] for x in G]); s=np.array([x['samp'] for x in G]); w=1/s**2
print('control: fitted',len(R),'precise',len(G),'weighted amplitude %.3f+-%.3f median %.3f chi2 about 1: %.0f'%(np.sum(w*a)/w.sum(),w.sum()**-.5,np.median(a),np.sum(((a-1)/s)**2)))
