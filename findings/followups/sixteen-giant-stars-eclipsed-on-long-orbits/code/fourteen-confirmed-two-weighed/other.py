"""The other eclipse: strongest dip anywhere else in the orbit, ground light only, with the place where Gaia's orbit puts the two line-ups. Then one period from all eclipses, with eclipses drawn again."""
import numpy as np,pandas as pd,multiprocessing as mp
from refine import *
from duo import mean
N=pd.read_csv('d/nss.csv')
def lineups(i):
    o=[]
    for r in N[(N.source_id==i)&(N.solution_type!='EclipsingBinary')].itertuples():
        e=r.eccentricity;w=np.radians(r.arg_periastron)
        if not np.isfinite(w):continue
        tp=936.875+r.t_periastron;T=[tp+r.period*mean((a-w+np.pi)%(2*np.pi)-np.pi,e)/2/np.pi for a in(-np.pi/2,np.pi/2)];o.append((r.solution_type,r.period,*T))
    return o
def scan(t,m,e,P,T0,hw,lo,hi):
    x=((t-T0)/P)%1*P;b=[]
    for h in hw:
        for c in np.arange(lo,hi,max(h/3,.3)):
            i=abs(x-c)<h
            if i.sum()<3:continue
            w=1/e[i]**2;D=(w*m[i]).sum()/w.sum();n=np.round((t[i]-T0-c)/P);u=np.unique(n);de=np.array([np.average(m[i][n==a],weights=w[n==a]) for a in u]);b.append((D*np.sqrt(w.sum()),D,c,h,i.sum(),len(u),(de>.4*D).sum()))
    return sorted(b,reverse=True)
def job(l):
    i=int(l[1]);k=l[0];d=prep(k);t,m,e=d.t.to_numpy(),d.m.to_numpy(),d.e.to_numpy();r=F[F.k==k].sort_values('z').iloc[-1];P,T=r.P,r['T'];hw=np.array([1,1.6,2.5,4,6.3]);hw=hw[hw<P*.05]
    x=((t-T+P/2)%P)-P/2;q=r.halfw*2.5+1;b=scan(t,m,e,P,T,hw,q+1,P-q-1);b0=b[0];c=[v for v in b if abs(v[2]-b0[2])>b0[3]+v[3]+3]
    g=[]
    for a in dip[dip.gaia_dr4==i].itertuples():g.append(((a.mjd-56999.5-T)/P)%1)
    return k,r['name'],r.status,r.conj,P,T,b0,c[0][0],np.round(g,3),[(s,round(((A-T)/P)%1,3),round(((B-T)/P)%1,3)) for s,_,A,B in lineups(i)]
F=pd.read_csv('c_refine.csv')
if __name__=='__main__':
    with mp.Pool(4) as po:
        for k,n,s,c,P,T,b,nx,g,lu in po.imap(job,L):print(f'{k} {n} {s} P {P:.3f} known {c} T {T:.2f} | other dip at phase {b[2]/P:.3f}: {b[1]:.3f} mag z {b[0]:.1f} half-length {b[3]:g} d, {b[4]} nights, {b[6]} of {b[5]} eclipses dim; next best place z {nx:.1f} | Gaia dips at {list(map(float,g))} | line-ups (star in front, behind) {lu}',flush=True)
