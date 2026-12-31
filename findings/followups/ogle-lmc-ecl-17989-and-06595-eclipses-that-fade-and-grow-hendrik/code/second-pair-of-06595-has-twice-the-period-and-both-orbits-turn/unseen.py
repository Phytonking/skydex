"""06595: TESS (2018-2025) and MACHO (1992-2000), not used in the orbit fit"""
import sys; sys.argv=['x','06595']
import glob,numpy as np,orb06 as O,lc28 as L
from multiprocessing import Pool
mad=lambda v:1.4826*np.median(np.abs(v-np.median(v)))
def macho(n=41):
    q=[l.split(';') for l in open(f'd/macho_{n}.txt')]; out=[]
    for c,s in ((9,10),(24,25)):
        v=np.array([(float(x[4])+.5-50000,float(x[c]),float(x[s]),x[6]=='W') for x in q]); v=v[(v[:,1]>-90)&(v[:,2]>0)&(v[:,2]<.1)]; t,y,e,W=v.T; y=y-np.median(y)
        A=np.c_[W==1,W==0,O.K.Q.lin((t-6000)/O.K.P1,30)].astype(float); w=np.ones(len(t))
        for _ in range(12): X=A*w[:,None]**2; b=np.linalg.solve(X.T@A+1e-3*np.eye(A.shape[1]),X.T@y); r=y-A@b; s=mad(r); w=1/np.sqrt(1+(r/2.5/s)**2)
        print('   MACHO star',n,'points',len(t),'years %.1f-%.1f scatter %.3f; pair 1 depth %.2f mag'%(1995.8+t.min()/365.25,1995.8+t.max()/365.25,s,np.ptp(b[2:]))); out.append((t,-100*(1-10**(-.4*r)),np.full(len(t),s*92)))
    T=np.unique(np.round(np.concatenate([o[0] for o in out]),4)); R=np.zeros(len(T)); S=np.zeros(len(T))
    for t,r,e in out: i=np.searchsorted(T,np.round(t,4)); np.add.at(R,i,r/e**2); np.add.at(S,i,1/e**2)
    return T,R/S
def size(t,r,s,G,q,d=0):
    """size of the predicted eclipses, 1 = as predicted; offset free for each group"""
    m=O.model(np.r_[q[0]+2*np.pi*d,q[1:]],(t-9000)/365.25); u=np.unique(G,return_inverse=True)[1]; X=np.c_[np.eye(u.max()+1)[u],m]; w=np.ones(len(t))
    for _ in range(10): c=np.linalg.lstsq(X*w[:,None],r*w,rcond=None)[0]; z=r-X@c; w=1/(1+(z/s/3)**2)
    C=np.linalg.pinv((X*w[:,None]/np.atleast_1d(s*np.ones(len(t)))[:,None]).T@(X*w[:,None]/np.atleast_1d(s*np.ones(len(t)))[:,None])); return c[-1],C[-1,-1]**.5
if __name__=='__main__':
    q=np.load('d/best06.npy'); A=np.load('d/alt.npy')
    with Pool(9) as p: Z=sorted([r for r in p.starmap(L.res,[(f,None) for f in sorted(glob.glob('d/tc_06595_*/*.fits'))]) if r and 8<r[3]<20],key=lambda r:r[0])
    t=np.concatenate([r[1] for r in Z]); y=np.concatenate([r[2]-r[4] for r in Z]); s=np.concatenate([np.full(len(r[1]),r[3]) for r in Z]); G=np.concatenate([np.full(len(r[1]),r[0]) for r in Z]); k=np.abs(y)<200; t,y,s,G=t[k],y[k],s[k],G[k]; np.savez('d/tess06.npz',t=t,y=y,s=s,G=G)
    print('TESS sectors',len(Z),'points',len(t),'years %.1f-%.1f'%(1995.8+t.min()/365.25,1995.8+t.max()/365.25)); sh=np.linspace(0,1,81)[:-1]; v=np.array([size(t,y,s,G,q,d) for d in sh]); print('  size at the predicted times %.2f+-%.2f; at 79 other shifts of the clock: scatter %.2f, largest %.2f at %.3f; within .03: '%(*v[0],v[8:-8,0].std(),v[4:-4,0].max(),sh[4:-4][v[4:-4,0].argmax()]),np.round(np.r_[v[-3:,0],v[:4,0]],2))
    for lo,hi in ((2018,2020),(2020,2022),(2022,2024.5),(2024.5,2027)): k=(1995.8+t/365.25>=lo)&(1995.8+t/365.25<hi); print('  %.0f-%.0f size %.2f+-%.2f'%(lo,hi,*size(t[k],y[k],s[k],G[k],q)))
    names=[l.split(' misfit')[0].strip() for l in open('alt.txt')]
    for n,z in zip(names,A):
        if n in('full','no turn','constant tilt','round orbit'): print('  TESS size with orbit "%s": %.2f+-%.2f'%(n,*size(t,y,s,G,z[1:])))
    T,R=macho(); s=mad(R); Y=1995.8+T/365.25; print('MACHO exposures',len(T),'scatter %.1f%%'%s)
    for n,z in zip(names,A):
        m=O.model(z[1:],(T-9000)/365.25); print('  %-24s predicted: %d exposures deeper than 3%%, deepest %.1f%%, size %s'%(n,(m<-3).sum(),-m.min(),'%.2f+-%.2f'%size(T,R,s,np.zeros(len(T)),z[1:]) if (m<-1).any() else '-'))
    import trk
    H=[]
    for C in np.arange(0,1,.005):
        p=((T-6000)/O.P0)%1; vv=trk.V(p,C); X=np.c_[np.ones(len(T)),-vv]; w=np.ones(len(T))
        for _ in range(10): c=np.linalg.lstsq(X*w[:,None],R*w,rcond=None)[0]; z=R-X@c; w=1/(1+(z/s/3)**2)
        H.append((c[1],np.linalg.pinv((X*w[:,None]).T@(X*w[:,None]))[1,1]**.5*s))
    H=np.array(H); print('  MACHO, V-shaped dip at any phase of 5.2994 d: deepest %.1f+-%.1f%%'%tuple(H[H[:,0].argmax()]),'median error %.1f%%'%np.median(H[:,1]))
