"""TIC 259168350: search for the faint lines of the eclipsing pair. The bright third star C has a completely free spectrum and moves on Gaia's wide orbit; the faint star is a real template on the 1.477-day orbit (phase from TESS). K>0: the star eclipsed at the deeper eclipse; K<0: the other one."""
import numpy as np,sys
from spectra import load,tpl,C,kep
from multiprocessing import Pool
from scipy.linalg import cho_factor,cho_solve
O=load(3);t=np.array([o[0] for o in O]);D=[o[1] for o in O];NP=sum(len(d[0]) for d in D)
P=1.4770131;PH0=.572;WO=(1293.518,.273,np.radians(163.916),936.875-467.761);W_=kep(t,*WO);G=-15.54;K3=8.9;KP=9.9
phi=((t-2000)/P-PH0)%1;S=np.sin(2*np.pi*phi)
LG=np.arange(np.log(8478.),np.log(8692.),6/C);NG=len(LG)
def rows(lw,v):x=(lw-v/C-LG[0])/(LG[1]-LG[0]);i=np.clip(np.floor(x).astype(int),0,NG-2);return i,np.clip(x-i,0,1)
class Free:
    def __init__(s,D,vC,sm=30.,sel=None):
        M=np.zeros((NG,NG));b=np.zeros(NG);s.P=[];yy=0
        for j in (range(len(D)) if sel is None else sel):
            lw,W,Q,q=D[j];X=np.zeros((len(lw),NG));k=np.arange(len(lw));i,f=rows(lw,vC[j]);X[k,i]+=1-f;X[k,i+1]+=f;X*=W[:,None];X-=Q@(Q.T@X);M+=X.T@X;b+=X.T@q;yy+=q@q;s.P.append((j,X,Q,W,q,lw))
        d2=np.diff(np.eye(NG),2,axis=0);M+=sm*20*d2.T@d2+np.eye(NG);s.L=cho_factor(M);s.b=b;s.c0=yy-b@cho_solve(s.L,b)
    def vecs(s,V,T):
        """several extra stars at once -> chi2 gain, strengths, covariance"""
        n=len(V);c=np.zeros((NG,n));A=np.zeros((n,n));y=np.zeros(n)
        for j,X,Q,W,q,lw in s.P:
            U=np.array([np.interp(lw-v[j]/C,*a)*W for v,a in zip(V,T)]).T;U-=Q@(Q.T@U);c+=X.T@U;A+=U.T@U;y+=U.T@q
        h=cho_solve(s.L,c);A-=c.T@h;y-=h.T@s.b;a=np.linalg.solve(A,y);return y@a,a,np.linalg.inv(A)
def vC(g=G,k=K3):return g+k*W_
def vF(K,dph=0.,g=G,kp=KP):return g-kp*W_-K*np.sin(2*np.pi*(phi-dph))
KS=np.arange(-260,261,10.)
def job(a):
    kind,arg=a
    if kind=='k3':F=Free(D,vC(G,arg));return arg,F.c0
    n,b,d=arg;F=Free(D,vC());return arg,F.c0,[F.vecs([vF(K,d)],[tpl(n,b)]) for K in KS]
if __name__=='__main__':
    print('spectra',len(D),'points',NP,'S/N',np.median([np.median(d[1]) for d in D]))
    with Pool(9) as p:
        r=p.map(job,[('k3',k) for k in(0.,4.,7.,8.,9.,10.,11.,13.,-9.)]);print('swing of C:',' '.join('%.0f:%.0f'%(x[0],x[1]) for x in r));SC=min(x[1] for x in r)/(NP-45*3-400);print('scale',SC)
        R=p.map(job,[('f',(n,b,0.)) for n in('F9','G8','K3') for b in(8,40)]+[('f',('K3',25,d)) for d in np.arange(0,.5,.0625)],chunksize=1)
        for a,c,o in R:print(a,'|',' '.join('%d:%.0f%s'%(k,x[0]/SC,'-' if x[1][0]<0 else '') for k,x in zip(KS,o)))
        o=R[4][2];i=int(np.argmax([x[0]*(x[1][0]>0) for x in o]));print('best',KS[i],o[i][1],np.sqrt(np.diag(o[i][2])*SC))
