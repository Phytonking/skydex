"""Own speeds of the bright star from the Gaia spectra: each spectrum against the mean of all others; no template and no orbit assumed at the end (start from Gaia's speeds, then repeat on own speeds). Then the orbit from them, by parts of the spectrum too."""
import cool,sys
from cool import *
import two
from orbit import load as gl,fit,ew
from scipy.optimize import least_squares
def own(D,v0,band,ridge=1.,sm=3e4,it=6):
    NG=two.NG;DD=[]
    for lw,W,Q,q in D:
        k=(lw>np.log(band[0]))&(lw<np.log(band[1]));u=(lw[k]-lw[k].mean())/np.ptp(lw[k]);y=q[k];Q2=np.linalg.qr(np.c_[1+0*u,u,u*u]*W[k,None])[0];DD.append((lw[k],W[k],Q2,y-Q2@(Q2.T@y)))
    v=v0.copy();vv=np.arange(-40,41,5.)
    for _ in range(it):
        M=np.eye(NG)*ridge+REG*sm;b=np.zeros(NG);P_=[]
        for j,(lw,W,Q,q) in enumerate(DD):
            k=np.arange(len(lw));i,f=rows(lw,v[j]);X=csr_matrix((np.r_[(1-f)*W,f*W],(np.r_[k,k],np.r_[i,i+1])),shape=(len(lw),NG));U=X.T@Q;G=(X.T@X).toarray()-U@U.T;g=X.T@q;M+=G;b+=g;P_.append((G,g))
        n=[];s=[]
        for j,(lw,W,Q,q) in enumerate(DD):
            z=cho_solve(cho_factor(M-P_[j][0]),b-P_[j][1]);c=[]
            for d in vv:
                m=np.interp(lw-(v[j]+d)/C,two.LG,z)*W;m-=Q@(Q.T@m);a=(m@q)/(m@m);c.append(q@q-(m@q)**2/(m@m))
            c=np.array(c);i=int(np.clip(c.argmin(),2,len(vv)-3));p=np.polyfit(vv[i-2:i+3],c[i-2:i+3],2);n.append(-p[1]/2/p[0]);s.append(p[0]**-.5)
        n=np.clip(np.array(n),-30,30);v=v+n-np.mean(n)
    return v,np.array(s)
if __name__=='__main__':
    t,D=two.load();tg,vg,sg=gl();o=np.argsort(tg);assert np.allclose(tg[o],t);vg=vg[o]
    def job(a):
        b,start=a;v0=vg if start=='gaia' else np.full(len(t),vg.mean());v,s=own(D,v0,b,it=6 if start=='gaia' else 14);return a,v,s
    B=[((8484,8686),'gaia'),((8484,8686),'flat'),((8484,8580),'gaia'),((8580,8686),'gaia')]
    with Pool(3) as p:R=p.map(job,B,1)
    for a,v,s in R:
        k=abs(v-np.median(v))<120;p0,c,_=fit(t,v,s,1.67,jit=4.);r=v-vg;q=None
        from orbit import rv
        d=(v-rv(p0,t,1.67));J=max(1.,1.48*np.median(abs(d)));p0,c,q=fit(t,v,s,1.67,jit=J,loss='soft_l1',x0=p0);rng=np.random.default_rng(2);E=[]
        for _ in range(60):w=np.bincount(rng.integers(len(t),size=len(t)),minlength=len(t)).astype(float);g=w>0;E.append(ew(fit(t[g],v[g],s[g],1.67,jit=J,wt=w[g],x0=p0,loss='soft_l1')[0]))
        E=np.array(E);print(a,'scatter about orbit %.1f, against Gaia %.1f | e %.3f +- %.3f axis %.1f +- %.1f K %.1f'%(d.std(),r.std(),*[x for z in zip(ew(p0),E.std(0)) for x in z],p0[4]),flush=True)
