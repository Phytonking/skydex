"""Three-body simulation of TIC 9458494: lateness of the eclipses from light travel time AND from the pull of star C, for many orbits allowed by spectra + positions, with any direction of the 6-d orbit."""
import sys,numpy as np
from multiprocessing import Pool
import joint3 as J
GM=.0002959122082856;CD=173.144632674;P1,T1=J.P1,J.T1
Z=np.load('ecl.npy');ec,eo,ee=Z[:,1].astype(int),Z[:,2],Z[:,3];JE=.7
CYC=np.arange(-428,125);W1=.0
def kepv(t,P,e,w,Tp,i,O,M):
    """relative position and velocity; z axis away from us"""
    a=(GM*M*(P/2/np.pi)**2)**(1/3);m=2*np.pi*((t-Tp)/P);E=m+e*np.sin(m)
    for _ in range(40):E=E-(E-e*np.sin(E)-m)/(1-e*np.cos(E))
    X=a*(np.cos(E)-e);Y=a*np.sqrt(1-e*e)*np.sin(E);n=2*np.pi/P;f=1-e*np.cos(E);VX=-a*n*np.sin(E)/f;VY=a*n*np.sqrt(1-e*e)*np.cos(E)/f
    def rot(x,y):u=x*np.cos(w)-y*np.sin(w);v=x*np.sin(w)+y*np.cos(w);return np.array([u*np.sin(O)+v*np.cos(O)*np.cos(i),u*np.cos(O)-v*np.sin(O)*np.cos(i),v*np.sin(i)])
    return rot(X,Y),rot(VX,VY)
def sim(p,pull=True):
    """p: arrays mA,mB,mC,P2,e2,w2(pair),T2,i2,i1,dO -> lateness (min) for all cycles, straight line NOT removed; and tilt of the 6-d orbit"""
    mA,mB,mC,P2,e2,w2,T2,i2,i1,dO=p;N=len(mA);t0=T1+CYC[0]*P1-2.;mp=mA+mB;M=mp+mC
    r,v=kepv(t0,P1,0*mA,0*mA,T1-.75*P1,i1,dO,mp)          # B relative to A, in front (angle 270) at T1
    R,V=kepv(t0,P2,e2,w2,T2,i2,0*mA,M)                     # pair relative to C
    h=.06;c=1/(2-2**(1/3));D=[c/2,(1-2**(1/3)*c)/2+0*c];c1=c;c0=1-2*c;ds=[c1/2,(c1+c0)/2,(c0+c1)/2,c1/2];ks=[c1,c0,c1]
    def acc(r,R):
        rA=R-mB/mp*r;rB=R+mA/mp*r;d3=lambda x:(x*x).sum(0)**-1.5;a=d3(rA);b=d3(rB);q=GM*mC
        ar=-GM*mp*r*d3(r);aR=-GM*M*(mA/mp*rA*a+mB/mp*rB*b)
        return (ar+q*(rA*a-rB*b),aR) if pull else (ar,-GM*M*R*d3(R))
    out=np.full((len(CYC),N),np.nan);k=np.zeros(N,int);t=t0;s0=(r[:2]*v[:2]).sum(0);z0=r[2].copy();n=int((CYC[-1]-CYC[0]+1.5)*P1/h);R0=R[2].copy();inc=[]
    for j in range(n):
        for a_,b_ in zip(ds[:3],ks):r=r+a_*h*v;R=R+a_*h*V;ar,aR=acc(r,R);v=v+b_*h*ar;V=V+b_*h*aR
        r=r+ds[3]*h*v;R=R+ds[3]*h*V;t+=h;s=(r[:2]*v[:2]).sum(0);x=(s0<0)&(s>=0)&(r[2]<0)
        if x.any():
            f=(s0/(s0-s))[x];tc=t-h+f*h;zz=(R0[x]+f*(R[2][x]-R0[x]))*mC[x]/M[x];i=np.round((tc-T1)/P1).astype(int)-CYC[0];g=(i>=0)&(i<len(CYC));w=np.where(x)[0][g];out[i[g],w]=((tc+zz/CD)[g]-T1-CYC[i[g]]*P1)*1440
        s0=s;R0=R[2].copy()
        if j in(50,n-1):L=np.cross(r.T,v.T);inc.append(np.degrees(np.arccos(L[:,2]/np.linalg.norm(L,axis=1))))
    return out,np.array(inc)
I=ec-CYC[0]
def chi(o):
    W=1/np.hypot(ee,JE);A=np.c_[np.ones(len(ec)),ec/100]*W[:,None];Q=np.linalg.qr(A)[0];y=(eo[:,None]-o[I])*W[:,None];y=y-Q@(Q.T@y);c=np.linalg.lstsq(A,(eo[:,None]-o[I])*W[:,None],rcond=None)[0];return (y*y).sum(0),c
def outer(s):
    """one orbit from redrawn spectra and positions"""
    r=np.random.default_rng(s);q=np.load('sp.npy');a,b=(None,None) if s==0 else (np.sort(r.integers(0,len(J.D),len(J.D))),np.sort(r.integers(0,J.NA,J.NA)));J.JA=.02;return J.fit('sa',q,sel=(a,None,b))[1]
def pack(Q,dO,i1):
    m=[];
    for q in Q:A,B,Cc,a=J.info(q);m.append((A,B,Cc))
    mA,mB,mC=np.array(m).T;s=np.where(np.arccos(Q[:,9])>0,1,1);return [mA,mB,mC,Q[:,7],np.hypot(Q[:,4],Q[:,5]),np.arctan2(Q[:,5],Q[:,4]),Q[:,6]*Q[:,7],np.arccos(Q[:,9]),i1,dO]
def job(s):
    r=np.random.default_rng(100+s);B=np.load('outer.npy');n=250;Q=B[r.integers(0,len(B),n)];dO=r.uniform(-np.pi,np.pi,n);i1=np.radians(90+r.uniform(-3,3,n));p=pack(Q,dO,i1);o,inc=sim(p);c,l=chi(o);return Q,dO,i1,o,c,l,inc
if __name__=='__main__':
    w=sys.argv[1]
    if w=='outer':
        c,j=J.best('sa',[np.r_[J.b[:7],402.47,O,ci,.12] for O in(0,1.5,3,4.5) for ci in(-.1,.1)]);np.save('sp.npy',j)
        with Pool(9) as p:R=np.array(p.map(outer,range(0,73),chunksize=2))
        np.save('outer.npy',R);I_=np.array([J.info(q) for q in R]);f=lambda v:'%.3f +- %.3f'%(np.median(v[1:]),v[1:].std())
        for n,v in zip(('A','B','C','gap'),I_.T):print(n,'best %.3f'%v[0],f(v))
        for n,v in zip('g KA Kpair KC h k T P2 node cosi light'.split(),R.T):print(n,'best %.3f'%v[0],f(v))
        print('e',f(np.hypot(R[:,4],R[:,5])))
    else:
        with Pool(9) as p:R=p.map(job,range(9))
        np.savez('dyn.npz',**{k:np.concatenate([x[i] for x in R],axis=-1 if i in(3,5,6) else 0) for i,k in enumerate('Q dO i1 o c l inc'.split())})
