"""My own twins: 20 DESI stars for each lithium-rich star, nearest in temperature, gravity, iron, alpha elements, signal; fast stars get fast twins. Nobody looks at sodium here."""
import csv,numpy as np
from scipy.spatial import cKDTree
S={r['gaia_dr3']:r for r in csv.DictReader(open('entry/stars.csv'))};old={r['gaia_dr3'] for r in csv.DictReader(open('entry/sodium.csv'))}
K=('teff','logg','feh','alphafe','sn_r','sn_b','vrad','glat')
def num(r):return [float(r[k] or 'nan') for k in K]
L=[r for r in csv.DictReader(open('d/li.csv'))];best={}
for r in L:
    i=r['source_id']
    if S[i]['survey']!='DESI':continue
    if i not in best or float(r['sn_r'] or 0)>float(best[i]['sn_r'] or 0):best[i]=r
P=[r for r in csv.DictReader(open('d/pool.csv')) if r['source_id'] not in S and r['rr_spectype']=='STAR'];seen=set();Q=[]
for r in P:
    if r['targetid'] not in seen:seen.add(r['targetid']);Q.append(r)
P=Q;A=np.array([num(r) for r in P]);sc=lambda A:np.c_[A[:,0]/100,A[:,1]/.3,A[:,2]/.12,A[:,3]/.15,np.log(A[:,4])/.3,np.minimum(abs(A[:,7]),60)/20]
X=sc(A);ok=np.isfinite(X).all(1);used=set();o=[]
for i,r in best.items():
    a=np.array([num(r)]);f=abs(a[0,6])>120;C=np.flatnonzero(ok&((abs(A[:,6])>120)==f));d,n=cKDTree(X[C]).query(sc(a)[0],200);t=[(c,x) for c,x in zip(C[n],d) if c not in used][:20];used|={c for c,_ in t}
    o.append([i,i,r['targetid'],*[round(x,3) for x in a[0]],0])
    for c,x in t:o.append([i,P[c]['source_id'],P[c]['targetid'],*[round(x_,3) for x_ in A[c]],round(x,2)])
w=csv.writer(open('pick.csv','w'));w.writerow(['li_star','gaia','targetid',*K,'distance']);w.writerows(o);print('lithium stars',len(best),'stars',len(o),'pool',len(P),'fast',sum(abs(float(r['vrad']))>120 for r in best.values()),'missing',[i for i in S if i not in best])
