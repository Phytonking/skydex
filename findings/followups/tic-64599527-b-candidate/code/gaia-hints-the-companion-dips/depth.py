"""Depth, time and length of the dip sector by sector from an aperture light curve; quiet times as control."""
from cen import *
import cen
def lc(s,rad):
    t,F,b,xy,J=load(s);yy,xx=np.mgrid[:F.shape[1],:F.shape[2]];m=np.hypot(xx-xy[0],yy-xy[1])<rad;f=F[:,m].sum(1);return t,f/np.median(f),b
def stack(t,f,t0,half=4.,deg=3,mask=None):
    dt=np.median(np.diff(t))*24;out=[];E=np.round((t-t0)/P)
    for e in np.unique(E):
        h=(t-t0-e*P)*24;m=abs(h)<half
        if m.sum()<.75*2*half/dt or (abs(h[m])<.35).sum()<max(1,.5*.7/dt):continue
        h=h[m];y=f[m];o=abs(h)>.6;k=o.copy()
        for _ in range(3):p=np.polyfit(h[k],y[k],deg);r=y/np.polyval(p,h)-1;s=1.48*np.median(abs(r[o]-np.median(r[o])));k=o&(abs(r)<4*s)
        g=(r<4*s)&(r>-8*s);out.append(np.c_[h[g],r[g],np.full(g.sum(),s),np.full(g.sum(),e)])
    return out,dt
def dep(X,dt,c=0.,T=.9):
    h=X[:,0]-c;sub=np.mean([shape(h+v,T) for v in np.linspace(-.5,.5,7)*dt],0);w=1/X[:,2]**2;v=1/(w*sub*sub).sum();return -v*(w*sub*X[:,1]).sum(),v**.5
def job3(a):
    s,rad,deg=a;t,f,b=lc(s,rad);o,dt=stack(t,f,T0,deg=deg);X=np.concatenate(o);d,e=dep(X,dt);rng=np.random.default_rng(s);hr=((t-T0+P/2)%P-P/2)*24;q=abs(hr)>.55;C=[]
    for k in range(150):
        oo,_=stack(t[q],f[q],T0+rng.uniform(.06,.94)*P,deg=deg)
        if len(oo)>=max(3,len(o)-3):z=dep(np.concatenate(oo),dt);C.append(z[0]*np.sqrt(len(oo)/len(o)))
    g=[(dep(X,dt,c,T)[0]/dep(X,dt,c,T)[1],c,T,dep(X,dt,c,T)[0]) for c in np.arange(-.6,.61,.05) for T in(.6,.9,1.2,1.6)];return s,rad,deg,len(o),d,e,np.std(C),max(g),[(int(x[0,3]),round(1e6*dep(x,dt)[0])) for x in o],X,dt
if __name__=='__main__':
    A=[(s,r,d) for s in(7,33,34,87,88,109,110,111) for r,d in((1.6,3),(2.3,3),(2.3,2),(3.2,3))]
    with Pool(9) as p:R=p.map(job3,A,1)
    for r in R:print('sector %3d aperture %.1f px trend %d dips %d depth %4.0f +- %3.0f ppm (quiet times scatter %3.0f) | best shift %+.2f h length %.1f h depth %4.0f S/N %.1f'%(*r[:4],1e6*r[4],1e6*r[5],1e6*r[6],r[7][1],r[7][2],1e6*r[7][3],r[7][0]),'| single dips',[x[1] for x in r[8]] if r[1]==2.3 and r[2]==3 else '')
    import pickle;pickle.dump([(r[0],r[9],r[10]) for r in R if r[1]==2.3 and r[2]==3],open('stack.pkl','wb'))
