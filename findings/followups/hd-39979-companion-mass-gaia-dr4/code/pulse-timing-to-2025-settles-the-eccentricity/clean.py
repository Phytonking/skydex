"""Checks of the Gaia side: scans where the neighbour (1.15 arcsec, 2.55 mag fainter) is close along the scan; halves; published shape held; joint companion mass."""
import numpy as np,joint as J
from joint import *
z=np.load('sol.npz');JT[:]=z['JT'];JA=float(z['JA']);it=np.arange(len(tt));ia=np.arange(len(d['y']));a0,b0,t0=z['a'],z['b'],z['t']
n=[x for x in csv.DictReader(open('d/nb.csv'))];g=lambda i,k:float(n[i][k]);c=np.cos(np.radians(63.531));dx=(g(1,'ra')-g(0,'ra'))*c*3600;dy=(g(1,'dec')-g(0,'dec'))*3600;print('neighbour sep %.3f pa %.1f'%(np.hypot(dx,dy),np.degrees(np.arctan2(dx,dy))))
al=abs(dx*np.sin(d['psi'])+dy*np.cos(d['psi']));print('gap along scan: quantiles',np.round(np.percentile(al,[0,10,25,50,75,100]),2))
def sh(n_,use,ja,sel=ia,q0=None,**k):
    Q0=[a0,np.r_[a0[:1],.42,a0[2:]]] if use=='a' else [b0,np.r_[b0[:1],.42,b0[2:]]]
    r=best(use,it,sel,ja,Q0,**k);show(n_+' n=%d'%len(sel),r,use);return r
for cut in(.3,.5,.7):
    for w_ in(0,1):
        sel=ia[(al>=cut)==bool(w_)]
        if len(sel)>14:sh(('gap >= %.1f' if w_ else 'gap < %.1f')%cut,'a',JA,sel)
sh('odd','a',JA,ia[::2]);sh('even','a',JA,ia[1::2])
for ja in(JA,.042):
    f=sh('positions, noise %.3f'%ja,'a',ja)
    for e in(.415,.453,.472,.49,.5):r=best('a',it,ia,ja,[np.r_[a0[:1],e,a0[2:]]],fix={1:e});print('   e held at',e,'chi2 +%.1f'%(r[0]-f[0]))
f=best('t',it,ia,JA,[t0]);print('pulsation delays alone:',end='')
for e in(.3,.415,.5,.55,.6):print(' e %.3f: +%.1f'%(e,best('t',it,ia,JA,[np.r_[t0[:1],e,t0[2:]]],fix={1:e})[0]-f[0]),end='')
print();print('shape of light orbit against star orbit')
