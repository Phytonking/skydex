# Would Gaia's image flags show a luminous companion at 0.10-0.20 arcsec? Real WDS pairs, G 12-15
import sys,re,time,json,numpy as np; sys.path.insert(0,'lib'); from concurrent.futures import ThreadPoolExecutor as X; from aip_tap import aq as _aq
def aq(q):
    for k in range(6):
        try: return [dict(x) for x in _aq(q)]
        except Exception: time.sleep(5)
    return []
L=[]
for l in open('refs/wds/w.txt',errors='ignore'):
    try:
        y=int(l[28:32]); s=float(l[52:57]); m1,m2=float(l[58:63]),float(l[64:69]); c=l[112:130]
        if y>=2008 and .10<=s<=.20 and 11.5<m1<16 and 0<=m2-m1<3: L.append((l[:10],l[10:17].strip(),y,s,m1,m2-m1,15*(int(c[0:2])+int(c[2:4])/60+float(c[4:9])/3600),(1 if c[9]=='+' else -1)*(int(c[10:12])+int(c[12:14])/60+float(c[14:18])/3600)))
    except Exception: pass
print("WDS pairs",len(L),flush=True) 
def one(p):
    r=aq(f"select source_id,phot_g_mean_mag g,ipd_gof_harmonic_amplitude h,ipd_frac_high_gof f,ipd_frac_multi_peak mp,ruwe,pmra,pmdec,ra,dec from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{p[6]},{p[7]},0.0035)) and phot_g_mean_mag<15.5")
    r=[q for q in r if q['h'] not in(None,'')]
    return (p,min(r,key=lambda q:float(q['g']))) if r else None
with X(6) as x: R=[z for z in x.map(one,L[::max(1,len(L)//240)]) if z]
json.dump(R,open('orp/t.json','w'))
for lo,hi in((0,.5),(.5,1),(1,1.5),(1.5,2),(2,3)):
    k=[q for p,q in R if lo<=p[5]<hi and 12<float(q['g'])<15.3]
    if k: h=np.array([float(q['h']) for q in k]); f=np.array([float(q['f'] or 0) for q in k]); print(f'dm {lo}-{hi} n{len(k)} harm',np.percentile(h,[0,10,50,90]).round(2),'high_gof',np.percentile(f,[0,10,50,90]).round(0),'as quiet as LP 425-244:',int(((h<=.13)&(f<=1)).sum()),'hg<=1:',int((f<=1).sum()))
