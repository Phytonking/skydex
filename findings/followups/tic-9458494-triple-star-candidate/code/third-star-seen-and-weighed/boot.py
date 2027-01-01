"""Errors of the speed orbit: redrawn spectra.  Also halves, turned phase, planted pairs."""
from two import *
import sys,two   # two.S1 and two.D must be changed in their own module
b=np.load('best.npy');T_=open('best.txt').read().split();Ts=[tpl(T_[0],int(T_[1])),tpl(T_[2],int(T_[3]))];V0=None
def ft(z0,sel=None,ph=0.,P2=402.47):
    s0=two.S1;two.S1=np.sin(2*np.pi*((t-T1)/P1-ph));f=lambda z:res(vel(z,P2),Ts,sel)[0];r=least_squares(f,z0,x_scale=[2,2,3,3,.1,.1,.05],diff_step=1e-3,max_nfev=25);a=res(vel(r.x,P2),Ts,sel)[1];two.S1=s0;return np.r_[2*r.cost,r.x,a]
def bo(s):r=np.random.default_rng(s);return ft(b,np.sort(r.integers(0,len(D),len(D))))
def ph(x):return x,min((ft(np.r_[b[0],k,b[2:]],None,x) for k in(-15,5,20)),key=lambda r:r[0])
def pl(a):
    s,f=a;r=np.random.default_rng(900+s);B=two.D;v=vel(b);X=[tpl('G2',10),tpl('F9',10)];N=[]
    for j,(lw,W,Q,q) in enumerate(B):u=((1-f)*np.interp(lw-v[0][j]/C,*X[0])+f*np.interp(lw-v[1][j]/C,*X[1]))*W+r.normal(size=len(lw))*.87;N.append((lw,W,Q,u-Q@(Q.T@u)))
    two.D=N;o=ft(b);n=min((res([b[0]-K*S1],[Ts[0]])[0]**2).sum() for K in range(0,26,3));two.D=B;return f,o,n-o[0]
if __name__=='__main__':
    w=sys.argv[1]
    with Pool(4) as p:
        if w=='boot':
            R=np.array(p.map(bo,range(1,81),chunksize=2));np.save('boot.npy',R);a=ft(b);print('best chi2 %.1f, points %d'%(a[0],NP))
            K3=R[:,2:5]
            for n,x,v in zip('gamma KA Kpair KC ecosw esinw T lightA lightC'.split(),a[1:],R[:,1:].T):print(n,'%.3f'%x,'redrawn %.3f +- %.3f'%(v.mean(),v.std()))
        else:
            for n,s in(('odd',range(0,37,2)),('even',range(1,37,2)),('first half',range(18)),('second half',range(18,37))):print(n,np.round(ft(b,list(s)),3))
            for x,r in p.map(ph,np.arange(0,1,.125)):print('eclipse phase moved by %.3f: chi2 +%.0f KA %.1f'%(x,r[0]-ft(b)[0],r[2]))
            R=p.map(pl,[(s,f) for f in(0.,.5) for s in range(8)])
            for f in(0.,.5):q=[x for x in R if x[0]==f];A=np.array([x[1] for x in q]);print('planted third star',f,'gain over one star',np.round([x[2] for x in q]),'KA %.1f+-%.1f Kpair %.1f+-%.1f KC %.1f+-%.1f lightC %.2f+-%.2f'%sum(((A[:,i].mean(),A[:,i].std()) for i in(2,3,4,9)),()))
