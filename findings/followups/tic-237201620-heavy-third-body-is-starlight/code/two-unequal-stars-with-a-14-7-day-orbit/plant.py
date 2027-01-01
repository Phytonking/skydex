"""Planted spectra: made from templates at the measured orbit, with Gaia's noise at the real dates, then fitted with another template. Recovered minus planted."""
import quad,sys
from joint import *
x0=np.load('joint.npy')
def mk(a):
    seed,kind=a;rng=np.random.default_rng(100+seed);x=x0.copy();st=[.21,.56,.14,.10];tr=TT('G2','F7','F9')
    if kind=='k3':x[6]=-17.9
    V_=vel(x);N=[]
    for j,(lw,W,Q,q) in enumerate(D):
        u=sum(s*np.interp(lw-v[j]/C,*T) for s,v,T in zip(st,V_,tr))*W+rng.normal(size=len(lw))*SC0**.5;N.append((lw,W,Q,u-Q@(Q.T@u)))
    old=quad.D[:];quad.D[:]=N
    try:
        r=go((x0+rng.normal(size=10)*SS*np.array([.7,.5,.5,.3,2,2,1,.3,.5,1]),TT(),None));s=solve(vel(r[1]),TT())[1]
    finally:quad.D[:]=old
    return np.r_[r[1],mass(r[1]),s]
if __name__=='__main__':
    with Pool(9) as p:R=np.array(p.map(mk,[(s,'') for s in range(36)]+[(s,'k3') for s in range(9)],chunksize=1))
    np.save('plant.npy',R);lab='P ecosw esinw L KA KB K3 KC KD g mA mB M3 Mpair q sA sB sC sD'.split();tr=np.r_[x0,mass(x0),.21,.56,.14,.10];Z=R[:36]
    for k,l in enumerate(lab):print('%6s planted %.3f got %.3f scatter %.3f'%(l,tr[k],np.median(Z[:,k]),np.std(Z[:,k])))
    print('share third',np.mean(Z[:,15:17].sum(1)/Z[:,15:].sum(1)),np.std(Z[:,15:17].sum(1)/Z[:,15:].sum(1)));print('planted K3 -17.9 -> got',np.round(R[36:,6],1))
