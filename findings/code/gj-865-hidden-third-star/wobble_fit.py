import sys; sys.path[:0]=['lib','wgh','hvy']; import numpy as np,math,orbit as O; from f import rows; from scipy.optimize import least_squares
i='6525562963521761152'; d=O.reduce_epochs(rows(i)); y=d['y']; B=O.base(d,3); s=np.hypot(d['s'],.08)
def go(P0,ecap):
    b=None; D=lambda q:np.hstack([B,O.orbit_cols(d,np.exp(q[0]),q[1],q[2]*np.exp(q[0]))])
    def res(q):
        M=D(q); w=1/s; 
        for _ in range(4): r=(y-M@O.lsq(M,y,w)[0]); w=1/np.hypot(s,np.maximum(np.abs(r)-4*s,0)*3)
        return np.clip(r/s,-6,6)
    for p in np.linspace(P0*.993,P0*1.007,7):
        for e in(.1,.3,.5):
            if e>ecap: continue
            for T in np.arange(0,1,.125):
                z=least_squares(res,[math.log(p/365.25),e,T],bounds=([math.log(P0*.98/365.25),0,-1],[math.log(P0*1.02/365.25),ecap,2]),x_scale=[.001,.1,.1])
                if b is None or z.cost<b.cost: b=z
    q=b.x; M=D(q); r=res(q)*s; g=np.abs(r)<.45; c,_=O.lsq(M[g],y[g],1/s[g]); a,inc=O.campbell(*c[-4:]); print(f"P0 {P0} ecap {ecap}: P {np.exp(q[0])*365.25:.3f} e {q[1]:.3f} a {a:.2f} incl {inc:.0f} plx {c[2]:.3f} chi2 {2*b.cost:.1f} big residuals {[round(float(x),2) for x in r[~g]]} rms {np.std(r[g]):.3f}")
for P0 in(26.75,54.3,20.84,13.0,41.44): 
    for ec in(.3,.6,.9): go(P0,ec)
