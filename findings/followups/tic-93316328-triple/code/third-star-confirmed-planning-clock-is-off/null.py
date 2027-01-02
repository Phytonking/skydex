"""Invented data: how often does the trial-period search find a wave this strong where there is none, and does it tell 200 and 132 d from 422 d?"""
import multiprocessing as mp,numpy as np,pandas as pd
from wave import *
import wave as W
G=pd.read_csv('c_chunks.csv');J=1.6;S=PS[(PS>90)&(PS<1100)][::2];ES=[0,.33]
y0=G.y.to_numpy();B=base(G,5);w=1/np.hypot(G.e,J).to_numpy()
def one(a):
    kind,seed=a;R=np.random.default_rng(seed);b,_=best(G,y0,419.3,5,J,[.33]);X=np.hstack([B,np.array(kep(G.t.to_numpy(),419.3,.33,b[2])).T]);c=np.linalg.lstsq(X*w[:,None],y0*w,rcond=None)[0];dr=B@c[:B.shape[1]];r=(y0-X@c)*w;r=r[R.permutation(len(r))]/w;y=dr+r
    if kind:
        P={1:422.,2:200.2,3:131.6}[kind];k=kep(G.t.to_numpy(),P,{1:.33,2:.48,3:.27}[kind],1000+R.uniform(0,P));o=R.uniform(0,2*np.pi);y=y+1.95*(np.sin(o)*k[0]+np.cos(o)*k[1])
    else:y=dr+((y0-dr)*w)[R.permutation(len(w))]/w
    z=[];c0=0
    for P in S:q,c0=best(G,y,P,5,J,ES);z.append(q[0])
    z=np.array(z);return kind,S[z.argmin()],c0-z.min()
if __name__=='__main__':
    with mp.Pool(8) as po:r=po.map(one,[(k,1000*k+i) for k,n in((0,160),(1,40),(2,40),(3,40)) for i in range(n)],chunksize=2)
    r=pd.DataFrame(r,columns=['kind','P','gain']);z=[best(G,y0,P,5,J,ES) for P in S];print('real data on this grid: gain %.1f at %.0f d'%(z[0][1]-min(q[0][0] for q in z),S[np.argmin([q[0][0] for q in z])]))
    for k,nm in enumerate(('no wave','planted 422 d','planted 200.2 d','planted 131.6 d')):
        q=r[r.kind==k];print('%s, %d sets: gain median %.1f max %.1f min %.1f; found within 5%% of 422: %d, 200: %d, 132: %d'%(nm,len(q),q.gain.median(),q.gain.max(),q.gain.min(),*[(abs(q.P/p-1)<.05).sum() for p in(422,200.2,131.6)]))
