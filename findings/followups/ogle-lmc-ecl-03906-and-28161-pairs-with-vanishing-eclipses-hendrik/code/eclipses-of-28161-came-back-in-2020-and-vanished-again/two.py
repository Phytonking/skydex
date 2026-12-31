"""Two eclipsing pairs in one point of light: shapes of both from OGLE I band in years when both eclipse, then their size (in % of those years) in any other block"""
import sys,numpy as np
S={'06595':dict(P=(1.13134875,2.64970858),ref=(7000,10500),w=(.012,.010),G=16.2),
   '28161':dict(P=(1.0336295,3.033453),ref=(5200,6500),w=(.016,.012),G=16.12),
   '03906':dict(P=(10.6361781,9.9281578),ref=(3000,6400),w=(.010,.010),G=16.72),
   '17989':dict(P=(0.86846604,2.90945511),ref=(5200,6800),w=(.016,.013),G=17.95)}
NB=100; G=(np.arange(NB)+.5)/NB
def ogle(n,b='I'):
    T=[];Y=[];E=[]
    for v in '34':
        try: a=np.loadtxt(f'd/ogle{v}_{b}_{n}.dat',ndmin=2).T
        except OSError: continue
        t=a[0]-2450000 if a[0][0]>2e6 else a[0]; y=a[1]-np.median(a[1]); k=y>-.12; T.append(t[k]);Y.append(y[k]);E.append(a[2][k])
    return map(np.concatenate,(T,Y,E))
def prof(p,v,w,floor):
    o=np.zeros(NB)
    for i,g in enumerate(G):
        k=np.abs((p-g+.5)%1-.5)<w
        if k.sum()>2: o[i]=np.median(v[k])
    o=o-np.percentile(o,25); return np.where(o<floor,0,o)
def at(sh,t,P,d=0): return np.interp(((t-6000-d)/P)%1,G,sh,period=1)
def shapes(n):
    s=S[n]; t,y,e=ogle(n); k=(t>s['ref'][0])&(t<s['ref'][1]); t,y=t[k],y[k]; a=b=np.zeros(NB); fl=(.015,.025) if s['G']<17 else (.03,.03)
    for _ in range(15):
        ra=y-at(b,t,s['P'][1]); a=prof(((t-6000)/s['P'][0])%1,ra-np.median(ra),s['w'][0],fl[0]); rb=y-at(a,t,s['P'][0]); b=prof(((t-6000)/s['P'][1])%1,rb-np.median(rb),s['w'][1],fl[1])
    return a,b
def amp(t,y,e,a,b,P,da=0,db=0):
    M=np.c_[np.ones(len(t)),at(a,t,P[0],da),at(b,t,P[1],db)]; w=np.ones(len(t))
    for _ in range(10): c=np.linalg.lstsq(M*w[:,None],y*w,rcond=None)[0]; r=y-M@c; s=max(1.4826*np.median(np.abs(r)),1e-4); w=1/np.sqrt(1+(r/2.5/s)**2)
    C=np.linalg.pinv((M*w[:,None]).T@(M*w[:,None])); return c,np.sqrt(np.diag(C))*s*1.1,s,r
YR={'06595':(2001.6,2005.6,2009.6,2011.6,2012.6,2013.6,2014.6,2016.6,2018.6,2020.7,2025),'28161':(2010,2011.6,2012.6,2013.6,2014.6,2016.6,2018.6,2021,2025),'03906':(2001.6,2003.6,2005.6,2007.6,2009.6,2011.6,2012.6,2014.6,2016.6,2018.6,2025),'17989':(2001.6,2003.6,2005.6,2007.6,2009.6,2010.9,2011.9,2012.9,2014.6,2016.6,2018.6,2021,2025)}
if __name__=='__main__':
    for n in sys.argv[1:] or S:
        a,b=shapes(n); s=S[n]; P=s['P']; t,y,e=ogle(n); yr=1995.8+t/365.25; g=np.random.default_rng(1); print(n,'deepest shape: pair 1 %.3f, pair 2 %.3f mag; dips of pair 2 at phases'%(a.max(),b.max()),G[(b>np.roll(b,1))&(b>=np.roll(b,-1))&(b>.4*b.max())],'width share %.2f'%(b>0).mean())
        for lo,hi in zip(YR[n][:-1],YR[n][1:]):
            k=(yr>=lo)&(yr<hi)
            if k.sum()<15: continue
            c,E,sd,r=amp(t[k],y[k],e[k],a,b,P); W=np.array([[amp(t[k],y[k],e[k],a,b,P,x*P[0],0)[0][1],amp(t[k],y[k],e[k],a,b,P,0,z*P[1])[0][2]] for x,z in zip(g.uniform(.12,.38,20),g.uniform(.1,.9,20))]); inn=[(at(q,t[k],p)>.4*q.max()).sum() for q,p in zip((a,b),P)]
            print('  %.1f-%.1f n %4d | pair 1 %4.0f+-%2.0f%% (%d in eclipse) | pair 2 %4.0f+-%2.0f%% (%d), wrong clock %3.0f+-%2.0f%% | scatter %.3f'%(lo,hi,k.sum(),100*c[1],100*E[1],inn[0],100*c[2],100*E[2],inn[1],100*W[:,1].mean(),100*W[:,1].std(),sd))
