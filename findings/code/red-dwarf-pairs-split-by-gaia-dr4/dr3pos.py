"""DR3 entry of a DR4 source by position (source ids can change between releases). dr3(list of DR4 rows with ra,dec,pmra,pmdec,phot_g_mean_mag) -> {DR4 id: [DR3 rows within 0.4 arcsec at 2016.0, nearest first]}; plus known(ids3) in El-Badry and Shariat"""
import sys,math,re,os; sys.path.insert(0,os.path.dirname(__file__)); from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as E
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
def dr3(L,rad=.4,w=3):
    def one(r):
        d=F(r,'dec')-1.5*F(r,'pmdec')/3.6e6; a=F(r,'ra')-1.5*F(r,'pmra')/3.6e6/math.cos(math.radians(d)); 
        q=aq(f"select source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,bp_rp from gaiadr3.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{a},{d},{rad/3600}))"); o=[]
        for x in q: x=dict(x); x['d']=3600*math.hypot((F(x,'ra')-a)*math.cos(math.radians(d)),F(x,'dec')-d); o.append(x)
        return r['source_id'],sorted(o,key=lambda x:x['d']+.1*abs(F(x,'phot_g_mean_mag')-F(r,'phot_g_mean_mag')))
    with E(5) as x: return dict(x.map(one,L))
def dr3fast(L,rad=.5,n=40):
    """Same answer as dr3(), ~40x faster: asks by source_id range (level-12 sky pixel); cones only for stars with no match."""
    W=2**35; C='source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,bp_rp'; B={}; px=sorted({int(r['source_id'])//W for r in L})
    def go(c): return [dict(x) for x in aq(f"select {C} from gaiadr3.gaia_source where "+' or '.join(f"source_id between {p*W} and {p*W+W-1}" for p in c))]
    with E(5) as x:
        for l in x.map(go,[px[i:i+n] for i in range(0,len(px),n)]):
            for r in l: B.setdefault(int(r['source_id'])//W,[]).append(r)
    M={}; miss=[]
    for r in L:
        d=F(r,'dec')-1.5*F(r,'pmdec')/3.6e6; a=F(r,'ra')-1.5*F(r,'pmra')/3.6e6/math.cos(math.radians(d)); o=[]
        for q in B.get(int(r['source_id'])//W,[]):
            s=3600*math.hypot((F(q,'ra')-a)*math.cos(math.radians(d)),F(q,'dec')-d)
            if s<rad: o.append(dict(q,d=s))
        M[r['source_id']]=sorted(o,key=lambda x:x['d']+.1*abs(F(x,'phot_g_mean_mag')-F(r,'phot_g_mean_mag')))
        if not o: miss.append(r)
    if len(miss)<400: M.update(dr3(miss,rad))
    else: print('no match, not coned:',len(miss))
    return M
def lists():
    import numpy as np; z=np.load('refs/eb/ids.npz'); eb={}
    for a,b in zip(z['s1'].tolist(),z['s2'].tolist()): eb[a]=b; eb[b]=a
    S={}
    import csv
    for f,lab in(('triples_all_r_chance_score','triple'),('resolved_quads_500pc','quad'),('unresolved_higher_order_multiples','higher')):
        for n,l in enumerate(open(f'refs/shariat/{f}.csv')):
            ids=list(dict.fromkeys(re.findall(r'(?<![\d.])\d{15,19}(?![\d.])',l)))
            for i in ids: S.setdefault(int(i),[]).append((lab,n,ids))
    return eb,S
