"""Planted dips, a second dip half an orbit away, straight clock through the free times, next dips"""
import sys,numpy as np, fit as F, clock, datetime as dt, orb as O
from multiprocessing import Pool
Z=np.load('d/post_a.npy'); m=np.median(Z,0); k,b,L,u1,u2=m[2:]
def one(a):
    s,seed=a; r=np.random.default_rng(seed); z=np.load(f'd/lc_{s}.npz'); ok=z['q']==0; t,y=z['t'][ok],z['mid'][ok]; c=r.uniform(t[0]+.75,t[-1]-.75); x=t-c; ex=F.EX[s] if s<50 else 200
    if abs(c-F.T0-F.N[s]*F.P0)<1: return
    w=np.abs(x)<.7; n=86400/ex
    if w.sum()<.9*1.4*n or (np.abs(x)<.2).sum()<.9*.4*n: return
    x,y=x[w],y[w]/np.median(y[w]); y=y*(1-F.SH[s]['mid']*F.dip(x,k,b,L/24,u1,u2,ex)); X=np.vander(x/.7,3); best=(1e9,)
    for d in np.arange(-60,61,2)/1440: A=np.c_[X,-F.dip(x-d,k,b,L/24,u1,u2,ex)]; p=np.linalg.lstsq(A,y,rcond=None)[0]; c2=((y-A@p)**2).sum(); best=min(best,(c2,d*1440,p[3]/p[2]/F.SH[s]['mid']))
    return s,best[1],best[2]
if __name__=='__main__':
    with Pool(9) as p: R=[r for r in p.map(one,[(s,i) for s in (11,38,65,102,103) for i in range(60)],chunksize=5) if r]
    er={}
    for s in (11,38,65,102,103): q=np.array([r[1:] for r in R if r[0]==s]); er[s]=1.4826*np.median(np.abs(q[:,0]-np.median(q[:,0]))); print('S%d %d planted dips: time off %.1f min, scatter %.1f (all %.1f); depth that comes back %.3f, scatter %.3f'%(s,len(q),np.median(q[:,0]),er[s],q[:,0].std(),np.median(q[:,1]),q[:,1].std()))
    T={11:(1618.5177,7.1),38:(2354.7632,4.6),65:(3090.9957,5.5),102:(4127.2060,7.1),103:(4154.4682,4.8)}
    def line(ss,own=True):
        n=np.array([F.N[s] for s in ss])*1.; t=np.array([T[s][0] for s in ss]); e=np.array([max(T[s][1],er[s]) if own else T[s][1] for s in ss])/1440; A=np.c_[np.ones(len(n)),n]; C=np.linalg.inv((A.T/e**2)@A); p=C@((A.T/e**2)@t); c=(((t-A@p)/e)**2).sum(); C=C*max(1,c/(len(n)-2)); return p,C,c,(t-A@p)*1440,e*1440
    for lab,ss in (('all five',(11,38,65,102,103)),('without sector 102',(11,38,65,103))):
        p,C,c,r,e=line(ss); print('%s: P %.5f +- %.5f d, dip of sector 65 at %.4f +- %.4f, chi2 %.1f for %d (errors made larger if above 1); off by (min) %s, errors %s'%(lab,p[1],C[1,1]**.5,p[0],C[0,0]**.5,c,len(ss)-2,np.round(r,1),np.round(e,1)))
        if len(ss)==4: d=p[0]+38*p[1]; ee=np.sqrt(C[0,0]+38**2*C[1,1]+76*C[0,1]); print('   the other four say sector 102: %.4f +- %.4f; seen %.4f; its end seen minus said %.0f +- %.0f min'%(d,ee,T[102][0],(T[102][0]-d)*1440,np.hypot(ee*1440,max(T[102][1],er[102]))))
        else: P,CC=p,C
    for n in (49,50,51,52):
        t=P[0]+n*P[1]; e=np.sqrt(CC[0,0]+n*n*CC[1,1]+2*n*CC[0,1]); l=clock.corr(np.array([t+2457000]),223.731888,-50.391378)[0]; d=dt.datetime(2000,1,1,12)+dt.timedelta(days=float(t+2457000-l-69.184/86400)-2451545); g=dt.datetime(2000,1,1,12)+dt.timedelta(days=float(t+2457000)-2451545); print('dip %d BJD_TDB %.4f +- %.4f (%.0f min) = %s UTC on Earth (%s without the sun correction)'%(n,t+2457000,e,e*1440,d.strftime('%Y-%m-%d %H:%M'),g.strftime('%Y-%m-%d %H:%M')))
    o=np.load('d/orb.npy'); Pq,Tp,h,kk=o[:4]; ec=h*h+kk*kk; w=np.arctan2(kk,h)
    def at(nu): E=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(nu/2)); return Tp+Pq*(E-ec*np.sin(E))/2/np.pi
    a,bb=at(np.pi/2-w),at(1.5*np.pi-w); ph=((bb-a)/Pq)%1; print('second dip expected at %.3f of the orbit after the first'%ph); V=[]
    for s in F.N:
        z=np.load(f'd/lc_{s}.npz'); ok=z['q']==0; t,y=z['t'][ok],z['mid'][ok]
        for n in range(-60,45):
            c=P[0]+(n+ph)*P[1]; x=t-c; i=np.abs(x)<.13; u=(np.abs(x)>.3)&(np.abs(x)<.8)
            if i.sum()*np.median(np.diff(t))>.2 and min((x[u]<0).sum(),(x[u]>0).sum())*np.median(np.diff(t))>.25: q=np.polyfit(x[u],y[u],2); d=1e6*(1-(y[i]/np.polyval(q,x[i])).mean()); V.append(d); print('   S%d at %.2f: depth %.0f ppm'%(s,c,d))
