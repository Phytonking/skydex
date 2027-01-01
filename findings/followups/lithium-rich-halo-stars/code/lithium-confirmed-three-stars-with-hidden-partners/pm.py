"""Did the motion of a star on the sky change between Gaia DR3 (data to May 2017) and DR4 (to January 2020)? A hidden partner does that. Lithium stars against 11,893 ordinary stars, also matched in brightness and distance."""
import csv,os,numpy as np
from tap import tap
from concurrent.futures import ThreadPoolExecutor
from scipy.spatial import cKDTree
g=[r['source_id'] for r in csv.DictReader(open('d/g1.csv'))];J=[('l',g)]+[(str(k),[r['source_id'] for r in csv.DictReader(open(f'd/b{k}.csv'))]) for k in range(4)]
def q(a):
    n,k,s=a;f=f'd/pm{n}_{k}.csv'
    if not os.path.exists(f):tap(f"SELECT source_id,parallax,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag FROM gaiadr{n}.gaia_source WHERE source_id IN ({','.join(s)})",f)
with ThreadPoolExecutor(5) as p:list(p.map(q,[(n,k,s) for n in(3,4) for k,s in J]))
def rd(n,k):return {r['source_id']:r for r in csv.DictReader(open(f'd/pm{n}_{k}.csv')) if r['pmra']}
def row(a,b):
    d=[float(b[k])-float(a[k]) for k in('pmra','pmdec')];e=[float(a[k+'_error']) for k in('pmra','pmdec')];return [np.hypot(d[0]/e[0],d[1]/e[1]),float(a['phot_g_mean_mag']),float(a['parallax']),*d]
X={}
for k,s in J:
    A,B=rd(3,k),rd(4,k)
    for i in s:
        if i in A and i in B:X[i]=row(A[i],B[i])
L=[i for i in g if i in X];O=np.array([X[i] for k,s in J[1:] for i in s if i in X]);Z=np.array([X[i] for i in L]);print('ordinary',len(O),'lithium',len(Z),'| middle change %.2f and %.2f errors'%(np.median(O[:,0]),np.median(Z[:,0])))
t=cKDTree(np.c_[O[:,1]/.3,O[:,2]/.15]);_,N=t.query(np.c_[Z[:,1]/.3,Z[:,2]/.15],100);rng=np.random.default_rng(0);dr=np.array([O[N[np.arange(len(Z)),rng.integers(0,100,len(Z))],0] for _ in range(40000)])
for c in(4,5,6,7,8):print(f'changed by more than {c} errors: lithium {(Z[:,0]>c).sum()} of {len(Z)}, ordinary {100*(O[:,0]>c).mean():.2f}%, matched {100*(O[N,0]>c).mean():.2f}%, chance of as many {((dr>c).sum(1)>=(Z[:,0]>c).sum()).mean():.4f}')
for j in np.argsort(-Z[:,0])[:6]:print('  ',L[j],'%.1f errors, change %.2f %.2f mas a year, G %.1f'%(Z[j,0],Z[j,3],Z[j,4],Z[j,1]))
