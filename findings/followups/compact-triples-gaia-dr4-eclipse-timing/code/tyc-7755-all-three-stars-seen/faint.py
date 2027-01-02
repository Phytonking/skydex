"""TYC 7755-1138-1: the lines of the brighter star A of the eclipsing pair. The bright star C has a completely free spectrum and moves on Gaia's 283-day orbit. A is a real template star on the 1.28-day orbit (phase from the TESS eclipses of the entry).
KA = swing of A in 1.28 d (+ : A is the star hidden at the deeper eclipse), KP = swing of the pair in 283 d (+ : against C)."""
import csv,sys,numpy as np
from multiprocessing import Pool
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import least_squares
from spectra import load,tpl,C,kep
O=load('G');V={float(r['obs_time_rv'])-1802.5:r for r in csv.DictReader(open('d/G_EPOCH_PARAMETERS_RVS_SINGLE'))}
t=np.array([o[0] for o in O]);D=[o[1] for o in O];NP=sum(len(d[0]) for d in D)
P,T0=1.279663465,1571.83398-.0030;P2,E2,W2,TP2=283.4433,.20106,np.radians(329.365),936.875-65.0064;W_=kep(t,P2,E2,W2,TP2)
rv=np.array([float(V[x]['radial_velocity']) for x in t]);er=np.array([float(V[x]['radial_velocity_error']) for x in t]);KG,G0=least_squares(lambda q:(q[1]+q[0]*W_-rv)/np.hypot(er,3.5),[25,-44]).x
S=np.sin(2*np.pi*((t-T0)/P%1))
LG=np.arange(np.log(8478.),np.log(8692.),6/C);NG=len(LG)
def rows(lw,v):x=(lw-v/C-LG[0])/(LG[1]-LG[0]);i=np.clip(np.floor(x).astype(int),0,NG-2);return i,np.clip(x-i,0,1)
class Free:
    """giant's spectrum free; extra stars solved exactly"""
    def __init__(s,sel=None,sm=30.,kg=KG,D=D,err=None):
        M=np.zeros((NG,NG));b=np.zeros(NG);s.P=[];yy=0;s.sel=list(range(len(D))) if sel is None else list(sel)
        for j in s.sel:
            lw,W,Q,q=D[j];X=np.zeros((len(lw),NG));k=np.arange(len(lw));i,f=rows(lw,G0+kg*W_[j]);X[k,i]+=1-f;X[k,i+1]+=f;X*=W[:,None];X-=Q@(Q.T@X);u=1 if err is None else 1/err[j];M+=u*u*X.T@X;b+=u*u*X.T@q;yy+=u*u*q@q;s.P.append((j,X*u,Q,W*u,q*u,lw))
        d2=np.diff(np.eye(NG),2,axis=0);M+=sm*20*d2.T@d2+np.eye(NG);s.L=cho_factor(M);s.b=b;s.g=cho_solve(s.L,b);s.c0=yy-b@s.g
    def one(s,v,T,full=False):
        c=np.zeros(NG);A=y=0.
        for j,X,Q,W,q,lw in s.P:U=np.interp(lw-v[j]/C,*T)*W;U=U-Q@(Q.T@U);c+=X.T@U;A+=U@U;y+=U@q
        h=cho_solve(s.L,c);A-=c@h;y-=h@s.b;return y*y/A*np.sign(y),y/A,1/np.sqrt(A)
def vA(KA,KP,dph=0.,g=G0):return g-KP*W_-KA*np.sin(2*np.pi*((t-T0)/P-dph))
def info():
    F=Free()
    for (j,X,Q,W,q,lw) in F.P:
        r=q-X@F.g;v=V[t[j]];print('%8.2f S/N %4.0f chi2/n %.2f  n %d'%(t[j],np.median(W),r@r/len(r),len(r)),'speed',v['radial_velocity'][:7],'expected %.1f'%(G0+KG*W_[j]),v['rv_validity_flag'],v['outlier_status'],'phase %.2f wide %.2f'%(((t[j]-T0)/P)%1,-W_[j]))
    print('spectra',len(D),'points',NP,'chi2',F.c0)
if __name__=='__main__':info()
