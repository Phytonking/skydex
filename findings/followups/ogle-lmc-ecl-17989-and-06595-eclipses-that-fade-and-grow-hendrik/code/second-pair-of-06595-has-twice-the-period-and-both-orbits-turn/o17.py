"""17989, pair 2 (2.90945511 d): dips that move? Pair 1 (0.868 d) is taken out with a free size in each block of years, then the same swinging and turning orbit is fitted. Controls: no turn, light shuffled within blocks."""
import csv,numpy as np,two,orb06 as O
from scipy.optimize import least_squares
from multiprocessing import Pool
P1,P2=two.S['17989']['P']; a,b=two.shapes('17989'); t,y,e=two.ogle('17989'); yr=1995.8+t/365.25; f=lambda z:-100*(1-10**(-.4*z)); mad=O.K.mad
B=[2001,2003,2005,2007,2009.65,2010.9,2011.6,2012.6,2014.6,2016.6,2018.6,2020.5,2026]; G=np.digitize(yr,B); r=np.zeros(len(t)); s=np.zeros(len(t)); A1=[]
def sh(x): return np.interp(((x-6000)/P1)%1,two.G,a,period=1)
def take(k,x,v):
    X=np.c_[np.ones(k.sum()),sh(x[k])]; w=np.ones(k.sum())
    for _ in range(12): c=np.linalg.lstsq(X*w[:,None],v[k]*w,rcond=None)[0]; z=v[k]-X@c; sd=mad(z); w=1/np.sqrt(1+(z/2.5/sd)**2)
    er=np.linalg.pinv((X*w[:,None]).T@(X*w[:,None]))[1,1]**.5*sd; return f(z-np.median(z)),sd*92,c[1],er
for g in np.unique(G):
    k=G==g; r[k],s[k],c,er=take(k,t,y); A1.append((np.median(yr[k]),k.sum(),100*c,100*er))
q=[]
for l in csv.DictReader(open('d/EP_4658473644116390144.csv')):
    try: v=(float(l['g_obs_time'])-1802.5+7000,float(l['g_mag']))
    except ValueError: continue
    if np.isfinite(v[1]): q.append(v)
gt,gm=np.array(q).T; k=np.ones(len(gt),bool); gr,gs,gc,ge=take(k,gt,gm-np.median(gm))
O.P0=P2; O.T=np.r_[t,gt]; O.R=np.r_[r,gr]; O.E=np.r_[s,np.full(len(gt),gs)]; O.IS=np.r_[np.unique(G,return_inverse=True)[1],np.full(len(gt),len(np.unique(G)))]; O.X=(O.T-9000)/365.25; O.LO[1]=P2-.004; O.HI[1]=P2+.004; O.LO[2:4]=.06; O.HI[2:4]=.35; R0=O.R.copy()
def start(s):
    p=O.start(s); g=np.random.default_rng(s+7); p[1]=P2+g.normal(0,2e-4); p[2:4]=g.uniform(.1,.22,2); p[0]=g.uniform(-np.pi,np.pi); p[8]=g.uniform(-1,1); return p
def fit(p,turn=True):
    if turn: return O.fit(np.clip(p,O.LO+1e-6,O.HI-1e-6),45)
    fr=[i for i in range(13) if i!=8]; p=np.clip(p,O.LO+1e-6,O.HI-1e-6); p[8]=0
    def g(v): z=p.copy(); z[fr]=v; return O.res(z)
    try: u=least_squares(g,p[fr],bounds=(O.LO[fr],O.HI[fr]),x_scale=O.XS[fr],loss='cauchy',f_scale=3,max_nfev=45); p[fr]=u.x; return 2*u.cost,p
    except Exception: return 9e9,p
def job(a):
    s,turn,shuf=a
    if shuf>=0:
        g=np.random.default_rng(shuf); O.R=R0.copy()
        for i in np.unique(O.IS): k=np.flatnonzero(O.IS==i); O.R[k]=O.R[g.permutation(k)]
    else: O.R=R0
    return (turn,shuf)+tuple(fit(start(s),turn))
if __name__=='__main__':
    print('pair 1, size in %% of its 2009.8-2014.4 shape (max %.3f mag)'%a.max(),' | '.join('%.1f: %.0f+-%.0f (%d)'%(v[0],v[2],v[3],v[1]) for v in A1),'| Gaia 2014.7-2020: %.0f+-%.0f (%d)'%(100*gc,100*ge,len(gt)))
    J=[(s,True,-1) for s in range(135)]+[(s,False,-1) for s in range(63)]
    with Pool(9) as p: Z=p.map(job,J,chunksize=1)
    z=O.res(np.r_[0,P2,.06,.06,1,1e-9,0,0,0,1.2,0,9,0]); print('points',len(O.T),'no eclipses %.1f'%(9*np.log1p((z/3)**2).sum()))
    for tr in (True,False):
        y_=sorted([v for v in Z if v[0]==tr],key=lambda v:v[2]); print('turn free' if tr else 'no turn')
        for v in y_[:6]: print('  %.1f'%v[2],' '.join('%s=%.4g'%w for w in zip(O.NM,v[3])))
        if tr: np.save('d/o17.npy',np.array([np.r_[v[2],v[3]] for v in y_[:40]]))
