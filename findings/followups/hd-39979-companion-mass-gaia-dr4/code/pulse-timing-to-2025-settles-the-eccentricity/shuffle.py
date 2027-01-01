"""Blind period search in the delays (no period put in), real and with the half sectors in random order; and the chart data."""
import numpy as np,joint as J
from joint import *
from multiprocessing import Pool
z=np.load('sol.npz');JT[:]=z['JT'];b=z['b'];a=z['a'];it=np.arange(len(tt));PS=1/np.linspace(1/1300,1/40,900);x=tt*365.25
W=1/np.hypot(ED,JT[:,None])
def search(s):
    o=np.random.default_rng(s).permutation(len(it)) if s else it;X=x[o];N=0;G=np.zeros(len(PS));
    for i,P in enumerate(PS):
        u=2*np.pi*X/P;h=np.array([np.cos(u),np.sin(u),np.cos(2*u),np.sin(2*u)]).T;M=np.zeros((4,4));g=np.zeros(4)
        for k in range(len(K)):
            w=W[k][:,None];B=np.c_[np.ones(len(X)),X/1000]*w;Q=np.linalg.qr(B)[0];H=h*w;H=H-Q@(Q.T@H);y=(DEL[k]-SL[k])*W[k];y=y-Q@(Q.T@y);M+=H.T@H;g+=H.T@y
        G[i]=g@np.linalg.solve(M,g)
    i=int(np.argmax(G));return G[i],PS[i]
# delays without straight line, so that shuffling does not mix the slope in
SL=np.array([np.polyval(np.polyfit(x,DEL[k],1,w=W[k]),x) for k in range(len(K))])
if __name__=='__main__':
    with Pool(9) as p:R=p.map(search,range(0,181),chunksize=5)
    print('real: gain %.0f at %.1f d'%R[0],'| shuffled 180 times: best %.0f, median %.0f'%(max(r[0] for r in R[1:]),np.median([r[0] for r in R[1:]])))
    # mean delay of all pulsations in each half sector, each with its own zero point and slope around the joint orbit
    m=tau(b,tt);Y=[];
    for k in range(len(K)):A=np.c_[np.ones(len(tt)),tt];c=np.linalg.lstsq(A*W[k][:,None],(DEL[k]-m)*W[k],rcond=None)[0];Y.append(DEL[k]-A@c)
    w=W**2;y=(np.array(Y)*w).sum(0)/w.sum(0);P=np.exp(b[0]);ph=((tt-b[2])/P)%1;h=np.linspace(0,1,121);e=w.sum(0)**-.5;print('error per point %.1f s, scatter around joint orbit %.1f s'%(np.median(e),(y-m).std()))
    q=best('ta',it,np.arange(len(d['y'])),float(z['JA']),[np.r_[b[:1],.415,b[2:]]],fix={1:.415});print('joint with e 0.415: chi2 +%.1f'%(q[0]-fit('ta',it,np.arange(len(d['y'])),float(z['JA']),b)[0]))
    for n,X_,Y_ in(('pts',ph,y),('joint',h,tau(b,b[2]+h*P)),):np.savetxt(f'c_{n}.csv',np.c_[X_,Y_],delimiter=',',header='turn,delay',comments='',fmt='%.3f')
