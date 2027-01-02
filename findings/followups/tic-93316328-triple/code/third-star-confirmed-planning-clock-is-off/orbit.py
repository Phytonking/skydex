"""Size, angle and period of the delay with a free slow drift; survey offsets; forecast and a look-back test of it."""
import numpy as np,pandas as pd
from scipy.optimize import least_squares
from wave import *
G=pd.read_csv('c_chunks.csv');T=pd.read_csv('c_tess.csv');J=1.6;CC=.10041/1440*86400 and 499.00478
def design(D,P,e,tp,deg):return np.hstack([base(D,deg),np.array(kep(D.t.to_numpy(),P,e,tp)).T])
def jitter(D):return np.where(D.s=='T',.25,J)
def solve(D,deg,e0=None,start=422.):
    y=D.y.to_numpy();w=1/np.hypot(D.e,jitter(D)).to_numpy()
    def lin(p):A=design(D,p[0],np.clip(p[1],0,.9) if e0 is None else e0,p[2],deg);c=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];return A,c
    f=lambda p:(lambda q:(y-q[0]@q[1])*w)(lin(p));b=None
    for tp in np.arange(0,1,.2)*start+1000:
        r=least_squares(f,[start,.33,tp],bounds=([start*.85,0,tp-start],[start*1.15,.9,tp+start]),x_scale=[1,.05,20]);b=r if b is None or r.cost<b.cost else b
    A,c=lin(b.x);X,Y=c[-2],c[-1]
    # delay = K (X cosw-type + Y): delay/K' = sin(w)(cosE-e)+cos(w) sqrt(1-e2) sinE
    K=np.hypot(X,Y);om=np.degrees(np.arctan2(X,Y))%360;return b,c,K,om
if __name__=='__main__':
    A=pd.concat([G,T],ignore_index=True);R=np.random.default_rng(5);e=.342
    print('finding, best draw: size 118.9 s, angle 299.1 deg, P 420.04; median P 422.20, e .342; periastron %.0f'%pd.read_csv('entry/draws0.csv').T_peri.median())
    for nm,D in(('ground',G),('both',A)):
        for deg in(3,5):
            b,c,K,om=solve(D,deg,e);s=[]
            for q in range(40):
                j=R.integers(0,len(D),len(D));bb,_,k2,o2=solve(D.iloc[j].reset_index(drop=True),deg,e,b.x[0]);tp=(bb.x[2]-b.x[2]+b.x[0]/2)%b.x[0]-b.x[0]/2;s.append((bb.x[0],k2*60,(o2-om+180)%360-180,tp))
            s=np.std(s,0);ref=1054.+np.round((2300-1054.)/b.x[0])*0;print('%s drift %d: P %.1f +- %.1f d, size %.0f +- %.0f s, angle %.0f +- %.0f deg, periastron %.0f +- %.0f, chi2 %.1f of %d'%(nm,deg,b.x[0],s[0],K*60,s[1],om,s[2],(b.x[2]-1054+b.x[0]/2)%b.x[0]-b.x[0]/2+1054,s[3],2*b.cost,len(D)))
            if nm=='both':print('   survey zero points against %s: %s min'%(np.unique(D.s)[0],dict(zip(np.unique(D.s)[1:],c[deg+1:deg+1+len(np.unique(D.s))-1].round(2)))))
    # orbit fixed to the finding's median: P, e, periastron, angle, size
    d=pd.read_csv('entry/draws0.csv');P,tp=d.P_out.median(),d.T_peri.median();w=np.radians(299.1);K=118.9/60
    lt=lambda t:K*(np.sin(w)*kep(t,P,e,tp)[0]+np.cos(w)*kep(t,P,e,tp)[1])
    for sg,nm in((1,'finding orbit'),(-1,'same, mirrored'),(0,'no wave')):
        y=(G.y-sg*lt(G.t.to_numpy())).to_numpy();B=base(G,5);ww=1/np.hypot(G.e,J).to_numpy();c=np.linalg.lstsq(B*ww[:,None],y*ww,rcond=None)[0];print('ground, nothing of the wave fitted, %s: chi2 %.1f of %d'%(nm,(((y-B@c)*ww)**2).sum(),len(G)))
    z=[];SH=np.arange(20,P-20,8)
    for sh in SH:
        y=(G.y-lt(G.t.to_numpy()+sh)).to_numpy();c=np.linalg.lstsq(B*ww[:,None],y*ww,rcond=None)[0];z.append((((y-B@c)*ww)**2).sum())
    print('same orbit at %d wrong dates: chi2 %.1f to %.1f, median %.1f'%(len(z),min(z),max(z),np.median(z)))
    z=np.array(z);print('dates that do as well as 203.4:',[int(v if v<P/2 else v-P) for v in SH[z<=203.5]],'days off; best of those more than 60 d off: %.1f'%z[(SH>60)&(SH<P-60)].min())
