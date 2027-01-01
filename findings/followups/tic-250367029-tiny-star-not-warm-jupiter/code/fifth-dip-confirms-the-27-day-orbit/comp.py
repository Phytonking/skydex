"""Control for the step at the start of sector 102: the same light curve for other stars of the field"""
import csv,glob,sys,numpy as np,subprocess,lc as L
from concurrent.futures import ThreadPoolExecutor
import os
S=[r for r in csv.DictReader(open('comp.csv'))]
def get(i):
    r=S[i]; o=f'd/c_{i}'; os.makedirs(o,exist_ok=True)
    if not glob.glob(o+'/*.fits'): subprocess.run(['curl','-sL','-m','100',f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={r['ra']}&dec={r['dec']}&y=15&x=15&sector=102",'-o',o+'.zip']); subprocess.run(['python3','-m','zipfile','-e',o+'.zip',o])
with ThreadPoolExecutor(5) as p: list(p.map(get,range(len(S))))
def step(t,y,q):
    a=(t>4127.05)&(t<4127.37)&(q==0); b=(t>4127.42)&(t<4127.74)&(q==0); return 100*(y[a].mean()/y[b].mean()-1)
z=np.load('d/lc_102.npz'); print('our star: light before 4127.37 against after 4127.42: '+' '.join('%s %.3f%%'%(a,step(z['t'],z[a],z['q'])) for a in L.AP)); o=[]
for i,r in enumerate(S):
    f=glob.glob(f'd/c_{i}/*.fits')
    if not f: print(i,'no data'); continue
    L.RA,L.DE=float(r['ra']),float(r['dec']); import re
    os.makedirs(f'd/tc_w_900{i}',exist_ok=True); g=f'd/tc_w_900{i}/x.fits'; os.path.exists(g) or os.link(f[0],g); D=L.load(g); l,sk=L.light(D); v=[step(D['t'],l[a],D['q']) for a in L.AP]; o.append(v); print('star %s G %.2f: '%(r['source_id'],float(r['phot_g_mean_mag']))+' '.join('%.3f%%'%x for x in v))
o=np.array(o); print('middle and spread of the other stars (%):',np.round(np.median(o,0),3),np.round(1.4826*np.median(np.abs(o-np.median(o,0)),0),3))
def jump(t,y,q,c=4127.395): a=(t>c-.125)&(t<c-.02)&(q==0); b=(t>c+.02)&(t<c+.125)&(q==0); return 100*(y[a].mean()/y[b].mean()-1)
print('sharp step at 4127.395 (2.5 hours each side): our star',' '.join('%.3f%%'%jump(z['t'],z[a],z['q']) for a in L.AP)); J=[]
for i in range(len(S)):
    g=f'd/tc_w_900{i}/x.fits'
    if os.path.exists(g): L.RA,L.DE=float(S[i]['ra']),float(S[i]['dec']); D=L.load(g); l,sk=L.light(D); J.append([jump(D['t'],l[a],D['q']) for a in L.AP])
J=np.array(J); print('   other stars, middle',np.round(np.median(J,0),3),'spread',np.round(J.std(0,ddof=1),3),'each (mid):',np.round(J[:,1],2)); k=z['q']==0; r=np.random.default_rng(1); T=[c for c in r.uniform(z['t'][0]+.15,z['t'][-1]-.15,400) if abs(c-4127.395)>.3]; x=[jump(z['t'],z['mid'],z['q'],c) for c in T]; x=np.array([v for v in x if np.isfinite(v)]); print('   our star at %d other times of the sector: spread %.3f%%, biggest drop %.3f%%'%(len(x),x.std(),x.min()))
