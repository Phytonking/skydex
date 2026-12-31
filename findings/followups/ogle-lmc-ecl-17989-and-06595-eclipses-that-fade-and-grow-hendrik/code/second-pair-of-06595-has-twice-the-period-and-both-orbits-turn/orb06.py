"""06595 pair 2 at about 5.2994 d: two round stars on a stretched orbit; tilt cos i = c0 + c1 cos(2 pi (x-tm)/Pn), long axis turns steadily. Fitted to OGLE and Gaia with pair 1 taken out. TESS and MACHO are not used.
python3 orb06.py SEED0 N : N random starts, saved to d/o_SEED0.npy"""
import sys,numpy as np,trk as K
from scipy.optimize import least_squares
from multiprocessing import Pool
def overlap(d,a,b):
    d=np.maximum(d,1e-9); lo=min(a,b); o=np.where(d<=abs(a-b),np.pi*lo**2,0.); k=(d<a+b)&(d>abs(a-b)); D=d[k]; x=np.arccos(np.clip((D*D+a*a-b*b)/(2*D*a),-1,1)); y=np.arccos(np.clip((D*D+b*b-a*a)/(2*D*b),-1,1)); o[k]=a*a*x+b*b*y-.5*np.sqrt(np.maximum((-D+a+b)*(D+a-b)*(D-a+b)*(D+a+b),0)); return o
P0=K.P; t,r=K.t,K.r; yo=K.yr; sr=np.digitize(yo,[2009.7,2022.9]); r=r-np.array([np.median(r[sr==j]) for j in range(3)])[sr]; so=np.array([K.mad(r[sr==j]) for j in range(3)])[sr]
gt,gf=K.gaia(); g=K.off1(gt,gf); g-=np.median(g); T=np.r_[t,gt]; R=np.r_[r,g]; E=np.r_[so,np.full(len(g),K.mad(g))]; IS=np.r_[sr,np.full(len(g),3)]; X=(T-9000)/365.25; yr=lambda x:1995.8+9000/365.25+x
NM=['lam0','P','r1','r2','J','f2','e','w0','wd','c0','c1','Pn','tm']
def cosi(p,x): return p[9]+p[10]*np.cos(2*np.pi*(x-p[12])/p[11])
def model(p,x):
    lam=p[0]+2*np.pi*x*365.25/p[1]; e=p[6]; w=p[7]+p[8]*x; M=lam-w; A=M+e*np.sin(M)
    for _ in range(4): A=A-(A-e*np.sin(A)-M)/(1-e*np.cos(A))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(A/2),np.sqrt(1-e)*np.cos(A/2)); s=np.sin(nu+w); d=(1-e*np.cos(A))*np.sqrt(np.maximum(1-s*s*(1-cosi(p,x)**2),0)); O=overlap(d,p[2],p[3])/np.pi; J=p[4]
    return -100*p[5]*np.where(s>0,O/p[2]**2/(1+J),J*O/p[3]**2/(1+J))
def res(p):
    z=R-model(p,X); w=1/(E**2*(1+(z/E/3)**2)); off=np.bincount(IS,z*w)/np.maximum(np.bincount(IS,w),1e-9); return (z-off[IS])/E
LO=np.array([-20,P0-.004,.04,.04,.3,.1,0,-20,-3,-1.2,-1.2,3,-60]); HI=np.array([20,P0+.004,.3,.3,3,.8,.6,20,3,1.2,1.2,150,60]); XS=np.array([.03,4e-5,.02,.02,.2,.05,.03,.4,.05,.05,.05,1,1])
def start(seed):
    q=np.random.default_rng(seed); Pn=np.exp(q.uniform(np.log(15),np.log(120))); c1=q.uniform(.15,.9); c0=q.choice([0,c1,-c1])+q.normal(0,.05); lam0=np.pi/2-2*np.pi*(.41+q.choice([0,.5])-(9000-6000)/P0%1)
    lam0=(lam0+np.pi)%(2*np.pi)-np.pi
    return np.clip(np.array([lam0+q.normal(0,.1),P0+q.normal(0,2e-4),q.uniform(.08,.17),q.uniform(.08,.17),1,.45,q.uniform(.04,.3),q.uniform(-np.pi,np.pi),q.choice([-1,1])*q.uniform(.03,.6),c0,c1,Pn,q.uniform(-10,15)]),LO+1e-6,HI-1e-6)
def fit(p,n=60):
    try: f=least_squares(res,p,bounds=(LO,HI),x_scale=XS,loss='cauchy',f_scale=3,max_nfev=n); return 2*f.cost,f.x
    except Exception: return 9e9,p
def one(s): return fit(start(s))
if __name__=='__main__':
    a,n=int(sys.argv[1]),int(sys.argv[2])
    with Pool(9) as p: Z=sorted(p.map(one,range(a,a+n),chunksize=1),key=lambda z:z[0])
    np.save(f'd/o_{a}.npy',np.array([np.r_[c,q] for c,q in Z])); z0=res(np.r_[0,P0,.04,.04,1,1e-9,0,0,0,1.2,0,9,0]); print('points',len(T),'no eclipses %.0f'%(9*np.log1p((z0/3)**2).sum()))
    for c,q in Z[:12]: print('%.1f'%c,' '.join('%s=%.4g'%v for v in zip(NM,q)))
