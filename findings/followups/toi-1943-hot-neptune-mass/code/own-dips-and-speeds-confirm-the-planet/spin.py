"""Is the 9.8-day beat in calcium and H alpha more than chance? Values shuffled over the nights (spectra of one night stay together)"""
import csv,numpy as np,rv as V
from multiprocessing import Pool
C=list(csv.DictReader(open('ca.csv'))); t=V.t; f=np.arange(1/60,.6,1/1500); E=np.full(len(t),.5); B=[np.c_[V.one,V.sn(1/x),V.cs(1/x)] for x in f]; night=np.unique(np.floor(t),return_inverse=True)[1]
def best(u): g=V.fit(u,E,V.one[:,None])[0]; a=np.array([V.fit(u,E,b)[0]-g for b in B]); return a.max(),1/f[a.argmax()]
def nights(x): u=np.array([x[night==i].mean() for i in range(night.max()+1)]); return u
def job(a): n,s=a; x=np.array([float(r[n]) for r in C]); m=nights(x); d=x-m[night]; r=np.random.default_rng(s); y=(r.permutation(m) if s else m)[night]+d; return best((y-np.median(y))/y.std()*5)
if __name__=='__main__':
    with Pool(9) as p:
        for n in ('S','Ha'): g=job((n,0)); q=np.array(p.map(job,[(n,s) for s in range(1,301)],chunksize=5)); print(n,'best beat %.2f d, gain %.1f; shuffled nights as strong: %d of 300'%(g[1],g[0],(q[:,0]>=g[0]).sum()))
