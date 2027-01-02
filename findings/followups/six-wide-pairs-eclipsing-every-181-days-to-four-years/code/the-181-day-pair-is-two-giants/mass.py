"""Masses and sizes: LAMOST speeds of both stars on one night, Gaia's mean speed of the pair, and the orbit shape from the light with nights drawn again."""
import numpy as np,pandas as pd,multiprocessing as mp
from shape import *
TN=1470.015;TN2=1496.0
def g(s,q,t):a,r,e,w=s.orb(q,np.array([t]));return float((np.cos(a)+e*np.cos(w))[0])
def one(i):
    s=star();n=len(s.B);B=np.genfromtxt('c_shape.csv',delimiter=',');R=np.random.default_rng(i);x=B[R.integers(len(B))][1:];lo,hi=s.bounds();L=np.r_[lo[IX],lo[10:]];H=np.r_[hi[IX],hi[10:]]
    if i:
        ec=((s.t-1324.7)/180.98);blk=np.floor(ec*4+.2).astype(int);u=np.unique(blk);c=np.bincount(R.integers(0,len(u),len(u)),minlength=len(u));w=dict(zip(u,c));ww=np.array([w[b] for b in blk],float);s.e=s.e/np.sqrt(np.maximum(ww,1e-6))
    r=least_squares(lambda x:s.res(full(x,n)),np.clip(x,L+1e-6,H-1e-6),bounds=(L,H),x_scale=np.r_[.01,.1,.005,.03,.01,.01,.01,.05,np.full(n,.05)],max_nfev=40,diff_step=1e-5);q=full(r.x,n);return [*q[:4],*q[6:10],q[s.names.index('l2_GG')],g(s,q,TN),g(s,q,TN2),s.conj2(q),s.peri(q)]
pc=lambda a,d=2:('%%.%df (%%.%df to %%.%df)'%(d,d,d))%tuple(np.percentile(a,[50,16,84]))
if __name__=='__main__':
    p=pd.read_csv('d/plate702.csv').merge(pd.read_csv('d/platerv.csv'),left_on='gaia_source_id',right_on='source_id');p=p[(p.radial_velocity_error<2)&(p.rv_br0>-900)];T=pd.read_csv('d/tpl.csv').obsid
    print('comparison stars',len(p))
    def off(a):d=(a.rv_br0-a.radial_velocity);k=abs(d-d.median())<8;return d[k].median(),1.48*np.median(abs(d[k]-d[k].median())),k.sum()
    for nm,a in(('plate of 17 Dec 2018',p[p.obsid//1000000==702]),('same camera',p[p.obsid//1000==702713]),('plate of 12 Jan 2019',p[p.obsid//1000000==715])):
        if len(a):print('LAMOST minus Gaia, %s: %.2f, scatter %.2f km/s, %d stars'%(nm,*off(a)))
    z1=off(p[p.obsid//1000000==702]);zp,zs=z1[0],z1[1]/np.sqrt(z1[2])
    with mp.Pool(8) as po:X=np.array(po.map(one,range(81),chunksize=1))
    print('orbit shape, 80 draws of nights'); 
    for n_,c,d in(('P',X[:,0],3),('first eclipse',X[:,1],2),('e',np.hypot(X[:,2],X[:,3]),3),('w',np.degrees(np.arctan2(X[:,3],X[:,2])),1),('r1/a',X[:,4],4),('r2/a',X[:,5],4),('r1+r2',X[:,4]+X[:,5],4),('tilt',np.degrees(np.arccos(X[:,6])),2),('share of star 2',X[:,8],3),('pull on 17 Dec 2018',X[:,9],3),('pull 12 Jan 2019',X[:,10],3)):print('  ',n_,pc(c,d))
    from shape import star;s=star();q=full(np.genfromtxt('c_shape.csv',delimiter=',')[0][1:],len(s.B));a,r,e,w=s.orb(q,s.Tall);G=np.cos(a)+e*np.cos(w);V,S=s.Vall,np.hypot(s.Sall,2.);k=abs(G)<.33;k&=abs(V+72)<20;gm=np.average(V[k],weights=S[k]**-2);ge=max(np.average((V[k]-gm)**2,weights=S[k]**-2)**.5/np.sqrt(k.sum()),(S[k]**-2).sum()**-.5);print('mean speed from %d Gaia visits when the lines overlap: %.2f +- %.2f; Gaia listed -71.53 +- 0.82'%(k.sum(),gm,ge))
    R=np.random.default_rng(2);N=6000;j=R.integers(1,81,N);Gn=X[j,9];zo=R.normal(zp,max(zs,.3),N);com=R.normal(0,.8,N);gap=R.normal(54.4,1.3,N);mid=R.normal((-99.1-44.5)/2,1.,N)-zo;gs=R.normal(gm,ge+.3,N);P=X[j,0];e=np.hypot(X[j,2],X[j,3]);ci=X[j,6]
    KS=gap/abs(Gn);K1=(gs-(mid-gap/2))/abs(Gn);K2=KS-K1;f=1.0361e-7*KS**2*P*(1-e*e)**1.5/(1-ci**2)**1.5;M1,M2=f*K2,f*K1;a=((M1+M2)*(P/365.25)**2)**(1/3)*215.03
    for n_,c in(('K1',K1),('K2',K2),('K1+K2',KS),('mass 2/1',K1/K2),('M1',M1),('M2',M2),('M1+M2',M1+M2),('a',a),('R1',X[j,4]*a),('R2',X[j,5]*a),('mean radius',(X[j,4]+X[j,5])*a/2),('log g of the mean star',np.log10(27400*(M1+M2)/2/((X[j,4]+X[j,5])*a/2)**2))):print(n_,pc(c))
    print('predicted for 12 Jan 2019: gap',pc(KS*abs(X[j,10]),1),'(seen 30.7)')
    from astropy.time import Time
    for nm,c in(('first',X[1:,1]),('second',X[1:,11])):
        for m in(0,1):t=c+(np.ceil((4412-np.median(c))/180.98)+m)*X[1:,0];print('next',nm,Time(np.median(t)+2457000,format='jd').iso[:16],'+- %.2f'%t.std())
    Mb=4.74-2.5*np.log10((X[j,4]**2+X[j,5]**2)*a**2*(4562/5772.)**4);print('light of both together, bolometric magnitude',pc(Mb))
    import sb2
    for nm,(a1,a2) in(('Gaia spectra at their own best speeds',(25.8,36.3)),('at the LAMOST speeds',(np.median(K1),np.median(K2)))):G0=sb2.geo(sb2.shapes()[0],sb2.t);print(nm,'gain %.1f'%max((sb2.c1-sb2.solve(a1*G0,-a2*G0,l)[0])/sb2.s2 for l in np.arange(.4,.66,.02)))
