import json,sys,numpy as np; sys.path[:0]=['lib']; from aip_tap import aq
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
X=[x for x in json.load(open('wd5/b7.json')) if x['gf'] and x['sep']>4]; X=[x for x in X if x['dv']<x['ve']+2*x['ev']+.05]
print(len(X)); hosts=sorted({x['o']['source_id'] for x in X})
tabs=[r['table_name'] for r in map(dict,aq("select table_name from tap_schema.tables where table_name like 'gaiadr4.nss%'"))]; print(tabs)
def look(ids):
    N={}
    for t in tabs:
        cols=[r['column_name'] for r in map(dict,aq(f"select column_name from tap_schema.columns where table_name='{t}'"))]
        if 'source_id' not in cols: continue
        want=[c for c in('source_id','nss_solution_type','solution_type','period','period_error','eccentricity','semi_amplitude_primary','significance','parallax','m2','m2_lower','mass_ratio','goodness_of_fit') if c in cols]
        for i in range(0,len(ids),150):
            try:
                for r in map(dict,aq(f"select {','.join(want)} from {t} where source_id in ({','.join(ids[i:i+150])})")): N.setdefault(r['source_id'],[]).append((t[12:],{k:str(v)[:9] for k,v in r.items() if k!='source_id' and v not in('',None)}))
            except Exception as e: print(t,repr(e)[:80])
    return N
N=look(hosts); json.dump(N,open('hid/nss.json','w'))
# comparison: EB21-listed white dwarf + star pairs, same host brightness
import random; random.seed(1); Z=np.load('refs/eb/ids.npz'); S=set(Z['s1'].tolist())|set(Z['s2'].tolist())
B=[x for x in json.load(open('wd5/B.json')) if int(x['w']['source_id']) in S and int(x['o']['source_id']) in S and x['sep']>4]; G=sorted(F(x['o'],'phot_g_mean_mag') for x in X); C=[]
for g in G: C+=random.sample([x['o']['source_id'] for x in B if abs(F(x['o'],'phot_g_mean_mag')-g)<.7],min(6,sum(abs(F(x['o'],'phot_g_mean_mag')-g)<.7 for x in B)))
C=sorted(set(C)); M=look(C); ns=lambda D,i:any(t not in('resolved_pair',) for t,_ in D.get(i,[]))
print('hosts with non-single solution',sum(ns(N,i) for i in hosts),'of',len(hosts),'| comparison',sum(ns(M,i) for i in C),'of',len(C))
for x in sorted(X,key=lambda x:F(x['o'],'phot_g_mean_mag')):
    o=x['o']; g=x.get('go') or {}; dp=F(g,'parallax'),F(g,'parallax_error')
    nm=[l[6:].split(' refs')[0].strip() for l in x['L'] if l.startswith('SIM-U')]
    print(x['gf'],o['source_id'],nm[-1:] ,f"G{F(o,'phot_g_mean_mag'):.1f} {x['sep']:.1f}\" {x['au']:.0f}au {1000/F(o,'parallax'):.0f}pc DR3 {dp[0]:.2f}±{dp[1]:.2f} DR4 {F(o,'parallax'):.2f}±{F(o,'parallax_error'):.2f} WD {F(x['w'],'parallax'):.2f} dv{x['dv']:.2f}/{x['ve']:.2f}",N.get(o['source_id'],'-'))
json.dump(X,open('hid/x.json','w'))
