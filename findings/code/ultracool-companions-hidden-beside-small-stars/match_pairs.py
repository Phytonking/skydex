"""Pairs: colourless faint DR4 source + brighter star within 5 arcsec, same parallax and motion. Control: faint positions shifted by 30 arcsec."""
import json,math,numpy as np
from scipy.spatial import cKDTree
F=lambda r,k:float(r[k]) if (r or {}).get(k) not in(None,'','None') else float('nan')
A=json.load(open('cuc/a.json')); S=[r for r in A if F(r,'phot_rp_mean_mag')!=F(r,'phot_rp_mean_mag')]; C=json.load(open('cuc/c.json'))
xyz=lambda a,d:np.array([np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]).T
c={k:np.array([F(r,k) for r in C]) for k in('ra','dec','parallax','parallax_error','pmra','pmdec','pmra_error','pmdec_error','phot_g_mean_mag','bp_rp')}; t=cKDTree(xyz(c['ra'],c['dec']))
def mass(M): return float(np.interp(M,[3,5,7,9,11,13,14.5,16],[1.3,.95,.7,.5,.3,.13,.09,.08]))
def run(sh):
    o=[]
    for r in S:
        a,d=F(r,'ra')+sh/3600/math.cos(math.radians(F(r,'dec'))),F(r,'dec'); ru=F(r,'ruwe')
        if ru>1.6: continue
        for j in t.query_ball_point(xyz(a,d),5/206265):
            if C[j]['source_id']==r['source_id'] or c['phot_g_mean_mag'][j]>F(r,'phot_g_mean_mag')-.3: continue
            s=math.hypot((c['ra'][j]-a)*math.cos(math.radians(d)),c['dec'][j]-d)*3600; p=c['parallax'][j]; e=math.hypot(c['parallax_error'][j],F(r,'parallax_error')); dp=abs(F(r,'parallax')-p)
            if dp>3.5*e or dp>.12*p: continue
            dm=math.hypot(c['pmra'][j]-F(r,'pmra'),c['pmdec'][j]-F(r,'pmdec')); em=math.hypot(F(r,'pmra_error'),F(r,'pmdec_error')); MA=c['phot_g_mean_mag'][j]+5*math.log10(p)-10; au=s*1000/p; vesc=42.1*math.sqrt((mass(MA)+.1)/au); dv=4.74*dm/p
            if dv>1.5*vesc+3*4.74*em/p: continue
            o.append(dict(b=r,a=C[j],sep=s,au=au,dplx=dp/e,dv=dv,vesc=vesc,MA=MA,MB=F(r,'phot_g_mean_mag')+5*math.log10(p)-10))
    return o
P=run(0); print('pairs',len(P),'control',len(run(30)),len(run(-30)),len(run(60)))
json.dump(P,open('cuc/d.json','w'))
import collections; print('sep',np.histogram([p['sep'] for p in P],[0,.5,1,1.5,2,2.5,3,4,5])[0],'MB',np.histogram([p['MB'] for p in P],[14,15,16,17,18,19,20])[0])
