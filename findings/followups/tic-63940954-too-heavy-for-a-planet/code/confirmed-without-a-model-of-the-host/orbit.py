"""Orbit of TIC 63940954: Gaia speeds, ESO speeds, each alone and together, on the clock of the dips."""
import numpy as np
from scipy.optimize import least_squares
from rv import load,rv,conj
P,T0=15.478645,2122.61436
def rvx(h,k,K,g,t,P=P,T=T0):p=[P,0,h,k,K,g];p[1]=T-conj(p);return rv(p,t)
def gaia():
    t,v,s=load('tic').T;return t,v,s
def eso(cor=True):
    O=np.load('spec.npy');return O[:,0]-2457000,O[:,4] if cor else O[:,2],O[:,10]>0
def fit(use,cor=True,je=.1):
    tg,vg,sg=gaia();te,ve,H=eso(cor);ve=ve.copy()
    def res(q):
        h,k,K,g,g2,g3=q;o=[]
        if 'g' in use:o.append((rvx(h,k,K,g,tg)-vg)/sg)
        else:o.append([(g-12)/100])
        if 'e' in use:o.append((rvx(h,k,K,0,te)+np.where(H,g3,g2)-ve)/je)
        else:o.append([(g2-12)/100])
        o.append([(g3-g2)/1.]);return np.concatenate(o)
    b=min((least_squares(res,[e*np.cos(w),e*np.sin(w),7,12,12,12],x_scale=[.1,.1,1,1,1,1],loss='soft_l1' if use=='g' else 'linear') for e in(.1,.4) for w in np.arange(0,6.3,1)),key=lambda r:r.cost);C=np.linalg.inv(b.jac.T@b.jac);return b.x,np.sqrt(np.diag(C)),b,C
if __name__=='__main__':
    tg,vg,sg=gaia();print(len(tg),'Gaia speeds')
    for lab,u,c in(('Gaia alone','g',1),('ESO alone, air-corrected','e',1),('ESO alone, not corrected','e',0),('both, air-corrected','ge',1)):
        q,E,b,C=fit(u,c)
        if 'e' in u:
            te,ve,H=eso(c);r=ve-rvx(*q[:3],0,te)-np.where(H,q[5],q[4]);sc=r[~H].std()*(13/8)**.5
            q,E,b,C=fit(u,c,max(sc,.03));r=ve-rvx(*q[:3],0,te)-np.where(H,q[5],q[4])
        e=np.hypot(*q[:2]);print('%s: swing %.3f +- %.3f km/s, ovalness %.3f, direction %.0f, mean %.2f / %.2f'%(lab,q[2],E[2],e,np.degrees(np.arctan2(q[1],q[0]))%360,q[3],q[4]),'| scatter ESO %.3f km/s (used as error)'%sc if 'e' in u else '| misfit %.1f for %d'%(2*b.cost,len(tg)-4))
        if 'e' in u:print('    left over:',' '.join('%+.2f'%x for x in r))
    np.save('orb.npy',q);np.save('orbC.npy',C)
