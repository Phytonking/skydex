import json,sys,random,numpy as np; sys.path[:0]=['run']; from viz import viz
from concurrent.futures import ThreadPoolExecutor as T
S=json.load(open('clu/sys.json')); Q=[s for s in json.load(open('clu/q.json')) if not s['kn'] and s['cl'] in('IC2391','IC2602','NGC2451A') and s['id']!='5318113619285315840']
src='J/A+A/682/A34/erass1-m'
t=viz(src,'&-c=130.3%2B-53.0&-c.rm=10'.replace('%2B-','-'),3); print({k:(len(v),v[0]) for k,v in t.items()})
def near(a,d):
    for k in range(3):
        try: return any(viz(src,f"&-c={a:.5f}{d:+.5f}".replace('+','%2B')+"&-c.rs=12",3).values())
        except Exception: pass
    return None
random.seed(2); C=[]
for s in Q: C+=random.sample([x for x in S if x['cl']==s['cl'] and x['inH'] and abs(x['G']-s['G'])<.7],6)
with T(5) as ex:
    for nm,L,off in(('unlisted',Q,0),('listed same G',C,0),('listed shifted',C,1/30),('unlisted shifted',Q,1/30)):
        r=list(ex.map(lambda s:near(s['ra'],s['dec']+off),L)); print(nm,sum(bool(x) for x in r),'of',len(L),'fail',sum(x is None for x in r),[s['cl']+' '+s['id'] for s,x in zip(L,r) if x] if nm=='unlisted' else '',flush=True)
