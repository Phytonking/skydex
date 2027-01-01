import json,sys,random,numpy as np; sys.path[:0]=['lib','run','wd5']
from aip_tap import aq; from viz import viz
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
X=json.load(open('hid/x.json')); T=['nss_two_body_orbit','nss_acceleration_astro','nss_non_linear_spectro','nss_multiple_orbits','nss_multiplicity']
def ns(ids):
    D={}
    for t in T:
        for i in range(0,len(ids),150):
            for r in map(dict,aq(f"select distinct source_id from gaiadr4.{t} where source_id in ({','.join(ids[i:i+150])})")): D.setdefault(r['source_id'],set()).add(t)
    return D
drop={'WDJ123443.47-315243.17':'companion named in SIMBAD','WDJ132446.93-280020.32':'moves too fast to be bound','WDJ082658.00+590849.98':'Fouesneau 2019','WDJ034131.28-644346.96':'El-Badry & Rix 2018'}
def iswd(o): return F(o,'phot_g_mean_mag')+5*np.log10(F(o,'parallax'))-10>9.5+ 3*F(o,'bp_rp') if np.isfinite(F(o,'bp_rp')) else F(o,'phot_g_mean_mag')>16.5
for x in X: x['why']=drop.get(x['gf'],'neighbour is itself a white dwarf or too faint to type' if iswd(x['o']) or F(x['o'],'phot_g_mean_mag')>17 else '')
K=[x for x in X if not x['why']]; h=sorted({x['o']['source_id'] for x in K}); print('kept pairs',len(K),'white dwarfs',len({x['gf'] for x in K}))
Z=np.load('refs/eb/ids.npz'); S=set(Z['s1'].tolist())|set(Z['s2'].tolist()); random.seed(1)
B=[x for x in json.load(open('wd5/B.json')) if int(x['w']['source_id']) in S and int(x['o']['source_id']) in S and x['sep']>4]; C=set()
for x in K:
    P=sorted({y['o']['source_id'] for y in B if abs(F(y['o'],'phot_g_mean_mag')-F(x['o'],'phot_g_mean_mag'))<.7}); C|=set(random.sample(P,min(6,len(P))))
C=sorted(C); a,b=ns(h),ns(C)
for t in T: print(t,sum(t in a.get(i,()) for i in h),'/',len(h),'|',sum(t in b.get(i,()) for i in C),'/',len(C))
print('ANY',len(a),len(h),'|',len(b),len(C)); orb=lambda D,I:sum('nss_two_body_orbit' in D.get(i,()) for i in I)
off=[]
for x in K:
    g=x.get('go') or {}; p=F(g,'parallax'); x['p3']=p; x['p3e']=F(g,'parallax_error'); x['off']=(p-F(x['w'],'parallax'))/np.hypot(x['p3e'],F(x['w'],'parallax_error')) if np.isfinite(p) else None; x['nss']=sorted(a.get(x['o']['source_id'],[])); off.append(x['off'])
print('no DR3 parallax',sum(o is None for o in off),'DR3 off >3 sigma',sum(o is not None and abs(o)>3 for o in off)); json.dump(K,open('hid/k.json','w')); json.dump([x for x in X if x['why']],open('hid/out.json','w'))
import time
for nm,src in dict(Fouesneau19='J/ApJ/870/9',Oh17='J/AJ/153/257',ElBadryRix18='J/MNRAS/480/4884',Tian20='J/ApJS/246/4',Hartman20='J/ApJS/247/66',Rebassa21='J/MNRAS/506/5201',JimenezE19='J/MNRAS/485/2573x',Andrews17='J/MNRAS/472/675',Zhang20='J/ApJS/246/4x').items():
    if nm.endswith('x') or src.endswith('x'): continue
    hit=[];bad=0
    for x in K:
        o=x['o']
        try:
            r=viz(src,f"&-c={float(o['ra']):.5f}%2B{float(o['dec']):.5f}&-c.rs=8".replace('%2B-','-'),20)
            if any(r.values()): hit.append(x['gf'])
        except Exception as e:
            bad+=1
            if bad>3: break
    print(nm,src,'hits',hit,'failed',bad,flush=True)
