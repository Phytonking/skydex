"""Depth of both eclipses in four surveys with one method: the shape comes from two spheres (the finding's middle values), the depth and a common time shift are free. Errors from drawing whole nights with repeats; planted eclipses in SuperWASP neighbours as control."""
import sys,numpy as np
from multiprocessing import Pool
from mod import F,X,at,PIN,TREF
P,T0=1.0842053,3233.424612
i0=int(np.argsort(abs(X[:,13]-np.median(X[:,13])))[0]);x0=np.median(X[:334],0) # prograde low family, middle values
AIN=(F.GM_SUN*np.exp(x0[6])*(PIN/2/np.pi)**2)**(1/3)*F.RSUN_AU;RA,RB=np.exp(x0[15]),np.exp(x0[16])
def shape(c,b,ex=0.):
    """light lost against phase from mid-eclipse, scaled to 1 at the middle; c = cos tilt, b = which star is hidden; ex = exposure in days"""
    g=np.linspace(-.06,.06,241);d=AIN*np.sqrt(np.sin(2*np.pi*g)**2+(c*np.cos(2*np.pi*g))**2);r=(RB,RA) if b else (RA,RB);y=np.array([F.blocked_fraction(v,*r) for v in d]);m=y.max()
    if ex:y=np.mean([np.interp(g+u*ex/P,g,y) for u in np.linspace(-.5,.5,11)],0)
    return g,y/m
def prep(t):return ((t-T0)/P+.25)%1-.25
def fit(p,y,w,S,half=.1,free=True,s0=0.):
    """depths of A and B with levels of their own and a common shift"""
    best=None
    for s in(np.arange(-.008,.0081,.0005) if free else [s0]):
        c2=0;o=[]
        for k,(g,h) in enumerate(S):
            q=p-.5*k-s;u=abs(q)<half;A=np.c_[np.ones(u.sum()),-np.interp(q[u],g,h,0,0)]*w[u,None]**.5;M=np.linalg.lstsq(A,y[u]*w[u]**.5,rcond=None)[0];c2+=((y[u]*w[u]**.5-A@M)**2).sum();o.append(M[1]/M[0])
        if best is None or c2<best[0]:best=(c2,s,*o)
    return best[1:]
def boot(a):
    t,y,w,S,seed=a;g=np.random.default_rng(seed);n=np.floor(t+.2);u,inv=np.unique(n,return_inverse=True);c=np.bincount(g.integers(0,len(u),len(u)),minlength=len(u))[inv];return fit(prep(t),y,w*c,S)
def say(nm,t,y,w,S,p,n=160):
    b=np.array(p.map(boot,[(t,y,w,S,s) for s in range(n)]));m=fit(prep(t),y,w,S);print('%-22s %6d readings, shift %+.1f +- %.1f min, depth A %.4f +- %.4f B %.4f +- %.4f  mean %.4f +- %.4f'%(nm,len(t),m[0]*P*1440,b[:,0].std()*P*1440,m[1],b[:,1].std(),m[2],b[:,2].std(),(m[1]+m[2])/2,((b[:,1]+b[:,2])/2).std()),flush=True);return m,b
def cosat(t):return np.median([at(i,[t])[3][0] for i in range(0,334,6)])
if __name__=='__main__':
    from lc import cat
    import asas
    with Pool(8) as p:
        print('model shape: cos tilt in 2007, 2016, 2022, 2026:',*['%.4f'%cosat(t) for t in(-2860,500,2800,4230)],'| radii %.3f %.3f'%(RA,RB))
        K=[]
        for s,t,f in cat('tic'):
            dt=np.median(np.diff(t));S=[shape(cosat(t.mean()),b,dt) for b in(0,1)];q=prep(t);n=np.round((t-T0)/P*2);f=f.copy()
            # level each eclipse with its own surroundings
            for j in np.unique(n):
                k=n==j;z=q[k]-(.5 if j%2 else 0);z=(t[k]-T0)/P-j/2;o=(abs(z)>.045)&(abs(z)<.11)
                if o.sum()>5:f[k]/=np.polyval(np.polyfit(z[o],f[k][o],1),z)
                else:f[k]=np.nan
            g=np.isfinite(f)&(abs(f-1)<.3);m,b=say('TESS %d (%.1f)'%(s,2014.94+t.mean()/365.25),t[g],f[g],np.ones(g.sum()),S,p,80);K.append((s,t.mean(),m[1],b[:,1].std(),m[2],b[:,2].std()))
        K=np.array(K);np.savetxt('tess.csv',K,delimiter=',',header='sector,day,A,eA,B,eB',comments='',fmt='%.5f')
        O=[o for o in asas.load() if 0<o[2]<50 and o[5] in(0,4)];t=np.array([o[0] for o in O]);f=np.array([o[1] for o in O]);e=np.array([o[2] for o in O]);c=np.array([o[3]+o[4] for o in O]);b=np.array([o[4] for o in O]);y=f*0
        for k in np.unique(c):
            i=c==k
            for yr in np.unique(np.floor(t[i]/365)):
                j=i&(np.floor(t/365)==yr);y[j]=f[j]/np.median(f[j])
        w=1/((e/f)**2+.03**2);g=(abs(y-1)<.45)&(f>0)
        for nm,k in(('ASAS-SN V 2014-18',b=='V'),('ASAS-SN g 2017-22',(b=='g')&(t<2700)),('ASAS-SN g 2022-26',(b=='g')&(t>=2700)),('ASAS-SN g all',b=='g')):
            k=k&g;S=[shape(cosat(t[k].mean()),u) for u in(0,1)];print('middle %.1f'%(2014.94+t[k].mean()/365.25),end=' ');say(nm,t[k],y[k],w[k],S,p)
        W=np.load('d/w.npz');tw=W['t'];r=W['R'][0];k=np.isfinite(r)&(abs(r-np.nanmedian(r))<.5);t=tw[k];y=10**(-.4*(r[k]-np.median(r[k])));n=np.floor(t+.2)
        for nm,cc in(('shape of 2007',cosat(-2860)),('shape of 2026',cosat(4230))):
            S=[shape(cc,u) for u in(0,1)];say('SuperWASP, '+nm,t,y,np.ones(len(t)),S,p)
        S=[shape(cosat(-2860),u) for u in(0,1)];z=np.array([(y[n==j].mean(),j) for j in np.unique(n)])
        y2=y.copy()
        for j in np.unique(n):
            i=n==j;o=i&(abs(prep(t))>.04)&(abs(prep(t)-.5)>.04)
            if o.sum()>8:y2[i]/=np.median(y[o])
        say('SuperWASP, nights level',t,y2,np.ones(len(t)),S,p)
        for a,bb in((t.min(),-2950),(-2950,-2700),(-2700,t.max()+1)):
            k=(t>=a)&(t<bb);say('  season %.1f'%(2014.94+t[k].mean()/365.25),t[k],y[k],np.ones(k.sum()),S,p) if k.sum()>500 else None
        # controls
        sh=fit(prep(t),y,np.ones(len(t)),S)[0];S6=[shape(cosat(4230),u) for u in(0,1)];N=[];J=[];V=[]
        for m in range(1,len(W['R'])):
            r=W['R'][m];k=np.isfinite(r)&(abs(r-np.nanmedian(r))<.5)
            if k.sum()<6000:continue
            a=10**(-.4*(r[k]-np.median(r[k])));q=prep(tw[k]);N.append(fit(q,a,np.ones(len(a)),S,free=False,s0=sh)[1:])
            d=1-.1257*np.interp(q-sh,*S6[0],0,0)-.1765*np.interp(q-sh-.5,*S6[1],0,0);J.append(fit(q,a*d,np.ones(len(a)),S6)[1:])
            d=1-.0780*np.interp(q-sh,*S[0],0,0)-.1030*np.interp(q-sh-.5,*S[1],0,0);V.append(fit(q,a*d,np.ones(len(a)),S)[1:])
        for nm,Q in(('neighbours, nothing planted',N),("neighbours, today's eclipses planted (0.1257 0.1765)",J),('neighbours, shallow ones planted (0.0780 0.1030)',V)):Q=np.array(Q);print(nm,len(Q),'A %.4f +- %.4f B %.4f +- %.4f'%(np.median(Q[:,0]),1.48*np.median(abs(Q[:,0]-np.median(Q[:,0]))),np.median(Q[:,1]),1.48*np.median(abs(Q[:,1]-np.median(Q[:,1])))),'largest',Q.max(0).round(4))
    # model by family
    br=F.pd.read_csv('entry/tic152825734_posterior_draws.csv').branch.to_numpy();R=np.array([[v[0] for v in at(i,[-2860.])[1:3]] for i in range(len(X))])
    for u in F.BRANCHES:print('model 2007',u,'A %.4f (%.4f to %.4f) B %.4f (%.4f to %.4f)'%(*np.percentile(R[br==u,0],[50,16,84]),*np.percentile(R[br==u,1],[50,16,84])))
