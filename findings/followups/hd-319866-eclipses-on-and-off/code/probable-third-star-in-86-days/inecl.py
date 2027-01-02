"""How strong are the waves while each star is covered? Every wave keeps its own strength and phase; two numbers, common to all waves, say what part is missing at the middle of the main and of the second eclipse."""
import numpy as np,pickle,sys
from waves import *
R=pickle.load(open('waves.pkl','rb'))
def shape(c,ph):
    """0 outside, 1 at the middle of each eclipse, from the mean curve (waves of tides left out)"""
    x=np.linspace(0,1,1000,endpoint=False);m=har(x)@np.r_[0,c];
    def e(c0,ph):
        d=abs((ph-c0+.5)%1-.5);w=.085;edge=(np.interp(c0+w,x,m,period=1)+np.interp(c0-w,x,m,period=1))/2;v=np.interp(ph,x,m,period=1);lo=np.interp(c0,x,m,period=1);return np.where(d<w,np.clip((edge-v)/(edge-lo),0,1),0)
    return e(0,ph),e(.5,ph)
def fit(D,F,a=None,it=12,wsel=None):
    """D: list of (t,f); returns missing part (main, second) with errors"""
    B,T,f=joint(D,F);W=wv(T,F);ph=(T-T0)/P;c,r,ok,sd=solve(np.c_[B,W],f);n=0;Em=np.zeros(len(T));Es=np.zeros(len(T));i=0;nb=B.shape[1]
    for t,y in D:
        k=slice(i,i+len(t));cc=c[n:n+60];Em[k],Es[k]=shape(cc,ph[k]);n+=60+trend(t).shape[1];i+=len(t)
    q=np.zeros(2);
    for _ in range(it):
        g=1+q[0]*Em+q[1]*Es;A=np.c_[B,W*g[:,None]];c,r,ok,sd=solve(A,f);w=W@c[nb:];X=np.c_[A,w*Em,w*Es];c,r,ok,sd=solve(X,f);dq=c[-2:];q=q+dq
        if abs(dq).max()<1e-3:break
    # error from independent stretches: residual correlation length taken into account with half-day blocks
    V=np.linalg.inv(X[ok].T@X[ok]+1e-9*len(f)*np.eye(X.shape[1]));bl=np.floor(T/.5).astype(int);S=np.zeros((2,2));H=V[-2:]@X.T
    for b in np.unique(bl):
        k=(bl==b)&ok;v=H[:,k]@r[k];S+=np.outer(v,v)
    g=1+q[0]*Em+q[1]*Es;return q,np.sqrt(np.diag(S)),r,ok,c,g,(B,W,T,f)
if __name__=='__main__':
    F=pickle.load(open('waves.pkl','rb'))['91-93'];a=F[1];F=F[0];al=1/P
    # leave out waves that are only the mirror f -> 2/P - f or sums with the orbit of a stronger one
    keep=[]
    for j in np.argsort(-a):
        m=[(k,i) for i in keep for k in(-3,-2,-1,1,2,3) for sg in(1,-1) if abs(abs(k*al+sg*F[i])-F[j])<.004]
        if m:print('%.4f/d %.2f%% is a mirror of %.4f/d (%+d orbits)'%(F[j],100*a[j],F[m[0][1]],m[0][0]))
        else:keep.append(j)
    K=F[keep];print('kept',' '.join('%.4f'%x for x in K));np.save('K.npy',K)
    for S in((91,92,93),(12,),(39,),(66,),(91,),(92,),(93,)):
        D=[get(s) for s in S];use=K[:10] if len(S)>1 else K[:6];q,e,r,ok,c,g,_=fit(D,use);print('sectors',S,'part of the waves missing at mid main eclipse %.2f +- %.2f, second %.2f +- %.2f | left %.5f'%(-q[0],e[0],-q[1],e[1],r[ok].std()),flush=True)
