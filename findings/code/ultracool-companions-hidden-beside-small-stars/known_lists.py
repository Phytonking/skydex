import json,math,sys,subprocess,collections,csv,re,numpy as np; sys.path[:0]=['lib','run']; from aip_tap import aq
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
P=json.load(open('cuc/d.json')); ids=sorted({p['b']['source_id'] for p in P}|{p['a']['source_id'] for p in P}); G={}
for i in range(0,len(ids),60):
    for r in aq("select source_id,parallax,parallax_error,phot_g_mean_mag,ruwe from gaiadr3.gaia_source where source_id in ("+','.join(ids[i:i+60])+")"): G[r['source_id']]=dict(r)
z=np.load('refs/eb/ids.npz'); eb=set(z['s1'].tolist())|set(z['s2'].tolist())
pat='\n'.join(ids); open('/tmp/ids.txt','w').write(pat)
g=subprocess.run(['git','-C','../skydex','grep','-o','-F','-f','/tmp/ids.txt','upstream/main','--','findings'],capture_output=True,text=True).stdout.split('\n'); SK=collections.defaultdict(set)
for l in g:
    if l.count(':')>=2: _,f,i=l.split(':')[:3]; SK[i].add(f)
RO=open('nbr/roske/r/data/finds.csv').read(); GA=open('cwd/dl/gaia_dr4_200pc_ucd_candidates_with_parallax.csv').read(); exec(open('nbr/d.py').read().split("N=json.load")[0]); SB={}
for i in range(0,len(ids),50):
    for r in tap("select i.id,b.main_id,b.otype,b.sp_type,b.nbref from ident i join basic b on b.oid=i.oidref where i.id in ("+','.join(f"'Gaia DR3 {k}'" for k in ids[i:i+50])+")"):
        if 'ERR' not in r: SB[r['id'].split()[-1]]=r
for p in P:
    b,a=p['b']['source_id'],p['a']['source_id']; p['g3']=G.get(b) or {}; p['eb']=int(b) in eb; p['sk']=sorted(SK.get(b,())); p['ska']=sorted(SK.get(a,())); p['ro']=b in RO; p['ga']=b in GA; p['sb']=SB.get(b); p['sa']=SB.get(a)
json.dump(P,open('cuc/e.json','w'))
n3=[p for p in P if not F(p['g3'],'parallax')==F(p['g3'],'parallax')]; print('no DR3 plx',len(n3),'in El-Badry',sum(p['eb'] for p in P),'Skydex',sum(bool(p['sk']) for p in P),'Roske',sum(p['ro'] for p in P),'Gagne',sum(p['ga'] for p in P))
print(collections.Counter(f for p in P for f in p['sk']).most_common(20))
N=[p for p in P if not(p['eb'] or p['sk'] or p['ro'] or p['ga'])]; print('left',len(N),'of these no DR3 plx',sum(p in n3 for p in N))
for p in sorted(N,key=lambda p:-p['MB']): print(p['b']['source_id'],f"{1000/F(p['a'],'parallax'):.0f}pc sep{p['sep']:.2f} {p['au']:.0f}au MB{p['MB']:.1f} MA{p['MA']:.1f} GA{F(p['a'],'phot_g_mean_mag'):.1f} c{F(p['a'],'bp_rp'):.2f} dplx{p['dplx']:.1f} dv{p['dv']:.1f}/{p['vesc']:.1f} ruwe{F(p['b'],'ruwe'):.2f}",'DR3plx' if p not in n3 else '',(p['sa'] or {}).get('main_id'),(p['sa'] or {}).get('sp_type'),[f.split('/')[-2:] for f in p['ska']][:2])
