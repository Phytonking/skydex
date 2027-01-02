"""The strict test for all five binaries: orbit shape and direction from our fit to the Gaia positions; the eclipse times choose size, zero, rate, gap. Errors of the expected delays come from redrawn positions."""
import numpy as np,pickle,sys
from multiprocessing import Pool
from scipy.optimize import minimize
from outer import S as Sky,kepl,load,elements
OUT={'an':372.9,'cw':1255.1,'as':316.1,'dn':464.0,'v1216':750.1};E0={'an':.27,'cw':.7,'as':.18,'dn':.42,'v1216':.6}
def sect(n):
    o=[z for z in pickle.load(open('clean.pkl' if n=='an' else 'others.pkl','rb')) if z[0]==n and z[1]==2.][0][2];T0,P,E=o;L=[]
    for h,R in enumerate(E):
        ss=sorted({r[0] for r in R});v=np.concatenate([[r[2]*1440-np.median([q[2]*1440 for q in R if q[0]==s]) for r in R if r[0]==s] for s in ss]);sg=1.48*np.median(abs(v))*1.1
        for s in ss:
            x=np.array([(T0+(r[1]+h*.5)*P,r[2]*1440) for r in R if r[0]==s])
            if len(x)<2:continue
            m=np.median(x[:,1]);x=x[abs(x[:,1]-m)<4*sg]
            if len(x):L.append((x[:,0].mean(),x[:,1].mean(),np.hypot(sg/len(x)**.5,.15),h,s))
    return np.array(L)
def fitp(G,P,e0,y=None,x0=None):
    f=lambda q:1e9 if not(abs(q[0]/P-1)<.1 and 0<=q[1]<.9 and q[3]>1e-4) else G.lnl(q[:3],q[3],y)
    st=[x0] if x0 is not None else [(P,e,2500+k*P,.03) for e in(e0,.1,.4) for k in np.arange(0,1,1/6)]
    return min((minimize(f,q,method='Nelder-Mead',options=dict(initial_simplex=np.vstack([q,np.array(q)+np.diag([P*.008,.08,P*.06,.01])]),maxiter=1200,xatol=1e-4,fatol=1e-3)) for q in st),key=lambda r:r.fun)
def shape(x,w,t):X,Y=kepl(2*np.pi*(t-x[2])/x[0],x[1]);return X*np.sin(w)+Y*np.cos(w)
def size(L,sh):
    w=1/L[:,2];A=np.c_[np.ones(len(L)),(L[:,0]-3000)/1000,L[:,3]];B=A if sh is None else np.c_[A,sh];z=np.linalg.lstsq(B*w[:,None],L[:,1]*w,rcond=None)[0];return (((L[:,1]-B@z)*w)**2).sum(),z[-1],np.linalg.inv((B*w[:,None]).T@(B*w[:,None]))[-1,-1]**.5
def run(n):
    L=sect(n);D=load('X','d/'+n);G=Sky(D);a=minimize(lambda q:G.lnl(None,abs(q[0])+1e-4),[.05],method='Nelder-Mead');b=fitp(G,OUT[n],E0[n]);x=b.x;z,r,w=G.lin(x[:3],x[3]);el=elements(z);g=np.random.default_rng(3);Q=[]
    for _ in range(40):
        y=G.y-r+g.normal(size=len(r))*np.hypot(G.e,x[3]);q=fitp(G,OUT[n],E0[n],y,x).x;zz=G.lin(q[:3],q[3],y)[0];e=elements(zz);c,k,s=size(L,shape(q,np.radians(e[2]),L[:,0]));Q.append((e[0]/zz[2]*np.sin(np.radians(e[1]))*499.005/60,abs(k),c,q[1],zz[2],q[0]))
    Q=np.array(Q);c,k,s=size(L,shape(x,np.radians(el[2]),L[:,0]));md=lambda v:1.48*np.median(abs(v-np.median(v)))
    return n,len(D),a.fun-b.fun,x,z[2],el,el[0]/z[2]*np.sin(np.radians(el[1]))*499.005/60,c,k,s,size(L,None)[0],len(L),[md(Q[:,j]) for j in range(6)],np.median(Q[:,2])
if __name__=='__main__':
    with Pool(5) as p:
        for n,m,gain,x,par,el,ex,c,k,s,c0,nl,q,mc in p.imap(run,OUT):
            print('%-5s passes %d gain %.0f | P %.1f+-%.1f e %.2f+-%.2f w %.0f i %.0f parallax %.3f+-%.3f half axis %.3f mas | expected swing %.2f+-%.2f min, times say %.2f+-%.2f (direction errors add %.2f) | chi2 %.0f -> %.0f for %d points, 3 -> 4 constants (redrawn orbits: median %.0f)'%(n,m,gain,x[0],q[5],x[1],q[3],el[2],el[1],par,q[4],el[0],ex,q[0],abs(k),s,q[1],c0,c,nl,mc),flush=True)
