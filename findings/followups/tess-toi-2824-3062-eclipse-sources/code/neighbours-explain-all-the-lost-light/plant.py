"""Planted dips: put the lost light on the target or on the neighbour at wrong clocks in the real pictures, then split it again"""
import numpy as np,tess as Q,glob,re,inspect
from multiprocessing import Pool
src=inspect.getsource(Q.sector); src=src.replace('def sector(a):','def sector(a):\n    a,who,amp,ph=a')
src=src.replace("    sg=np.sqrt(np.abs(M).ravel()+100)","    T1=c['T']+ph*c['P']; m=np.mean([trap(t+v*ex,c['P'],T1,c['dur'],c['ing']) for v in (-.33,0,.33)],0); F=F-amp/100*L0*m[:,None,None]*B[:,who].reshape(n,n)[None]; c=dict(c,T=T1)\n    sg=np.sqrt(np.abs(M).ravel()+100)")
src=src[:src.index("    V=np.array(")]+"    return split(E.mean(0))[0]\n"
ns=dict(vars(Q)); exec(src,ns)
def job(a): r=ns['sector'](a); return a[1],a[0][0],a[3],(np.full(4,np.nan) if r is None else r)
if __name__=='__main__':
    J=[((k,f),w,dict(a=.56,b=1.)[k],ph) for k in 'ab' for f in glob.glob(f'd/tc_{k}_*/*.fits') for w in (0,1) for ph in (.25,.3,.7,.75)]
    with Pool(9) as p: R=p.map(job,J,chunksize=2)
    for k in 'ab':
        for w in (0,1): M=np.array([[np.nanmean([r[3] for (r,j) in zip(R,J) if r[0]==w and r[1]==k and r[2]==ph],0)] for ph in (.25,.3,.7,.75)])[:,0]; print('field',k,'planted on the','target' if w==0 else 'neighbour',dict(a=.56,b=1.)[k],'%: found on target',np.round(M[:,0],2),'on neighbour',np.round(M[:,1],2),'total if all on it',np.round(M[:,2+w],2))
