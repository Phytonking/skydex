import json,math,sys,subprocess,collections,numpy as np; sys.path[:0]=['lib']; from aip_tap import aq
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
P=json.load(open('dwd/b.json')); pm=lambda p:math.hypot(F(p['a'],'pmra'),F(p['a'],'pmdec')); cr=lambda p:abs(F(p['a'],'b'))<12 and 235<F(p['a'],'ra')<300
P=[p for p in P if pm(p)>(50 if cr(p) else 20)]; ids=sorted({p[k]['source_id'] for p in P for k in 'af'}); print(len(P),collections.Counter(p['t'] for p in P)); G={}
for i in range(0,len(ids),80):
    for r in aq("select source_id,parallax,parallax_error,phot_g_mean_mag,bp_rp from gaiadr3.gaia_source where source_id in ("+','.join(ids[i:i+80])+")"): G[r['source_id']]=dict(r)
z=np.load('refs/eb/ids.npz'); eb=set(zip(z['s1'].tolist(),z['s2'].tolist())); ebs={x for t in eb for x in t}
open('dwd/ids.txt','w').write('\n'.join(ids)); SK=collections.defaultdict(set)
for l in subprocess.run(['git','-C','../skydex','grep','-o','-F','-f','../gaia-hunt/dwd/ids.txt','upstream/main','--','findings'],capture_output=True,text=True).stdout.split('\n'):
    if l.count(':')>=2: _,f,i=l.split(':')[:3]; SK[i].add(f)
for p in P:
    a,f=p['a']['source_id'],p['f']['source_id']; p['eb']=(int(a),int(f)) in eb or (int(f),int(a)) in eb; p['ebs']=int(a) in ebs or int(f) in ebs; p['ska']=sorted(SK[a]); p['skf']=sorted(SK[f]); p['g3a']=G.get(a); p['g3f']=G.get(f); p['s3']=[F(x,'parallax')/F(x,'parallax_error') for x in(p['g3a'],p['g3f'])]
json.dump(P,open('dwd/c.json','w')); print('DR3 ids',len(G),'of',len(ids),'EB ids',len(ebs),'EB pairs',sum(p['eb'] for p in P),'both on Skydex',sum(bool(p['ska'] and p['skf']) for p in P))
N=[p for p in P if not p['eb'] and not(p['ska'] and p['skf'])]; print('left',len(N),collections.Counter(p['t'] for p in N)); bad=lambda p:not all(s>5 for s in p['s3']); print('no good DR3 plx',sum(map(bad,N)),collections.Counter(p['t'] for p in N if bad(p)))
print(np.histogram([p['sep'] for p in N],[.15,.4,.65,1,1.5,2,3,4,5])); print(collections.Counter(f.split('/')[-2]+'/'+f.split('/')[-1] for p in P for f in set(p['ska'])&set(p['skf'])).most_common(12))
