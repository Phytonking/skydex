"""Take the orbit (6 waves per season) out of the ATLAS readings, then search 1.1 to 9 h blind for a second rhythm (two waves, as an egg-shaped body gives)."""
import csv,numpy as np
from atlas import load,clean,power
def run(a):
    n,P,sp=a;S=[]
    for t,r,e,M,al,jd in clean(load(n)):
        ph=2*np.pi*t[:,None]/P*np.arange(1,7);S.append((t,r,e,np.column_stack([M,np.cos(ph),np.sin(ph)]),al,jd))
    F=np.arange(1/9,1/1.1,.15/5000);G,_=power(S,F,2);o=np.argsort(-G);top=[]
    for i in o[:60000]:
        if all(abs(F[i]-F[j])>.0012 for j in top):top.append(i)
        if len(top)==40:break
    al=[1,2,.5]                                # spin itself, half (one wave), double
    r=[next((k+1 for k,j in enumerate(top) if abs(F[j]-m/sp)<.0008),None) for m in al] if sp else None
    return n,P,sp,[(round(1/F[j],3),round(G[j],3)) for j in top[:5]],'rank of spin, half, double',r
if __name__=='__main__':
    T=[(r['number'],float(r['orbit_h']),float(r['fast_spin_h'] or 0)) for r in csv.DictReader(open('entry/pairs.csv')) if r['grade']!='possible']+[('6562',31.19,0)]
    from multiprocessing import Pool
    with Pool(9) as p:
        for o in p.imap(run,T):print(*o,flush=True)
