"""06595, pair 2 at 5.29942 d: depth and centre of eclipse 1 and eclipse 2 by year (OGLE, Gaia), shape taken from the dense OGLE light since 2022.9"""
import csv,numpy as np,two,per06 as Q
P1=Q.P1; P=2*Q.P2; t,F,yr=Q.t,Q.F,Q.yr; mad=Q.mad; k0=yr>2022.9; a,b,_,_,_=Q.joint(k0,P,60,160); X1=np.arange(60)/60
def off1(t,r): return r-np.interp(((t-6000)/P1)%1,X1,a,period=1)
r=off1(t,F); r-=np.median(r[k0]); C=(.4015,.427+.5)
def V(p,c,h=.043): return np.clip(1-np.abs((p-c+.5)%1-.5)/h,0,None)
def fit(t,r,s,c0,rng=.05,step=.001,fix=None):
    p=((t-6000)/P)%1; best=None; L=[]
    k=np.abs((p-c0+.5)%1-.5)<.12
    for c in ([fix] if fix is not None else np.arange(c0-rng,c0+rng+1e-9,step)):
        v=V(p,c)[k]
        if (v>.25).sum()<3: L.append((c,np.nan)); continue
        X=np.c_[np.ones(k.sum()),-v]; w=np.ones(k.sum())
        for _ in range(12): q=np.linalg.lstsq(X*w[:,None],r[k]*w,rcond=None)[0]; z=r[k]-X@q; w=1/(1+(z/s/3)**2)
        h=9*np.log1p((z/s/3)**2).sum(); er=np.linalg.pinv((X*w[:,None]).T@(X*w[:,None]))[1,1]**.5*s; L.append((c,h))
        if best is None or h<best[0]: best=(h,c,q[1],er,(v>.25).sum())
    if best is None: return None
    L=np.array(L); g=L[L[:,1]<best[0]+4,0]; return best+(g.min(),g.max())
def show(nm,t,r,s):
    o=[]
    for c in C:
        f=fit(t,r,s,c); o.append('centre %.4f (%.3f-%.3f) depth %5.1f+-%.1f n%d'%(f[1],f[5],f[6],f[2],f[3],f[4]) if f else '-')
    print(nm,' | '.join(o))
def gaia(b='g'):
    o=[]
    for q in csv.DictReader(open('d/EP_4655203284251235584.csv')):
        try: v=(float(q[b+'_obs_time'])-1802.5+7000,float(q[b+'_mag']))
        except ValueError: continue
        if np.isfinite(v[1]): o.append(v)
    t,m=np.array(o).T; return t,-100*(1-10**(-.4*(m-np.median(m))))
if __name__=='__main__':
    print('dense shape',' '.join('%.0f'%v for v in b)[:10]); 
    for lo,hi in ((2001,2005.6),(2005.6,2009.6),(2009.6,2011),(2011,2011.6),(2011.6,2012.6),(2012.6,2014.6),(2014.6,2016.6),(2016.6,2018.6),(2018.6,2020.5),(2020.5,2022.9),(2022.9,2023.4),(2023.4,2023.9),(2023.9,2025)):
        k=(yr>=lo)&(yr<hi); z=r[k]-np.median(r[k]); show('OGLE %.1f-%.1f n%4d'%(lo,hi,k.sum()),t[k],z,mad(z))
    gt,gf=gaia(); g=off1(gt,gf); g-=np.median(g); print('Gaia n',len(g),'scatter %.1f'%mad(g),1995.8+gt.min()/365.25,1995.8+gt.max()/365.25)
    for lo,hi in ((2014,2017.2),(2017.2,2021)): k=(1995.8+gt/365.25>=lo)&(1995.8+gt/365.25<hi); show('Gaia %.1f'%lo,gt[k],g[k],mad(g))
