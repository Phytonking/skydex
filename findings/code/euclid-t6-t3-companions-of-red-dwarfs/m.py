"""Euclid-confirmed L/T dwarfs (arXiv 2611.35138 tables) against nearby Gaia DR4 stars: does the dwarf move with the star? real stars and the same list shifted"""
import csv,re,sys,json,numpy as np; sys.path.insert(0,'run'); from viz import viz; from concurrent.futures import ThreadPoolExecutor as T
H=list(csv.DictReader(open('bd/host.csv'))); g=lambda k:np.array([float(h[k]) for h in H]); a,d,p,pa,pd=g('ra'),g('dec'),g('parallax'),g('pmra'),g('pmdec'); P=[]; seen=set()
for l in open('bd/ucs/2611.35138/main.tex'):
    m=re.match(r'(E\d+) & (J\S+) & ([\d.]+) & (-?[\d.]+) & (\S+) & (\S+) & (\S+) & (\S+) & (\S+) & (\S+)',l)
    if not m or m[1] in seen: continue
    seen.add(m[1]); A,D=float(m[3]),float(m[4])
    try: sp=float(m[10])
    except: sp=np.nan
    for sh in(0,.5,-.5,1,-1):
        s=np.hypot((a-A)*np.cos(np.radians(D)),d-D-sh)*3600
        for j in np.nonzero((s*1000/p<20000)&(s<400))[0]:
            if sp==sp and abs(np.log(sp*p[j]/1000))>.6: continue
            P.append(dict(e=m[1],t=m[5],ra=A,dec=D,J=m[8],sp=sp,sh=sh,h=H[j]['source_id'],d=1000/p[j],sep=float(s[j]),au=float(s[j]*1000/p[j]),pm=(pa[j],pd[j]),G=float(H[j]['phot_g_mean_mag'])))
print(len(seen),'dwarfs; pairs real',sum(x['sh']==0 for x in P),'shifted/4',sum(x['sh']!=0 for x in P)/4)
U={x['e']:x for x in P}; f=lambda x,k:float(x[k]) if x.get(k) not in(None,'') else np.nan
def go(x):
    o={}
    for c,n in(('II/371/des_dr2','des'),('II/367/vhs_dr5','vhs'),('II/365/catwise','cw')):
        try: o[n]=[y for v in viz(c,f"&-c={x['ra']:.6f}{x['dec']:+.6f}&-c.rs=4",10).values() for y in v]
        except Exception as e: o[n]=None
    return x['e'],o
with T(6) as ex: O=dict(ex.map(go,U.values()))
json.dump((P,O),open('tdw/m.json','w'),default=float)
