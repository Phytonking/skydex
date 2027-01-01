"""Templates, turning speeds, free shape and free wide period."""
from two import *
q0=np.load('start.npy')
def fr(a):
    nA,bA,nC,bC,P2,z0,sel=a;Ts=[tpl(nA,bA),tpl(nC,bC)];f=lambda z:res(vel(z,P2),Ts,sel)[0];r=least_squares(f,z0,x_scale=[2,2,3,3,.1,.1,.05],diff_step=1e-3,max_nfev=40);return 2*r.cost,r.x,res(vel(r.x,P2),Ts,sel)[1],a[:5]
def sh(r):print('%.1f'%r[0],*r[3],'g %.2f KA %.2f Kpair %.2f KC %.2f e %.3f w %.0f T %.3f'%(*r[1][:4],np.hypot(*r[1][4:6]),np.degrees(np.arctan2(r[1][5],r[1][4]))%360,r[1][6]),np.round(r[2],3))
def bl(a):
    T,P=a;b=np.load('best.npy');m=(1e9,P);Ts=[tpl(T[0],int(T[1])),tpl(T[2],int(T[3]))]
    for ph in(0,.25,.5,.75):
        f=lambda z:res(vel(np.r_[z[:4],0,0,z[4]],P),Ts)[0];r=least_squares(f,np.r_[b[:2],17,19,ph],x_scale=[2,2,3,3,.05],diff_step=1e-3,max_nfev=12);m=min(m,(2*r.cost,P))
    return m
if __name__=='__main__':
    z=q0.copy();z[4:6]=.05
    with Pool(9) as p:
        R=p.map(fr,[(a,b,c,d_,402.47,z,None) for a in('F7','F9','G2','G8') for c in('F7','F9','G2','G8') for b,d_ in((10,10),(5,5),(20,10),(10,20))],chunksize=1);R.sort(key=lambda r:r[0])
        for r in R[:8]:sh(r)
        b=R[0];T=b[3][:4];np.save('best.npy',b[1]);open('best.txt','w').write(' '.join(map(str,T)))
        # blind wide period
        PS=1/np.linspace(1/900,1/60,160)
        def _():pass
        o=p.map(bl,[(T,P) for P in PS],chunksize=2);o.sort();print('wide period put in blind, best:',[(round(x[1],1),round(x[0]-o[0][0],1)) for x in o[:12]])
