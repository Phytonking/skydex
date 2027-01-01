"""Planted curves with known answers (pairs of 2000 kg/m3, touching rocks), the 2023 season of Berdyayev, and the densities that dips of random width would give."""
import csv,numpy as np
from pair import *
def both(F,E,al,P):
    b=fit(F,E,al,P,False);c=fit(F,E,al,P,True);_,y,am,k,A=model(b[1],al,P,F,E,False);g=np.isfinite(F).sum();return b[0],k,A,dens(k,A,P),(c[0]-b[0])/max(b[0]/(g-10),1)
def job(a):
    kind,s=a;rng=np.random.default_rng(s)
    if kind=='2023':
        R=[r for r in csv.DictReader(open('entry/berdyayev_tess.csv')) if r['season']=='2023'];x=np.array([float(r['turns_of_the_orbit'])%1 for r in R]);f=np.array([float(r['relative_brightness']) for r in R]);b=(x*NP).astype(int);F=np.array([np.median(f[b==j]) if (b==j).sum()>2 else np.nan for j in range(NP)]);d=np.diff(F);E=np.full(NP,1.4826*np.nanmedian(abs(d-np.nanmedian(d)))/2**.5+.01)
        return [kind,s]+[round(float(v),2) for v in both(F,E,np.radians(s),17.137)]
    P=rng.uniform(14,50);al=np.radians(rng.uniform(4,8));k=rng.uniform(.4,1);A=1+k if kind=='rock' else (2000*6.674e-11*(P*3600)**2*(1+k**3)/3/np.pi)**(1/3);bo=rng.uniform(0,.5)*min((1+k)/A,.8);bs=bo-rng.uniform(-.7,.7)*al
    m=smooth(flux(k,A,bo,bs,al),P);c=2*np.pi*PH;w=rng.uniform(0,.12 if kind!='rock' else .25);m=m*(1-w*np.cos(2*c));m=np.roll(m,rng.integers(NP));E=np.full(NP,rng.choice([.02,.035]));F=m/m.mean()+E*rng.standard_normal(NP);return [kind,s,round(P,1)]+[round(float(v),2) for v in both(F,E,al,P)]
if __name__=='__main__':
    rng=np.random.default_rng(0);O=[(r['number'],float(r['orbit_h'])) for r in csv.DictReader(open('entry/pairs.csv')) if r['grade']!='possible'];q=[]
    for n,P in O:
        W=rng.uniform(.03,.22,20000);k=rng.uniform(.3,1,20000);q.append(np.mean([(500<x)&(x<3500) for x in dens(k,(1+k)/np.sin(np.pi*W),P)]))
    print('chance that dips of random width (3 to 22% of a turn) give 500-3500 kg/m3, per object:',np.round(q,2),'mean',round(np.mean(q),2))
    from multiprocessing import Pool
    J=[('2023',a) for a in(4,8)]+[('pair',s) for s in range(18)]+[('rock',s) for s in range(18)];print('kind seed period | chi2 k a/R1 density touching-worse-by')
    with Pool(9) as p:
        for o in p.imap(job,J,chunksize=1):print(*o,flush=True)
