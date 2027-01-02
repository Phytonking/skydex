"""The Theia 1040 triple in 34 Gaia DR4 single spectra: both stars have a free spectrum; they swing with K1 and K2 on the clock of the eclipses. The whole pair may shift on each date."""
import csv,glob,numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.sparse import csr_matrix
C=299792.458;P,T0=1.66770,0.60871
def load():
    V={r['transit_id']:float(r['obs_time_rv'])-1802.5 for r in csv.DictReader(open('d/EPOCH_PARAMETERS_RVS_SINGLE.csv'))};o=[]
    for f in glob.glob('d/rvs/*.csv'):
        R=[r for r in csv.DictReader(open(f)) if r['flux'] and r['flux_error']];k=R[0]['transit_id'];w,y,e=[np.array([float(r[c]) for r in R]) for c in('wavelength','flux','flux_error')];w=w*10
        m=(w>8484)&(w<8686)&np.isfinite(y)&(e>0);lw=np.log(w[m]);u=(lw-lw.mean())/np.ptp(lw);Q=np.linalg.qr(np.c_[1+0*u,u,u*u]/e[m,None])[0];q=y[m]/e[m];o.append((V[k],(lw,1/e[m],Q,q-Q@(Q.T@q))))
    o.sort(key=lambda x:x[0]);return np.array([x[0] for x in o]),[x[1] for x in o]
STEP=10.;LG=np.arange(np.log(8476.),np.log(8694.),STEP/C);NG=len(LG);DD=np.diff(np.eye(NG),2,axis=0);REG=DD.T@DD
def rows(lw,v):x=(lw-v/C-LG[0])/(LG[1]-LG[0]);i=np.clip(np.floor(x).astype(int),0,NG-2);return i,np.clip(x-i,0,1)
def design(d,v1,v2):
    """sparse matrix of both spectra, and its share along the free continuum"""
    lw,W,Q,q=d;k=np.arange(len(lw));r=[];c=[];x=[]
    for o,v in((0,v1),(NG,v2)):i,f=rows(lw,v);r+=[k,k];c+=[o+i,o+i+1];x+=[(1-f)*W,f*W]
    X=csr_matrix((np.concatenate(x),(np.concatenate(r),np.concatenate(c))),shape=(len(lw),2*NG));return X,(X.T@Q)
class Fit:
    def __init__(s,t,D,sm=300.,ridge=3.):
        s.t,s.D=t,D;s.sn=np.sin(2*np.pi*(t-T0)/P);Z=np.zeros((NG,NG));s.M0=np.block([[REG,Z],[Z,REG]])*sm+np.eye(2*NG)*ridge;s.yy=sum(d[3]@d[3] for d in D)
    def solve(s,K1,K2,dv=None,jac=False):
        dv=np.zeros(len(s.t)) if dv is None else dv;M=s.M0.copy();b=np.zeros(2*NG);XX=[];UU=[]
        for j,d in enumerate(s.D):X,U=design(d,dv[j]-K1*s.sn[j],dv[j]+K2*s.sn[j]);S=(X.T@X).tocoo();M[S.row,S.col]+=S.data;UU.append(U);b+=X.T@d[3];XX.append(X)
        UU_=np.concatenate(UU,1);M-=UU_@UU_.T;L=cho_factor(M,overwrite_a=True,check_finite=False);z=cho_solve(L,b);s.z=z;s.L=L;c=s.yy-b@z
        if not jac:return c
        n=len(s.t);A=np.zeros((2*NG,n+2));H=np.zeros((n+2,n+2));g=np.zeros(n+2)
        for j,d in enumerate(s.D):
            lw,W,Q,q=d;r=q-XX[j]@z;r-=Q@(Q.T@r);h=8.;e=[]
            for o,v in((0,dv[j]-K1*s.sn[j]),(NG,dv[j]+K2*s.sn[j])):
                S=z[o:o+NG];u=(np.interp(lw-(v+h)/C,LG,S)-np.interp(lw-(v-h)/C,LG,S))/2/h*W;e.append(u-Q@(Q.T@u))
            J=np.c_[e[0]+e[1],-e[0]*s.sn[j],e[1]*s.sn[j]];ix=[j,n,n+1];H[np.ix_(ix,ix)]+=J.T@J;A[:,ix]+=XX[j].T@J;g[ix]+=J.T@r
        H-=A.T@cho_solve(L,A);return c,g,H          # chi2(x) = c - 2 g x + x H x
if __name__=='__main__':
    from multiprocessing import Pool
    t,D=load();F=Fit(t,D);print('spectra',len(t),'points',sum(len(d[0]) for d in D),'S/N',np.round([np.median(d[1]) for d in D],1))
    G=[(a,b) for a in range(0,181,20) for b in range(0,181,20)]
    with Pool(9) as p:R=np.array(p.starmap(F.solve,G,2)).reshape(10,10)
    print('chi2 minus lowest, K1 down, K2 across, steps of 20');print((R-R.min()).round(0).astype(int),R.min())
    i,j=np.unravel_index(R.argmin(),R.shape);x=np.array([20.*i,20.*j])
    for _ in range(5):c,g,H=F.solve(*x,jac=True);n=len(t);dx=np.linalg.solve(H[n:,n:],g[n:]);x=x+dx;print('K1 K2',x.round(2),'chi2 %.1f'%c,'formal err',np.sqrt(np.diag(np.linalg.inv(H[n:,n:]))).round(2))
    K1,K2=x;f=1.03615e-7*P*(K1+K2)**2;print('masses (edge-on, sin i 0.995)',f*K2/.995**3,f*K1/.995**3)
    for sh in(.25,.1,.9):
        F2=Fit(t+sh*P,D);print('wrong clock by',sh,min(F2.solve(a,b) for a in(0,60,110) for b in(0,60,110))-c)
