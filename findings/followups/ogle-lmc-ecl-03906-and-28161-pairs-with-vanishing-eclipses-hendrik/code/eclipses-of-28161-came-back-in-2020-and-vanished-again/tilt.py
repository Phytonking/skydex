"""Pair 2 of 28161: two round stars on a stretched orbit; tilt cos i = c0 + c1 cos(2 pi (t-tm)/Pn); long axis turns steadily. Fits OGLE (pair 1 taken out), Gaia and TESS light together.
python3 tilt.py : all starts, saves d/tilt.npy"""
import sys,csv,numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
import two
def overlap(d,a,b):
    d=np.maximum(d,1e-9); lo=min(a,b); o=np.where(d<=abs(a-b),np.pi*lo**2,0.); k=(d<a+b)&(d>abs(a-b)); D=d[k]; x=np.arccos(np.clip((D*D+a*a-b*b)/(2*D*a),-1,1)); y=np.arccos(np.clip((D*D+b*b-a*a)/(2*D*b),-1,1)); o[k]=a*a*x+b*b*y-.5*np.sqrt(np.maximum((-D+a+b)*(D+a-b)*(D-a+b)*(D+a+b),0)); return o
P1,P2=two.S['28161']['P']; a,_=two.shapes('28161'); t,y,_e=two.ogle('28161'); r=-100*(1-10**(-.4*(y-two.at(a,t,P1)))); r-=np.median(r); D=np.load('d/lc28.npz')
g=[]
for q in csv.DictReader(open('d/EP_28161.csv')):
    try: g.append((float(q['g_obs_time'])-1802.5+7000,float(q['g_mag'])))
    except ValueError: pass
g=np.array([x for x in g if np.isfinite(x[1])]).T; gr=-100*(1-10**(-.4*(g[1]-np.median(g[1])-two.at(a,g[0],P1)))); gr-=np.median(gr); mad=lambda v:1.4826*np.median(np.abs(v-np.median(v)))
T=np.r_[t,g[0],D['t']]; R=np.r_[r,gr,D['y']-D['m']]; E=np.r_[np.full(len(t),mad(r)),np.full(len(g[0]),mad(gr)),D['e']]; SRC=np.r_[np.zeros(len(t)),np.ones(len(g[0])),2+D['s']].astype(int)
ph=((T-6000)/P2)%1; k=((ph>.17)&(ph<.47))|((ph>.72)&(ph<.99)); T,R,E,SRC=T[k],R[k],E[k],SRC[k]; X=(T-8000)/365.25; US,IS=np.unique(SRC,return_inverse=True); IS=IS*2+(ph[k]>.6)
NM=['lam0','P','r1','r2','J','f2','e','w0','wd','c0','c1','Pn','tm']
def cosi(p,x): return p[9]+p[10]*np.cos(2*np.pi*(x-p[12])/p[11])
def model(p,x):
    lam=p[0]+2*np.pi*x*365.25/p[1]; e=p[6]; w=p[7]+p[8]*x; M=lam-w; A=M+e*np.sin(M)
    for _ in range(4): A=A-(A-e*np.sin(A)-M)/(1-e*np.cos(A))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(A/2),np.sqrt(1-e)*np.cos(A/2)); s=np.sin(nu+w); d=(1-e*np.cos(A))*np.sqrt(np.maximum(1-s*s*(1-cosi(p,x)**2),0)); O=overlap(d,p[2],p[3])/np.pi; J=p[4]
    return -100*p[5]*np.where(s>0,O/p[2]**2/(1+J),J*O/p[3]**2/(1+J))
def res(p):
    z=R-model(p,X); w=1/(E**2*(1+(z/E/3)**2)); off=np.bincount(IS,z*w)/np.maximum(np.bincount(IS,w),1e-9); return (z-off[IS])/E
LO=np.array([-20,P2-.002,.03,.03,.05,.1,0,-20,-6,-1.2,-1.2,3,-30]); HI=np.array([20,P2+.002,.35,.35,3,1.,.6,20,6,1.2,1.2,80,30]); XS=np.array([.03,2e-5,.02,.02,.2,.05,.03,.4,.1,.05,.05,.5,.5])
def start(seed):
    q=np.random.default_rng(seed); w0=q.uniform(-np.pi,np.pi); Pn=q.choice([9.5,19,28,q.uniform(5,60)]); lam0=2*np.pi*(-(8000-6000)/P2*-1-.30)+np.pi/2; lam0=(lam0+np.pi)%(2*np.pi)-np.pi
    c1=q.uniform(.15,.9); c0=q.choice([0,c1,-c1])+q.normal(0,.05); return np.clip(np.array([lam0+q.normal(0,.1),P2+q.normal(0,1e-4),q.uniform(.08,.2),q.uniform(.08,.2),q.uniform(.5,1),.5,q.uniform(.02,.25),w0,q.uniform(-1,1),c0,c1,Pn,q.uniform(-9,2)]),LO+1e-6,HI-1e-6)
def fit(p,n=60):
    try: f=least_squares(res,p,bounds=(LO,HI),x_scale=XS,loss='cauchy',f_scale=3,max_nfev=n); return 2*f.cost,f.x
    except Exception: return 9e9,p
def one(seed): return fit(start(seed))
if __name__=='__main__':
    n0=int(sys.argv[1]) if len(sys.argv)>1 else 180
    with Pool(9) as p: Z=sorted(p.map(one,range(n0),chunksize=1),key=lambda z:z[0])
    np.save('d/tilt.npy',np.array([np.r_[c,q] for c,q in Z[:60]])); print('points',len(T),'no eclipses: %.0f'%(2*.5*9*np.log1p((res(np.r_[0,P2,.03,.03,1,1e-9,0,0,0,1,0,9,0])/3)**2).sum()))
    for c,q in Z[:14]: print('%.1f'%c,' '.join('%s=%.4g'%(n,v) for n,v in zip(NM,q)))
