# does TYC 4226-807-1 give more far-ultraviolet light than like stars in the same part of the sky?
import sys,subprocess,math,numpy as np; sys.path[:0]=['lib']; from aip_tap import aq; from concurrent.futures import ThreadPoolExecutor as T
C=[(276.42+x/math.cos(math.radians(66.53+y)),66.53+y) for x in(-2,0,2) for y in(-2,0,2)]
def g(c): 
    x=subprocess.run(['curl','-s','-m','45','-A','gaia-hunt','-G','http://vizier.idia.ac.za/viz-bin/asu-tsv','--data-urlencode',f'-c={c[0]:.5f} {c[1]:+.5f}','-d','-source=II/335/galex_ais&-c.rs=3600&-out=RAJ2000&-out=DEJ2000&-out=FUVmag&-out=NUVmag&-out.max=20000'],capture_output=True,text=True).stdout
    o=[]
    for l in x.split('\n'):
        a=l.split('\t')
        try: o.append((float(a[0]),float(a[1]),float(a[2]) if a[2].strip() else 99.,float(a[3]) if a[3].strip() else 99.))
        except Exception: pass
    return o
def s(c): return [dict(r) for r in aq(f"select ra,dec,phot_g_mean_mag,bp_rp,parallax from gaiadr4.gaia_source where ra between {c[0]-2.5} and {c[0]+2.5} and dec between {c[1]-1} and {c[1]+1} and phot_g_mean_mag<12.3 and bp_rp between 0.54 and 0.68")]
with T(5) as p: G=p.map(g,C); S=p.map(s,C); G=sorted({q for c in G for q in c}); S=[x for c in S for x in c]
G=np.array(G); print('GALEX',len(G),'with FUV',(G[:,2]<90).sum(),'Gaia',len(S)); o=set()
for x in S:
    r,d=float(x['ra']),float(x['dec']); k=np.hypot((G[:,0]-r)*math.cos(math.radians(d)),G[:,1]-d)*3600; j=k.argmin()
    if k[j]<3: o.add((round(float(x['bp_rp']),3),round(G[j,2]-G[j,3],2) if G[j,2]<90 else 99,round(G[j,2]-float(x['phot_g_mean_mag']),2) if G[j,2]<90 else 99,round(float(x['phot_g_mean_mag']),2)))
o=sorted(o); n=[q for q in o if .58<=q[0]<=.64]; print('like stars',len(n),'without FUV',sum(q[2]>90 for q in n)); print('colour, FUV-NUV, FUV-G, G'); [print(q) for q in n if q[2]<90]
