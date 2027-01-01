"""Which companion do the spectra want? (a) none, (b) one star at the centre of mass, any turning speed, (c) one star swinging with the inner period and a dark partner, (d) two stars. Pulse orbit held as a prior."""
from fast import *
import fast
from multiprocessing import Pool
O=load();D=prep(O);t=np.array([o[0] for o in O])
import csv;p=next(r for r in csv.DictReader(open('fast.csv')) if r['kind']=='allP');P0=np.array([float(p[k]) for k in 'e w_deg T K1 P Ka Kb Ti h k K2 g'.split()]);P0[1]=np.radians(P0[1])
def one(S,q,T,which):
    """one light source only"""
    a,b,c=speeds(q,S.t);S.star(a);v=b if which=='swing' else (b*q[6]+c*q[5])/(q[5]+q[6]);f,g=S.pair(v,v+9000.,T,T)
    # second column is out of range (flat), so this is a one-star fit
    return S.c0,g,f[0]
def job(a):
    kind,n,b=a;S=Spec(D,t)
    if kind=='none':
        r=min((S.star(speeds(np.r_[P0[:3],k,P0[4:]],t)[0]) or S.c0/SC,k) for k in np.arange(18,40,1.));S.star(speeds(P0,t)[0]);return kind,'chi2 %.0f at the pulse swing, best %.0f at K1 %.0f'%(S.c0/SC,*r)
    T=tpl(n,b);best=(1e9,)
    for K1 in np.arange(28,40,2.):
        for K2 in np.arange(-20,71,10. if kind=='still' else 15.):
            for kk in((0,) if kind=='still' else (50,63,76)):
                q=P0.copy();q[3]=K1;q[10]=K2
                if kind!='still':q[5]=kk
                c,g,f=one(S,q,T,kind);x=(c-g)/SC+((K1-33.6)/.8)**2
                if f>0 and x<best[0]:best=(x,K1,K2,kk,f)
    return kind,n,b,'chi2 %.0f K1 %.0f K2 %.0f Ka %.0f share %.3f'%best
if __name__=='__main__':
    print('two stars: chi2',p['chi2'])
    with Pool(9) as q:
        for o in q.imap(job,[('none','',0)]+[('still',n,b) for n in('F7','G2') for b in(12,40,80,110,140)]+[('swing',n,b) for n in('F7','F9') for b in(12,25)]):print(*o,flush=True)
