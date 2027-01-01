"""EN TrA: Gaia's orbit against the interferometer (arXiv:2605.13445, arXiv:1909.03692): companion, disc plane, masses.  Errors: redrawn visits and speeds + quoted errors."""
import numpy as np,orb as O
from orb import *
from multiprocessing import Pool
z=np.load('orb.npz');q0,JA,JV=z['q'],float(z['JA']),float(z['JV']);PP=37.1;JP=4.0
MID=59281.                # middle of the 2021 nights (MJD 59267 to 59295); 2014: MJD 56786 and 56813
def one(s):
    r=np.random.default_rng(s);ia=np.arange(NA) if s==0 else np.sort(r.integers(0,NA,NA));iv=np.arange(NV) if s==0 else np.sort(r.integers(0,NV,NV));sv={k:O.OO[k] for k in O.OO}
    if s:O.OO={k:(v[0]+r.normal()*v[1],v[1]) for k,v in sv.items()}
    c,q=fit('avo',q0,ia,iv,JA,JP,PP);O.OO=sv;ra(q,ia,JA);o=[]
    for m in(MID,56799.7):x,y,l=sky(q,yr(m));o+=[x,y]
    return np.r_[q,ra.plx,o]
def ang(i1,n1,i2,n2):i1,n1,i2,n2=[np.radians(v) for v in(i1,n1,i2,n2)];return np.degrees(np.arccos(np.cos(i1)*np.cos(i2)+np.sin(i1)*np.sin(i2)*np.cos(n1-n2)))
pc=lambda v:'%.2f (%.2f to %.2f)'%(np.median(v),*np.percentile(v,[16,84]))
if __name__=='__main__':
    for u,p in(('v',None),('v',PP),('av',PP),('avo',PP)):
        jv=JV if p is None else JP
        for _ in range(3):
            c,x=best(u,[q0]+([] if 'a' in u else S0[::4]),np.arange(NA),np.arange(NV),JA,jv,p)
            if p:jv=jit(lambda j:rv(x,np.arange(NV),j,p),NV-5,np.linspace(0,12,121))
        print(u,'pulsation',p,'chi2 %.1f'%c,'noise %.1f'%jv,'P %.0f e %.3f w %.0f K %.2f'%(np.exp(x[0])*365.25,x[1],np.degrees(x[3])%360,x[7]))
    with Pool(9) as p:R=np.array(p.map(one,range(361),chunksize=8))
    b,R=R[0],R[1:];N=len(R);r=np.random.default_rng(5);tilt=np.degrees(np.arccos(R[:,5]));nod=np.degrees(R[:,4])%360;K=R[:,7];P=np.exp(R[:,0]);e=R[:,1];a1=K/KM*P*np.sqrt(1-e*e)/(2*np.pi)/np.sin(np.radians(tilt))
    print('tilt',pc(tilt),'node',pc(nod),'K',pc(K),'light orbit',pc(R[:,6]),'parallax',pc(R[:,8]),'star orbit au',pc(a1))
    X,Y=R[:,9],R[:,10];pr=np.hypot(X,Y);pa=np.degrees(np.arctan2(-X,-Y))%360
    sx,sy=-.70+r.normal(size=N)*.02,-1.65+r.normal(size=N)*.04;print('2021: companion expected at',pc(pa),'deg; seen at',pc(np.degrees(np.arctan2(sx,sy))%360),'| seen gap',pc(np.hypot(sx,sy)),'mas; star from centre of mass',pc(pr))
    dx,dy=1.04+r.normal(size=N)*.04,.94+r.normal(size=N)*.12;print('      star seen from the middle of the disc rim (image): %s mas at %s deg, expected from centre of mass %s'%(pc(np.hypot(dx,dy)),pc(np.degrees(np.arctan2(dx,dy))),pc(pa-180)))
    X4,Y4=R[:,11],R[:,12];x4=-.27+r.normal(size=N)*.115;y4=-.05+r.normal(size=N)*.065;print('2014: star expected at',pc(np.degrees(np.arctan2(X4,Y4))%360),'deg,',pc(np.hypot(X4,Y4)),'mas; seen at',pc(np.degrees(np.arctan2(x4,y4))%360),pc(np.hypot(x4,y4)))
    for n,i,si,pa_,sp in(('image 2021',50,3.5,37,6),('model 2021',58.9,1.2,32.5,1.8),('model 2014',52.7,8.5,13,8)):
        I=i+r.normal(size=N)*si;A=pa_+r.normal(size=N)*sp;print('disc',n,'angle to the orbit, north-west side far:',pc(ang(tilt,nod,180-I,A)),'| if it were near:',pc(ang(tilt,nod,I,A)))
    sep_true=lambda s:np.hypot(sx*(1+0*s),sy)
    print('masses from orbit sizes: gap error 0.05 and 0.20 mas; L = share of light from the companion')
    for sg in(.05,.2):
        for L in(0.,.02,.05,.09):
            g=1.79+r.normal(size=N)*sg;star=pr+L*g;f=star/g;ok=(f<.98);a=a1/f;M=a**3/P**2;m2=f*M;m1=M-m2
            print('  gap error %.2f L %.2f'%(sg,L),'ratio',pc((m2/m1)[ok]),'star',pc(m1[ok]),'companion',pc(m2[ok]))
    M1=.6;m=np.full(N,2.);
    for _ in range(80):m=(a1**3/P**2*(M1+m)**2)**(1/3)
    print('companion for a star of 0.6:',pc(m),'gap it needs (no light):',pc(pr*(1+.6/m)))
    for off in(0,.053):
        px=R[:,8]+off;L=(a1-R[:,6]/px);print('parallax +%.3f: light orbit'%off,pc(R[:,6]/px),'au; star minus light',pc(L))
    # share of light from size, with the parallax
    for off in(0,.053):
        px=R[:,8]+off+r.normal(size=N)*.01;g=(1.79+r.normal(size=N)*.1)/pr*R[:,6];a=g/px;L=(a1-R[:,6]/px)/a;M=a**3/P**2;m2=a1/a*M;print('all sizes, parallax +%.3f:'%off,'light of companion',pc(L),'star',pc(M-m2),'companion',pc(m2))
    t=np.linspace(0,1,121);f=lambda t:sky(b[:8],b[2]+t*np.exp(b[0]));k=1.79/np.hypot(b[9],b[10]);x,y,_=f(t)
    for n,x_,y_ in(('star',x,y),('comp',-(k-1)*x,-(k-1)*y),('seen_star',[b[9]],[b[10]]),('seen_comp',[b[9]-.70],[b[10]-1.65])):np.savetxt(f'c_{n}.csv',np.c_[x_,y_],delimiter=',',header='east,north',comments='',fmt='%.4f')
