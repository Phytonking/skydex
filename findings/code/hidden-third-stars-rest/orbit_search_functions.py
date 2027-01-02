import sys,json,math,os,csv,numpy as np; sys.path[:0]=['lib','wgh','hvy']; import orbit as O; csv.field_size_limit(10**9)
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor as X
def rows(i):
    for d in('wgh/ep','hvy/ep','wob/ep','orp/ep','tri/ep','tr2/ep','tr3/ep','tr4/ep','dk/ep'):
        p=f'{d}/{i}_EPOCH_ASTROMETRY.csv'
        if os.path.exists(p): return list(csv.DictReader(open(p)))
def rob(M,y,s):
    w=1/s
    for _ in range(4): r=y-M@O.lsq(M,y,w)[0]; w=1/s/np.sqrt(np.maximum(1,np.abs(r)/s/3))
    return O.lsq(M,y,w)[0],r
cost=lambda r,s:float(np.sum(np.minimum((r/s)**2,16)))
def fit(d,s,order=1,span=None):
    y=d['y']; B=O.base(d,order); w=1/s; Q,_=np.linalg.qr(B*w[:,None]); r0=y*w; r0=r0-Q@(Q.T@r0); sp=np.ptp(d['t']); H=[]
    for f in np.arange(1/12,1/.1,1/(8*sp)):
        for e in(0,.3,.6,.8):
            for T in(np.arange(0,1,1/(10 if e<.7 else 20)) if e else[0]):
                M=O.orbit_cols(d,1/f,e,T/f)*w[:,None]; M=M-Q@(Q.T@M); p,*_=np.linalg.lstsq(M,r0,rcond=None); H.append((float(np.sum(np.minimum((r0-M@p)**2,16))),f,e,T))
    H.sort(); pk=[]
    for h in H:
        if all(abs(h[1]-q[1])>.5/sp*.8 for q in pk): pk.append(h)
        if len(pk)>7: break
    out=[]
    D=lambda q:np.hstack([B,O.orbit_cols(d,math.exp(q[0]),q[1],q[2]*math.exp(q[0]))])
    for h in pk:
        q0=[math.log(1/h[1]),max(h[2],.05),h[3]]
        def res(q): M=D(q); c,r=rob(M,y,s); return np.clip(r/s,-4,4)
        try: z=least_squares(res,q0,bounds=([math.log(.09),0,-1],[math.log(25),.95,2]),x_scale=[.05,.1,.1],max_nfev=60)
        except Exception: continue
        c,r=rob(D(z.x),y,s); out.append((cost(r,s),math.exp(z.x[0]),float(z.x[1]),float(z.x[2]),c.tolist()))
    out.sort(key=lambda o:o[0]); return out
def one(o):
    try: d=O.reduce_epochs(rows(o['id']))
    except Exception: d=None
    if d is None or len(d['t'])<18: return dict(o,n=0)
    n=len(d['t']); fl=.06; 
    for _ in range(12):   # noise floor set by best orbit fit
        s=np.hypot(d['s'],fl); F=fit(d,s) if _ in(0,) else F; 
        M=np.hstack([O.base(d,1),O.orbit_cols(d,F[0][1],F[0][2],F[0][3]*F[0][1])]); c,r=rob(M,d['y'],s)
        if cost(r,s)/(n-12)<1.1: break
        fl*=1.25
    F=fit(d,s); k=[cost(rob(O.base(d,q),d['y'],s)[1],s) for q in(1,2,3)]; b=F[0]; a,inc=O.campbell(*b[4][-4:]); alt=next((f for f in F[1:] if abs(math.log(f[1]/b[1]))>.15),None)
    plx=b[4][2]; au=a/plx; mf=au**3/b[1]**2; m=.05
    lo,hi=1e-5,50
    for _ in range(60):
        m=math.sqrt(lo*hi); lo,hi=(m,hi) if m**3/(o['m']+m)**2<mf else(lo,m)
    return dict(o,n=n,fl=fl,chi=b[0],chi1=k[0],chi2=k[1],chi3=k[2],P=b[1],e=b[2],a=a,inc=inc,plxf=plx,m2=m,span=float(np.ptp(d['t'])),Fz=((k[1]-b[0])/5)/(b[0]/(n-12)),Fj=((k[2]-b[0])/3)/(b[0]/(n-12)),alt=(alt[0],alt[1]) if alt else None)
if __name__=='__main__':
    L=json.load(open('wob/a.json')); seen=set(); J=[]
    for o in L:
        for i in(o['id'],):
            if i not in seen: seen.add(i); J.append(o)
    with X() as x: Z=list(x.map(one,J))
    json.dump(Z,open('wob/b.json','w'))
    print('no data',sum(z['n']==0 for z in Z)); Q=sorted([z for z in Z if z['n']],key=lambda z:-z['Fj'])
    for z in Q: 
        if z['Fz']>8: print(z['id'],z['k'],f"{1000/z['p']:.0f}pc sep{z['sep']:.0f} G{z['G']:.1f} M{z['M']:.1f} m{z['m']:.2f} n{z['n']} fl{z['fl']:.2f} Fc{z['Fz']:.0f} Fj{z['Fj']:.0f} P{z['P']:.2f} e{z['e']:.2f} a{z['a']:.2f} i{z['inc']:.0f} plx{z['plxf']:.2f}/{z['p']:.2f} m2 {z['m2']:.3f} chi {z['chi']:.0f} alt {z['alt'][0] if z['alt'] else 0:.0f}@{z['alt'][1] if z['alt'] else 0:.2f} jerk {z['chi3']:.0f}")
