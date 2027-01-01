"""Kepler light of KIC 7124026: strength of the dip, blind search, and its shape. Every dip has its own curved baseline, fitted together with the dip."""
import glob,sys,csv,numpy as np
from astropy.io import fits
P0,T0=15.74540,2455687.085-2454833;BAD=1|2|4|8|16|64|128|256|32768
def load(col='PDCSAP_FLUX'):
    T=[];Y=[];Q=[]
    for f in sorted(glob.glob('d/*llc.fits')):
        h=fits.open(f);d=h[1].data;t=np.array(d['TIME'],float);y=np.array(d[col],float);k=np.isfinite(t)&np.isfinite(y)&((np.array(d['SAP_QUALITY'])&BAD)==0);t,y=t[k],y[k];y=y/np.median(y)
        b=np.array([np.median(y[max(0,i-3):i+4]) for i in range(len(y))]);s=1.4826*np.median(abs(y-b));k=(y-b)<4*s;T.append(t[k]);Y.append(1e6*(y[k]-1));Q.append(np.full(k.sum(),h[0].header['QUARTER']))
    return np.concatenate(T),np.concatenate(Y),np.concatenate(Q)
RR=np.linspace(0,1,40)**.6;MID=(RR[1:]+RR[:-1])/2;mu=np.sqrt(1-MID**2)
def tr(x,T14,b,k=.0125):   # shape of a small dark disc crossing a limb-darkened star, half-hour exposures, depth 1 in the middle if b=0
    o=0
    for d in np.linspace(-.4,.4,5)*.0204:
        u=np.hypot(2*np.sqrt((1+k)**2-b*b)*(x+d)/T14,b);m=np.sqrt(np.clip(1-np.minimum(u,1)**2,0,1));I=1-.36*(1-m)-.27*(1-m)**2;fr=np.clip((1+k-u)/(2*k),0,1);o=o+I*fr/5
    return o
def windows(t,y,P=P0,T=T0,w=1.5,off=0.,deg=2,need=.7):
    W=[]
    for n in range(int((t[0]-T)/P)-1,int((t[-1]-T)/P)+2):
        c=T+n*P+off;k=abs(t-c)<w;x=t[k]-c
        if k.sum()<need*2*w*48.9 or (abs(x)<.28).sum()<.8*.56*48.9 or min((x<-.4).sum(),(x>.4).sum())<20 or np.diff(x).max()>.4:continue
        B=np.vander(x/w,deg+1);q=np.linalg.qr(B)[0];v=y[k];W.append((n,x,v-q@(q.T@v),q,v))
    return W
def amp(W,T14=13.4/24,b=.3,each=False,dt=0):
    N=D=0;A=[]
    for n,x,r,q,_ in W:m=-tr(x-dt,T14,b);m=m-q@(q.T@m);N+=m@r;D+=m@m;A.append(m@r/(m@m))
    return np.array(A) if each else N/D
if __name__=='__main__':
    for col in('PDCSAP_FLUX','SAP_FLUX'):
        t,y,Q=load(col);print(col)
        for w,deg in((1.1,2),(1.5,2),(2.,3)):
            W=windows(t,y,w=w,deg=deg);a=amp(W);z=np.array([amp(windows(t,y,w=w,deg=deg,off=o)) for o in np.linspace(1,P0-1,150)]);e=amp(W,each=True);n=np.array([x[0] for x in W]);s=1.4826*np.median(abs(z-np.median(z)));print(f'  window {w} d, curve {deg}: {len(W)} dips, depth {a:.0f} ppm, other starts scatter {s:.1f} (largest dip {z.max():.0f}, largest bump {z.min():.0f}) -> {(a-np.median(z))/s:.1f} sigma; median dip {np.median(e):.0f}; odd {np.median(e[n%2==1]):.0f} even {np.median(e[n%2==0]):.0f}; half way {z[75]:.0f}')
