"""The full fit again with Gaia's eclipse points given 1% errors instead of 0.4%, and with each light source left out"""
import numpy as np,orbit as O
from multiprocessing import Pool
from orbit import LG
LG['Gaia G 1%']=None
t,f,s,q,x=LG['Gaia G']; WIDE=(t,f,.01,q,x); del LG['Gaia G 1%']
PG=[2100,2200,2300,2400,2500,2600,2700,3000,3600,4050,5000]
def job(a):
    P,use,wide=a; LG['Gaia G']=WIDE if wide else (t,f,.004,q,x); return O.fit(float(P),use)[0]
if __name__=='__main__':
    print('Gaia points within 0.11 d of an eclipse:',len(t),'; within 0.07 d:',(abs(x)<.07).sum())
    S=[('all, Gaia light at 1%',('ZTF g','ZTF r','Gaia G'),1),('TESS + Gaia light, no ZTF',('Gaia G',),0),('TESS + ZTF r + Gaia light',('ZTF r','Gaia G'),0)]
    with Pool(9) as p: r=np.array(p.map(job,[(P,u,w) for n,u,w in S for P in PG],chunksize=1)).reshape(len(S),-1)
    for (n,_,_),c in zip(S,r): print(n,': chi2 above best:',', '.join('%d d %.0f'%(a,b) for a,b in zip(PG,c-c.min())))
