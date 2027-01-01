"""Is the companion two stars circling each other? Pulsating star held to the pulse orbit; centre of the pair moves with K2; the two stars swing +-Ki with period Pi (round orbit). All trial orbits share one big precomputed matrix."""
from second import *
VG=np.arange(-240,241,6.)
def build(K1,K2,g2,n='G2',b=12,D=None,t=None):
    if D is None:O=load();D=prep(O);t=np.array([o[0] for o in O])
    F=Fit(D,t,K1);T=tpl(n,b);J=len(D);NV=len(VG);r=np.zeros(J*NV);U=np.zeros((J,NV,NV));CC=np.zeros((NG,J*NV))
    for j,(X,Q,W,q,lw) in enumerate(F.P):
        u=np.array([np.interp(lw-(v-K2*F.w[j]+g2+GAM)/C,*T)*W for v in VG]).T;u=u-Q@(Q.T@u);CC[:,j*NV:j*NV+NV]=X.T@u;U[j]=u.T@u;r[j*NV:j*NV+NV]=u.T@q
    h=cho_solve(F.L,CC);r=r-h.T@F.b;H=-CC.T@h
    for j in range(J):H[j*NV:j*NV+NV,j*NV:j*NV+NV]+=U[j]
    return t,r/SC,H/SC,F.c0/SC
def gain(r,H,V):
    """V: (trials, spectra) speed of star a; star b has -V. gain of an equal pair"""
    J=V.shape[1];NV=len(VG);off=np.arange(J)*NV;a=np.clip(np.rint((V-VG[0])/6).astype(int),0,NV-1);b=np.clip(np.rint((-V-VG[0])/6).astype(int),0,NV-1);I=np.concatenate([a+off,b+off],1);n=r[I].sum(1);d=H[I[:,:,None],I[:,None,:]].sum((1,2));return np.where(n>0,n*n/d,0),n/d
def search(a):
    f0,f1,seed=a;t,r,H,_=S;tt=t.copy()
    if seed:tt=np.random.default_rng(seed).permutation(tt)
    best=(0,);df=.1/1850
    for f in np.arange(f0,f1,df):
        ph=np.arange(0,.5,.0625);s=np.sin(2*np.pi*(f*tt[None,:]+ph[:,None]));V=np.concatenate([k*s for k in KI(f)]);g,x=gain(r,H,V);i=g.argmax()
        if g[i]>best[0]:best=(g[i],1/f,KI(f)[i//8],ph[i%8],x[i])
    return best
def KI(f):
    top=213*(f)**(1/3)*(2.)**(1/3)/2   # two stars of 1 sun each, edge-on
    return top*np.array([.35,.5,.65,.8,.95])
S=None
if __name__=='__main__':
    from multiprocessing import Pool
    S=build(33.6,28.,0.);import time;q=time.time();search((.5,.505,0));print('time',time.time()-q)
    print('no split',gain(S[1],S[2],np.zeros((1,len(S[0])))))
    E=np.geomspace(1/40,2.,37)
    with Pool(9) as p:R=p.map(search,[(a,b,s) for s in range(9) for a,b in zip(E[:-1],E[1:])],chunksize=1)
    for s in range(9):print('real' if s==0 else 'shuffled',[tuple(round(float(z),3) for z in x) for x in sorted(R[s*36:s*36+36])[::-1][:4]])
