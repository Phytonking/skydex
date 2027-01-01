"""Blind period search with two stars of free strength and free swings (round and mildly stretched orbits), 0.25 to 300 d; the same with shuffled dates."""
from fit import *
VG=np.arange(-240,241,6.);NV=len(VG)
T1=tpl('F9',15);G0=-24.
B=[];H=[]
for j,(lw,W,Q,q) in enumerate(D):
    U=np.array([np.interp(lw-(v+G0+10.5*wv[j])/C,*T1)*W for v in VG]).T;U-=Q@(Q.T@U);B.append(U.T@q);H.append(U.T@U)
B=np.array(B);H=np.array(H);J=np.arange(len(D));c00=sum(d[3]@d[3] for d in D)
def gain(VA,VB):
    a=np.clip(np.rint((VA+240)/6).astype(int),0,NV-1);b=np.clip(np.rint((VB+240)/6).astype(int),0,NV-1)
    p,q=B[J,a].sum(-1),B[J,b].sum(-1);aa,bb,ab=H[J,a,a].sum(-1),H[J,b,b].sum(-1),H[J,a,b].sum(-1);d=aa*bb-ab**2+1e-3*aa*bb
    x=(p*bb-q*ab)/d;y=(q*aa-p*ab)/d;g=x*p+y*q;return np.where((x>0)&(y>0),g,np.maximum(p**2/aa,q**2/bb))
RT=np.array([(a,b) for a in(.3,.5,.7,.9) for b in(.5,.7,1.,1.4)])
OFF=np.linspace(0,1,16,endpoint=False)
def job(a):
    f0,f1,seed=a;tt=t-t.mean()
    if seed:tt=np.random.default_rng(seed).permutation(tt)
    best=(0,)
    for f in np.arange(f0,f1,.17/np.ptp(t)):
        top=213*(2.6*f)**(1/3)/2
        s=np.sin(2*np.pi*(f*tt[None]+OFF[:,None]))
        KA=top*RT[:,0];KB=KA*RT[:,1];VA=(KA[:,None,None]*s[None]).reshape(-1,len(tt));VB=-(KB[:,None,None]*s[None]).reshape(-1,len(tt));g=gain(VA,VB);i=g.argmax()
        if g[i]>best[0]:best=(g[i],1/f,KA[i//16],KB[i//16])
    return best
if __name__=='__main__':
    g0=gain(np.zeros((1,len(D))),np.zeros((1,len(D))))[0];print('one still star',c00-g0)
    E=np.linspace(1/300,4.,73);NS=8
    with Pool(9) as p:R=p.map(job,[(a,b,s) for s in range(NS) for a,b in zip(E[:-1],E[1:])],chunksize=4)
    for s in range(NS):print('real' if s==0 else 'shuffled',[tuple(np.round([ (x[0]-g0)/.7495,*x[1:]],3).tolist()) for x in sorted(R[s*72:s*72+72])[::-1][:4]])
