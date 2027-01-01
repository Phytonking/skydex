"""Full fit of the rival: one shining star circling a dark partner (the entry's 1.2-sun star with a 0.8-sun white dwarf), against two shining stars."""
import fast,csv
from fast import *
from multiprocessing import Pool
O=load();D=prep(O);t=np.array([o[0] for o in O]);P0=np.load('p0.npy')
def job(a):
    n,b=a;S=Spec(D,t);T=tpl(n,b)
    def f(z,full=False):
        p=P0+z*DX
        if not(.05<p[0]<.9) or np.hypot(p[8],p[9])>.5:return 1e9
        a,v,_=speeds(p,t);S.star(a);h,g=S.pair(v,v+9000.,T,T);x=(S.c0-g)/SC+sum(((p[i]-m)/s)**2 for i,(m,s) in PR.items());return (x,h[0],p) if full else x
    z=np.zeros(12)
    for _ in range(2):z=minimize(f,z,method='BFGS',options=dict(eps=.02,maxiter=15,gtol=.3)).x
    x,h,p=f(z,True);return n,b,'chi2 %.0f share %.3f K1 %.1f K2 %.1f Ka %.1f P %.4f'%(x,h,p[3],p[10],p[5],p[4])
if __name__=='__main__':
    r=next(r for r in csv.DictReader(open('fast.csv')) if r['kind']=='allP');p=np.array([float(r[k]) for k in 'e w_deg T K1 P Ka Kb Ti h k K2 g'.split()]);p[1]=np.radians(p[1]);np.save('p0.npy',p);P0=p
    with Pool(6) as q:
        for o in q.imap(job,[('F7',5),('F7',12),('F7',20),('F5',12),('F9',12),('G2',12)]):print(*o,flush=True)
