"""TESS light curves (our own aperture sums) and the time of every eclipse of every star in stars.py, all treated alike.
One mirror-symmetric mean eclipse per star for all sectors; every eclipse gets its own shift, level, slope and depth."""
import glob,pickle,sys,warnings,numpy as np
from multiprocessing import Pool
from astropy.io import fits
from astropy.wcs import WCS
from sunclock import corr
from stars import S
warnings.filterwarnings('ignore')
SS=(14,16,18,22,25,41,48,52,56,60,74,78,82,85)
def raw(n,s,rad):
    f=glob.glob(f'd/t/{n}/{s}/*.fits')
    if not f:return None
    h=fits.open(f[0]);d=h[1].data;t=np.array(d['TIME'],float);c=np.array(d['TIMECORR'],float);F=np.array(d['FLUX'],float);ra,de=S[n][:2]
    g=np.isfinite(t)&(np.array(d['QUALITY'])==0)&np.isfinite(F).all((1,2))&(F.sum((1,2))>0);t,c,F=t[g],c[g],F[g]
    if len(t)<300:return None
    I=np.median(F,0)
    if (I<=0).any() or (np.median(I)<1):return None
    x,y=WCS(h[2].header).all_world2pix(ra,de,0);yy,xx=np.mgrid[:11,:11];m=np.hypot(xx-x,yy-y)<rad;sky=I<np.percentile(I,15);b=np.median(F[:,sky],1)
    t=t-c+corr(t-c+2457000,ra,de);f=F[:,m].sum(1)-b*m.sum()
    dt=np.median(np.diff(t));k=max(1,int(round(600/86400/dt)))
    if k>1:
        q=np.floor((t-t[0])/(k*dt)).astype(int);u,i,N=np.unique(q,return_inverse=True,return_counts=True);z=N>=k*.3;t=(np.bincount(i,t)/N)[z];f=(np.bincount(i,f)/N)[z]
    return t,f/np.median(f)
def tmpl(x,y,kn):
    i=np.clip(np.searchsorted(kn,x)-1,0,len(kn)-2);w=(x-kn[i])/(kn[i+1]-kn[i]);A=np.zeros((len(x),len(kn)));k=np.arange(len(x));A[k,i]=1-w;A[k,i+1]=w;return A
def work(a):
    n,rad=a;P,hw=S[n][2:];L={s:r for s in SS if (r:=raw(n,s,rad)) is not None}
    if not L:return n,rad,None
    # clock: period and zero from a first rough look, refined with the times themselves
    s0=max(L,key=lambda s:len(L[s][0]));t,f=L[s0];best=None
    for z in np.arange(0,1,.01):
        ph=(t/P-z+.5)%1-.5;k=abs(ph)<hw*.4
        if k.sum()<10:continue
        v=np.median(f[k])
        if best is None or v<best[0]:best=(v,z)
    T0=best[1]*P;T0+=round((t.mean()-T0)/P)*P;Pn=P
    for rnd in range(4):
        E=[]
        for h in(0,.5):
            W=[]
            for s,(t,f) in L.items():
                ph=(t-T0)/Pn-h;c0=np.round(ph)
                for e in np.unique(c0):
                    k=np.where(abs(ph-e)<hw*1.25)[0];dt=np.median(np.diff(t))
                    if len(k)<.78*2.5*hw*Pn/dt:continue
                    W.append([s,e,t[k],f[k],T0+(e+h)*Pn])
            if len(W)<3:E.append([]);continue
            sh=np.zeros(len(W)) if rnd==0 else None
            if sh is None:
                old={(s,e):d for s,e,d,*_ in prev[h]};sm={s:np.median([d for (ss,e),d in old.items() if ss==s] or [0]) for s in SS};sh=np.array([old.get((s,e),sm[s]) for s,e,*_ in W])
                sh=sh-0
            kn=np.linspace(0,1,16)*hw*1.3*Pn
            # start values for level, slope, depth
            C=[]
            for w in W:
                u=w[2]-w[4];y=w[3];o=abs(u)>hw*Pn;p=np.polyfit(u[o],y[o],1) if o.sum()>4 else np.array([0,np.median(y)]);C.append([p[1],p[0],max(1e-3,p[1]-np.percentile(y,8))])
            C=np.array(C)
            lim=.06*Pn
            for it in range(14):
                X=np.concatenate([w[2]-w[4]-d for w,d in zip(W,sh)]);Y=np.concatenate([(w[3]-c[0]-c[1]*(w[2]-w[4]))/c[2] for w,c in zip(W,C)]);wt=np.concatenate([np.full(len(w[2]),c[2]) for w,c in zip(W,C)])
                A=tmpl(np.minimum(abs(X),kn[-1]),Y,kn);ok=np.ones(len(X),bool)
                for _ in range(3):
                    G=A[ok]*wt[ok,None];T=np.linalg.solve(G.T@G+1e-9*np.eye(16),G.T@(Y*wt)[ok]);r=(Y-A@T)*wt;ok=abs(r)<5*1.48*np.median(abs(r))
                T=(T-T[-3:].mean());T/=-T[0]
                R=[]
                for i,w in enumerate(W):
                    u=w[2]-w[4];x=u-sh[i];ax=np.minimum(abs(x),kn[-1]);m=np.interp(ax,kn,T);e=.004;dm=-(np.interp(np.minimum(abs(x+e),kn[-1]),kn,T)-np.interp(np.minimum(abs(x-e),kn[-1]),kn,T))/(2*e)
                    M=np.c_[np.ones(len(u)),u,m,dm];g=np.ones(len(u),bool)
                    for _ in range(3):
                        q=np.linalg.lstsq(M[g],w[3][g],rcond=None)[0];r=w[3]-M@q;sd=1.48*np.median(abs(r[g]));g=abs(r)<5*sd
                    C[i]=[q[0],q[1],max(q[2],1e-3)];sh[i]=np.clip(sh[i]+np.clip(q[3]/max(q[2],1e-3),-.02,.02),-lim,lim);R.append((w[0],w[1],sh[i],r[g].std(ddof=4)*np.linalg.inv(M[g].T@M[g])[3,3]**.5/max(q[2],1e-3),q[2]/q[0]))
            E.append(R)
        prev={0:E[0],.5:E[1]}
        if rnd<3:
            s_=np.array([x[:4] for x in E[0]],float);p=np.polyfit(s_[:,1],s_[:,2],1);T0+=p[1];Pn+=p[0];prev={h:[(s,e,d-np.polyval(p,e+h),*r) for s,e,d,*r in R] for h,R in prev.items()}
    return n,rad,(T0,Pn,E)
if __name__=='__main__':
    with Pool(8) as p:O=list(p.imap(work,[(n,r) for n in S for r in(2.,3.)],1))
    pickle.dump(O,open('times.pkl','wb'))
    for n,rad,o in O:
        if o is None:print(n,rad,'nothing');continue
        T0,P,E=o;print(n,'ap %.0f  P %.7f T0 %.4f'%(rad,P,T0))
        for nm,R in zip(('main  ','second'),E):
            print('   ',nm,end='')
            for s in SS:
                x=np.array([r[2] for r in R if r[0]==s])*1440;d=[r[4] for r in R if r[0]==s]
                if len(x)>1:print(' | %d: %+.2f+-%.2f (%d) %.1f%%'%(s,x.mean(),x.std(ddof=1)/len(x)**.5,len(x),100*np.mean(d)),end='')
            print(flush=True)
