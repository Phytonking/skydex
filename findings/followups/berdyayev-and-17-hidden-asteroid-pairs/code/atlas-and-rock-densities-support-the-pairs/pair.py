"""Two round bodies on a circle, lit by the Sun, seen from Earth: eclipses (shadow) and occultations. Fitted to the folded TESS 2018-19 curve.
Free: size ratio k, distance A=a/R1, height of Earth and Sun above the orbit plane, phase, brightness waves 1 and 2 per orbit (egg shapes). Touching pair (A=1+k) is the one-rock case.
Density of both = 3 pi A^3 / (G P^2 (1+k^3))."""
import csv,sys,numpy as np
from scipy.optimize import minimize
NF=600;i=np.arange(NF)+.5;z=1-2*i/NF;ph=np.pi*(1+5**.5)*i;N=np.column_stack([np.sqrt(1-z*z)*np.cos(ph),np.sqrt(1-z*z)*np.sin(ph),z])
NP=120;PH=(np.arange(NP)+.5)/NP
def vec(l,b):return np.array([np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)])
def soft(x,w):return np.clip(.5+x/w,0,1)
def flux(k,A,bo,bs,al):
    d=np.sqrt(max(al*al-(bo-bs)**2,0));o,s=vec(0,bo),vec(d,bs);mo,ms=N@o,N@s;g=(mo>0)&(ms>0);n=N[g];w=mo[g]*ms[g]/(mo[g]+ms[g])+.1*mo[g]*ms[g]
    th=2*np.pi*PH;lim=(1+k)/A*1.1+.02
    near=np.zeros(NP,bool)
    for l in(0,d):near|=abs(np.sin(th-l))<lim if lim<1 else True
    th=th[near];D=A*np.column_stack([np.cos(th),np.sin(th),0*th]);out=0
    for R,Ro,sg in((1.,k,1.),(k,1.,-1.)):
        v=1.
        for u in(o,s):
            # point p on this body, other body at sg*D: blocked when the ray p+t*u passes within Ro
            q=sg*D[:,None,:]-R*n[None,:,:];t=q@u;dist=np.sqrt(np.maximum((q*q).sum(2)-t*t,0));v=v*(1-soft(Ro-dist,.06*Ro)*(t>0))
        out=out+R*R*(v*w).sum(1)
    r=np.ones(NP);r[near]=out/((1+k*k)*w.sum());return r
def fold(n,P,spin=0,wave=6):
    d=np.genfromtxt(f'd/{n}.lc');d=d[np.isfinite(d[:,4])&(d[:,9]==0)];t=(d[:,1]-d[0,1]-.0057755*(d[:,10]-d[0,10]))*24;y=d[:,4]-5*np.log10(d[:,10]*d[:,11]);al=np.median(d[:,12]);f=10**(-.4*(y-np.median(y)));x=2*(t-t.min())/np.ptp(t)-1
    M=[x**j for j in range(4)];nt=len(M)
    def four(P,m):return [h(2*np.pi*j*t/P) for j in range(1,m+1) for h in(np.cos,np.sin)]
    M=np.column_stack(M+four(P,10)+(four(spin,3) if spin else []));w=(np.abs(f-1)<.8).astype(float)
    for _ in range(6):c=np.linalg.lstsq(M*w[:,None],f*w,rcond=None)[0];r=f-M@c;s=1.4826*np.median(abs(r[w>0]));w=(abs(r)<4*s).astype(float)
    tr=M[:,:4]@c[:4];g=f-(M[:,nt+20:]@c[nt+20:] if spin else 0);g=g/tr;g=g[w>0];p=(t[w>0]/P)%1;b=(p*NP).astype(int);F=np.full(NP,np.nan);E=np.full(NP,np.nan)
    for j in range(NP):
        q=g[b==j]
        if len(q)>2:F[j]=np.median(q);E[j]=1.25*1.4826*np.median(abs(q-np.median(q)))/np.sqrt(len(q))
    E=np.hypot(np.nanmax([E,np.full(NP,np.nanmedian(E))*.7],axis=0),.01);return F,E,np.radians(al),np.ptp(t)/P,s
def smooth(m,P):
    k=max(1,round(.5/P*NP));return np.convolve(np.r_[m[-9:],m,m[:9]],np.ones(k)/k,'same')[9:-9] if k>1 else m
def model(q,al,P,F,E,touch):
    k=np.clip(q[0],.15,1);A=1+k+(0 if touch else abs(q[1]));bo=q[2];bs=np.clip(q[3],bo-al,bo+al);m=smooth(flux(k,A,bo,bs,al),P);m=np.interp((PH-q[4])%1,np.r_[PH-1,PH,PH+1],np.r_[m,m,m])
    # both time directions are allowed through the sign of q[5]
    if q[5]<0:m=m[::-1]
    c=2*np.pi*PH;X=np.column_stack([m]+[m*h for h in(np.cos(c),np.sin(c),np.cos(2*c),np.sin(2*c))]);g=np.isfinite(F)&np.isfinite(E);co=np.linalg.lstsq(X[g]/E[g,None],F[g]/E[g],rcond=None)[0];y=X@co;pen=0
    am=np.hypot(co[3],co[4])/co[0];pen+=(max(am-.30,0)/.02)**2+(max(np.hypot(co[1],co[2])/co[0]-.15,0)/.02)**2;return np.sum(((F-y)[g]/E[g])**2)+pen+(max(abs(q[2])-.9,0)/.02)**2,y,am,k,A
def start(F,E,al,P,touch):
    """full grid of shapes and phases; waves solved directly; best few kept"""
    g=np.isfinite(F)&np.isfinite(E);c=2*np.pi*PH;H=np.column_stack([0*c+1,np.cos(c),np.sin(c),np.cos(2*c),np.sin(2*c)]);H=H/E[:,None];H[~g]=0;y=np.where(g,np.nan_to_num(F)/np.nan_to_num(E,nan=1),0);S=[]
    for k in(.25,.4,.55,.7,.85,1.):
        for A in((1+k,) if touch else 1+k+np.array([.15,.5,.9,1.4,2,2.7,3.5,4.5,6,8])):
            bm=min((1+k)/A,.9)
            for bo in(0,.3*bm,.6*bm,.85*bm):
                for bs in {0.,np.clip(bo-al,-9,bo),bo}:
                    if abs(bo-bs)>al:continue
                    m=smooth(flux(k,A,bo,bs,al),P)
                    for sg in(1,-1):
                        mm=m if sg>0 else m[::-1]
                        for j in range(0,NP,2):
                            X=H*(np.roll(mm,j)[:,None]);N=X.T@X;v=X.T@y;co=np.linalg.solve(N+1e-9*np.eye(5),v);am=np.hypot(co[3],co[4])/co[0]
                            if am>.32 or np.hypot(co[1],co[2])/co[0]>.17:continue
                            S.append((y@y-v@co,k,A-1-k,bo,bs,(j/NP if sg>0 else (-j/NP)%1),sg))
    S.sort();o=[]
    for q in S:
        if all(abs(q[1]-p[1])+abs(q[2]-p[2])>.3 for p in o):o.append(q)
        if len(o)==(3 if touch else 5):break
    return [(q[0],np.array(q[1:])) for q in o]
def fit(F,E,al,P,touch):
    o=[]
    for c,q in start(F,E,al,P,touch):
        f=lambda z:model(np.r_[z,q[5]],al,P,F,E,touch)[0];x=q[:5];r=minimize(f,x,method='Nelder-Mead',options=dict(initial_simplex=np.vstack([x]+[x+np.eye(5)[j]*d for j,d in enumerate([-.08,.4,.05,.05,.01])]),maxfev=260,xatol=1e-3,fatol=.05));o.append((r.fun,np.r_[r.x,q[5]],c))
    return min(o,key=lambda z:z[0])[:2]
def polish(F,E,al,P,B):
    o=[]
    for c,q in B:
        x=q[:5];f=lambda z:model(np.r_[z,q[5]],al,P,F,E,False)[0];r=minimize(f,x,method='Nelder-Mead',options=dict(maxfev=350,initial_simplex=np.vstack([x]+[x+np.eye(5)[j]*d for j,d in enumerate([-.1,.6,.05,.05,.01])])));o.append((r.fun,np.r_[r.x,q[5]]))
    return min(o,key=lambda z:z[0])
def dens(k,A,P):return 3*np.pi*A**3/(6.674e-11*(P*3600)**2*(1+k**3))
def run(a):
    n,P,sp=a;F,E,al,nt,s=fold(n,P,sp);g=np.isfinite(F).sum();c=fit(F,E,al,P,True);b=polish(F,E,al,P,[fit(F,E,al,P,False),(c[0],np.r_[c[1][0],.05,c[1][2:]])]);_,y,am,k,A=model(b[1],al,P,F,E,False);_,y2,am2,_,_=model(c[1],al,P,F,E,True)
    # width range of A: scan
    R=[];G=np.r_[np.arange(2.1,6,.5),6.1,7.1,8.1,10.1];j0=abs(G-A).argmin()
    for side in(range(j0,len(G)),range(j0-1,-1,-1)):
        q=np.delete(b[1][:5],1)
        for j in side:
            A0=G[j];f=lambda z:model(np.r_[z[0],max(A0-1-np.clip(z[0],.15,1),0),z[1:],b[1][5]],al,P,F,E,False)[0];r=minimize(f,q,method='Nelder-Mead',options=dict(maxfev=130,initial_simplex=np.vstack([q,q+np.diag([-.08,.05,.05,.01])])));q=r.x;k0=np.clip(r.x[0],.15,1);R.append((max(A0,1+k0),r.fun,dens(k0,max(A0,1+k0),P)))
    R.append((A,b[0],dens(k,A,P)));R=np.array(R);sc=max(b[0]/(g-10),1);ok=R[:,1]<min(b[0],R[:,1].min())+4*sc
    np.savetxt(f'c_{n}.csv',np.column_stack([PH,F,y,y2]),delimiter=',',header='phase,tess,pair,touching',comments='',fmt='%.4f');return f"{n} P {P} phase angle {np.degrees(al):.1f} turns {nt:.1f} bins {g} | pair chi2 {b[0]:.0f} k {k:.2f} a/R1 {A:.2f} waves {am:.2f} density {dens(k,A,P):.0f} (range {R[ok,2].min():.0f}-{R[ok,2].max():.0f}, a/R1 {R[ok,0].min()}-{R[ok,0].max()}) kg/m3 | touching chi2 {c[0]:.0f} waves {am2:.2f} | worse by {(c[0]-b[0])/sc:.1f} (scaled)"
if __name__=='__main__':
    T=[(r['number'],float(r['orbit_h']),float(r['fast_spin_h'] or 0)) for r in csv.DictReader(open('entry/pairs.csv')) if r['grade']!='possible']+[('6562',31.19,0)]
    if len(sys.argv)>1:T=[(r['number'],float(r['orbit_h']),0) for r in csv.DictReader(open('ctl.csv'))]
    from multiprocessing import Pool
    with Pool(9) as p:
        for o in p.imap(run,T,chunksize=1):print(o,flush=True)
