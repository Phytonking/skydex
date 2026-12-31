"""Checks: edge darkening, parts of the data, Gaia left out and forecast, times of single eclipses, neighbours in Gaia, next eclipses"""
import csv,numpy as np,orb as O,lc as L
from multiprocessing import Pool
q=np.load('d/q.npy'); W=np.load('d/W.npy')
def var(a):
    n,u,idx=a; O.u=u; c,p=O.fit(q.copy(),{8:0.},idx,60); return n,c,p
def tim(n):
    """time of one eclipse: the fitted shape is moved"""
    A=n%2==0; k=np.flatnonzero(O.ev[:O.nT]==n)
    if len(k)<8: return None
    t,y,e=O.T[k],O.Y[k],O.E[k]; c0=q[0]+q[1]*(n//2)+(0 if A else OFF)
    if (np.abs(t-c0)<.1).sum()<5: return None
    D=np.arange(-.08,.0801,.001); H=[]
    for d in D:
        X=np.c_[np.ones(len(t)),(t-c0),-O.model(q,t-d)]; w=np.ones(len(t))
        for _ in range(8): c=np.linalg.lstsq(X*w[:,None],y*w,rcond=None)[0]; r=(y-X@c)/e; w=1/np.sqrt(1+(r/3)**2)
        H.append((9*np.log1p((r/3)**2).sum(),c[2]))
    H=np.array(H); i=H[:,0].argmin(); g=D[H[:,0]<H[i,0]+1]; return n,c0,D[i]*1440,max((g.max()-g.min())/2,.001)*1440,H[i,1],len(t)
tt=np.linspace(0,q[1],200001)+q[0]-1; dd,ss=O.geom(np.r_[q[:8],0,q[9]],tt); OFF=(tt[np.where(ss<0,dd,9).argmin()]-q[0])%q[1]
if __name__=='__main__':
    n=O.nT; al=np.arange(n+len(O.g[0])); early=np.r_[O.SEC<62,np.ones(len(O.g[0]),bool)]; J=[('edge .3',.3,None),('edge .5',.5,None),('edge .7',.7,None),('sectors to 61',.5,al[early]),('sectors from 62, and Gaia',.5,al[np.r_[O.SEC>=62,np.ones(len(O.g[0]),bool)]]),('TESS only',.5,al[:n]),('A narrower data',.5,al[np.r_[np.abs(L.phase(O.T,L.EP))<.45,np.ones(len(O.g[0]),bool)]|np.r_[np.abs(L.phase(O.T,L.EP+L.OFF))<.3,np.ones(len(O.g[0]),bool)]])]
    with Pool(9) as p: R=p.map(var,J,chunksize=1); M=[m for m in p.map(tim,range(0,int(O.ev[:n].max())+1)) if m]
    f=lambda v:(np.hypot(v[6],v[7]),v[6],v[7],v[2]+v[3],v[3]/v[2],v[4],np.degrees(np.arccos(v[5])),v[9])
    for nm,c,p_ in R:
        print('%-26s %.1f e %.3f ecosw %.4f esinw %.3f r1+r2 %.4f r2/r1 %.2f J %.2f incl %.2f F0 %.1f'%(nm,c,*f(p_)))
        if nm=='TESS only': g=1-O.model(p_,O.g[0]); k=g<.99; print('   forecast for Gaia from TESS alone:',' '.join('%.3f (seen %.3f)'%v for v in zip(g[k],O.g[1][k])))
    print('second eclipse %.4f d after the first'%OFF); T=np.array(M); s=T[:,3]; print('eclipse times',len(T),'typical error %.1f min, scatter %.1f min, chi2 %.0f'%(np.median(s),L.mad(T[:,2]),((T[:,2]/s)**2).sum())); np.savetxt('times.csv',np.c_[T[:,0]%2,T[:,1]+T[:,2]/1440,T[:,2:5]],fmt=['%d','%.4f','%.1f','%.1f','%.1f'],delimiter=',',header='second,btjd,late_min,err_min,full_light',comments='')
    for a in (0,1):
        for lo,hi in ((1500,1600),(2200,2300),(2900,3050),(3600,3800),(4200,4500)):
            k=(T[:,0]%2==a)&(T[:,1]>lo)&(T[:,1]<hi)
            if k.any(): print('  eclipse','AB'[a],lo,'n %d late by %.1f+-%.1f min'%(k.sum(),(T[k,2]/s[k]**2).sum()/(1/s[k]**2).sum(),(1/s[k]**2).sum()**-.5))
    # sine waves in the times
    x=T[:,1]; y=T[:,2]; F=np.arange(1/1500,1/20,1/2900/4)
    def pg(y):
        o=[]; w=1/np.maximum(s,2); base=np.c_[np.ones(len(x)),x-x.mean(),T[:,0]%2]; c0=((y-base@np.linalg.lstsq(base*w[:,None],y*w,rcond=None)[0])*w); b0=(c0**2).sum()
        for fr in F: X=np.c_[base,np.cos(2*np.pi*fr*x),np.sin(2*np.pi*fr*x)]; o.append(b0-(((y-X@np.linalg.lstsq(X*w[:,None],y*w,rcond=None)[0])*w)**2).sum())
        return np.array(o)
    G=pg(y); g=np.random.default_rng(1); N=[pg(g.permutation(y)).max() for _ in range(100)]; print('best wave in the times %.0f d gain %.1f; shuffled 95%% %.1f'%(1/F[G.argmax()],G.max(),np.percentile(N,95)))
    for amp in (4,6,8,10,15): 
        ok=0
        for i in range(40): fr=np.exp(g.uniform(np.log(1/800),np.log(1/60))); ok+=pg(g.permutation(y)+amp*np.sin(2*np.pi*(fr*x+g.uniform()))).max()>np.percentile(N,95)
        print('  planted wave of %d min (60-800 d): found %d of 40'%(amp,ok))
    A={}
    for S in ('5643118806793783552','5643118811099909120','5643118811099911296','5643118806793793152','5643118806793760512'):
        v=[]
        for r in csv.DictReader(open(f'd/EP_{S}.csv')):
            try: v.append((float(r['g_obs_time'])-1802.5,float(r['g_flux'])))
            except ValueError: pass
        v=np.array(v).T; v=v[:,np.isfinite(v[1])]; v[1]/=np.median(v[1]); print('Gaia',S,'n',v.shape[1],'scatter %.4f'%L.mad(v[1]),' '.join('%.3f'%v[1][np.abs(v[0]-t).argmin()] if np.abs(v[0]-t).min()<.01 else '-' for t in (85.972,938.572,1678.398,1678.472)))
    from astropy.time import Time
    P=q[1]
    for n in range(100):
        for a in (0,1):
            t=q[0]+P*(285+n)+a*OFF; d=Time(t+2457000,format='jd')
            if Time('2027-01-01').jd<d.jd<Time('2027-02-10').jd: print('next: eclipse','AB'[a],d.iso[:16],'(BJD, sun frame), error %.0f min'%(1440*np.std([w[0]+w[1]*(285+n) for w in W])))
