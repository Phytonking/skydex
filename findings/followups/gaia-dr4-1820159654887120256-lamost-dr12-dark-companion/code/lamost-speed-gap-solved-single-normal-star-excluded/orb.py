"""My own orbit from the 89 Gaia passes and 28 Gaia speeds: speeds alone, sky positions alone with speeds, and how much companion light fits."""
import csv,numpy as np
import jf
from jf import *
from multiprocessing import Pool
k='t';jf.S[k]=('1820159654887120256',1.91,2.0,3.0)
g=next(csv.DictReader(open('d/gaia_source.csv')));jf.G4='d/gaia_source.csv'
d=load(k);d['zp']=float(0)            # parallax used as measured; zero point tried below
def circ(P,t,v,s,e=0,w=0,T=0):
    A=np.c_[np.ones(len(t)),np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P)]/s[:,None];p,_,_,_=np.linalg.lstsq(A,v/s,rcond=None);r=v/s-A@p;return r@r,p,np.linalg.inv(A.T@A)
if __name__=='__main__':
    t,v,s=d['tv'],d['v'],d['sv'];Y=365.25;Ps=np.arange(700,1600,1.)/Y;c=np.array([circ(P,t,v,s)[0] for P in Ps]);P=Ps[c.argmin()];c0,p,C=circ(P,t,v,s);K=np.hypot(*p[1:]);J=np.r_[0,p[1:]/K];eK=(J@C@J)**.5
    ok=Ps[c<c.min()+1]*Y;print(f'speeds only, round orbit: {len(t)} speeds, P {P*Y:.0f} ({ok.min():.0f}-{ok.max():.0f}) d, K {K:.2f}+-{eK:.2f}, mean {p[0]:.2f}, chi2 {c0:.1f}; mass function {1.0361e-7*K**3*P*Y:.3f}; no orbit chi2 {(((v-np.average(v,weights=s**-2))/s)**2).sum():.0f}')
    # LAMOST night: 19 Oct 2022 18:52 UT
    tl=(2459872.2867-2457936.875)/Y
    rng=np.random.default_rng(3);pr=[]
    for _ in range(1000):
        vv=v+rng.normal(0,s);cc=[circ(x,t,vv,s)[0] for x in Ps[abs(Ps-P)<.25][::4]];x=Ps[abs(Ps-P)<.25][::4][np.argmin(cc)];q=circ(x,t,vv,s)[1];pr.append(q@[1,np.cos(2*np.pi*tl/x),np.sin(2*np.pi*tl/x)])
    print('speed expected on the LAMOST night, speeds only: %.1f +- %.1f'%(np.mean(pr),np.std(pr)))
    G=[[np.log(3.),e,T,w,O,ci,2.] for e in(.02,.1) for T in np.arange(0,3,.75) for w in(0,1.57,3.14,4.7) for O in(2.7,5.85) for ci in(-.23,.23)]
    b=min((fit(d,1.91,[q],nf=60) for q in G[::3]),key=lambda b:b[0]);q=noise(d,b[1],1.91);b=fit(d,1.91,[q]);q=b[1];r1,r2,pp,gg,K=solve(q,d,1.91)
    print(f"joint: passes {len(r1)}, extra noise {d['ja']:.3f} mas {d['jv']:.2f} km/s, chi2 {b[0]:.1f}, P {np.exp(q[0])*Y:.1f} e {q[1]:.3f} incl {np.degrees(np.arccos(q[5])):.2f} K {K:.2f} parallax {pp[4]:.4f} M2 {q[6]:.3f} mean speed {gg:.2f}")
    X=dict(d);
    for zp in(0,.048):
        d['zp']=zp;print('parallax zero point',zp,'chi2 change / K / M2 against size ratio of the light path (1 = dark):',' '.join('%.2f:%+.1f/%.2f/%.2f'%(B,x[0]-b[0],solve(x[1],d,1.91,B)[4],x[1][6]) for B in(.7,.8,.9,.95,1,1.05,1.1,1.2) for x in[fit(d,1.91,[q],beta=B)]))
    d['zp']=0
    f=lambda q:np.r_[solve(q,d,1.91)[:2]];r=least_squares(f,q,x_scale=[.05,.05,.2,.2,.1,.05,.1]);Cq=np.linalg.pinv(r.jac.T@r.jac);ps=[]
    for z in rng.multivariate_normal(q,Cq,400):
        z[1]=abs(z[1]);_,_,_,g_,K_=solve(z,d,1.91);D=dict(d,tv=np.array([tl]));ps.append(g_+model(z,D,1.91)[1][0])
    print('speed expected on the LAMOST night, joint: %.1f +- %.1f'%(model(q,dict(d,tv=np.array([tl])),1.91)[1][0]+gg,np.std(ps)),'errors P %.1f d e %.3f M2 %.3f'%(Cq[0,0]**.5*np.exp(q[0])*Y,Cq[1,1]**.5,Cq[6,6]**.5))
    w=csv.writer(open('c_rv.csv','w'));w.writerow(['btjd','v']);w.writerows([[round(a*Y+936.875,2),round(x,2)] for a,x in zip(d['tv'],d['v'])])
    tt=np.linspace(-60,3100,300);w=csv.writer(open('c_model.csv','w'));w.writerow(['btjd','v']);w.writerows([[round(a,1),round(x,2)] for a,x in zip(tt,model(q,dict(d,tv=(tt-936.875)/Y),1.91)[1]+gg)])
