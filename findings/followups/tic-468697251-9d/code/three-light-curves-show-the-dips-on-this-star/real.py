"""The dips at the predicted times, sector 78 first; then all sectors, shifted clocks, blind period search, inverted light, per half"""
import sys,numpy as np,dip as D
from multiprocessing import Pool
ST=1/72
def grid(a):
    src,s=a; z=D.load(src,s)
    if z is None: return None
    t,y,X=z; g=np.arange(np.ceil((t[0]+.1)/ST),np.floor((t[-1]-.1)/ST))*ST; d=np.array([D.depth(t,y,X,c) for c in g]); k=np.isfinite(d); return src,s,g[k],d[k],D.mad(d[k])
def stack(G,P,T0,skip=()):
    n=e=0
    for s,g,d,m in G:
        if s in skip: continue
        c=np.round((g-T0)/P); x=np.abs(g-T0-c*P); k=x<ST/2+1e-9; n+=(d[k]/m**2).sum(); e+=k.sum()/m**2
    return (n/e,e**-.5,n/e**.5) if e else (np.nan,)*3
def blind(a):
    Pp,sgn=a; o=(-9,0,0); 
    for P in Pp:
        nb=int(P/ST); N=np.zeros(nb+1); E=np.zeros(nb+1); C=np.zeros(nb+1)
        for s,g,d,m in GG: i=np.floor((g%P)/ST).astype(int); np.add.at(N,i,sgn*d/m**2); np.add.at(E,i,1/m**2); np.add.at(C,i,1)
        z=np.where(C>=3,N/np.sqrt(np.maximum(E,1e-30)),-9); j=z.argmax()
        if z[j]>o[0]: o=(z[j],P,(j+.5)*ST)
    return o
if __name__=='__main__':
    P,T0=D.P,D.T0; J=[(src,s) for src in('own','qlp','spoc') for s in D.S]
    with Pool(9) as p:
        R=[r for r in p.map(grid,J,chunksize=1) if r]
    for src in('own','qlp'):
        G=[r[1:] for r in R if r[0]==src and r[1]==78]; c,_,f,_=D.sector(src,78); d=f(); s,g,v,m=G[0]; w=stack(G,P,T0); o=np.array([stack(G,P,T0+x)[0] for x in np.arange(.2,9.06,ST)]); o=o[np.isfinite(o)]; print('SECTOR 78',src,'times',np.round(c,2),'depths',np.round(d),'+-%.0f'%m,'| mean %.0f+-%.0f ppm'%(d.mean(),m/2**.5),'| at other clock shifts as deep: %.3f of %d'%((o>=d.mean()).mean(),len(o)))
    H=[]
    for src in('own','qlp','spoc'):
        G=[r[1:] for r in R if r[0]==src]; al=stack(G,P,T0); o=np.array([stack(G,P,T0+x)[2] for x in np.arange(.2,9.06,ST)]); print(src,'all sectors: %.0f+-%.0f ppm, %.1f sigma; other shifts: scatter %.2f, largest %.1f'%(*al,o.std(),o.max()),'| without 78: %.0f+-%.0f, %.1f sigma'%stack(G,P,T0,(78,)),'| sectors to 25 %.0f+-%.0f; 52-73 %.0f+-%.0f; 78-86 %.0f+-%.0f'%(*stack(G,P,T0,(52,58,59,73,78,79,85,86))[:2],*stack(G,P,T0,(18,19,25,78,79,85,86))[:2],*stack(G,P,T0,(18,19,25,52,58,59,73))[:2]))
        for s in D.S:
            q=D.sector(src,s)
            if q is None: continue
            m=[r[4] for r in R if r[0]==src and r[1]==s][0]
            for c,v,n in zip(q[0],q[2](),q[3]):
                if np.isfinite(v): H.append((src,s,n+112,c,v,m))
        z=np.linspace(-.02,.02,9); print('   best sum near the clock:',max((stack(G,P*(1+dp),T0+x)[2],P*(1+dp),x) for dp in np.linspace(-2e-5,2e-5,9) for x in np.arange(-.06,.061,ST)))
    open('dips.csv','w').write('source,sector,cycle,btjd,depth_ppm,noise_ppm\n'+''.join('%s,%d,%d,%.3f,%.0f,%.0f\n'%h for h in H))
