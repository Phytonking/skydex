"""Depth and time of the two dips of pair 2 in 28161, for each TESS sector and each block of OGLE: a V-shaped dip with free depth and centre, half width fixed from OGLE"""
import numpy as np,two
P1,P2=two.S['28161']['P']; D=np.load('d/lc28.npz'); HW=.034; a,b=two.shapes('28161')
def V(p,c): return np.clip(1-np.abs((p-c+.5)%1-.5)/HW,0,None)
def fit(t,r,e,c0,rng=.07):
    p=((t-6000)/P2)%1; best=None
    for c in np.arange(c0-rng,c0+rng+.001,.0025):
        k=np.abs((p-c0+.5)%1-.5)<.16; 
        if k.sum()<8 or (V(p,c)[k]>.4).sum()<3: continue
        M=np.c_[np.ones(k.sum()),-V(p,c)[k]]; w=np.ones(k.sum())
        for _ in range(12): q=np.linalg.lstsq(M*w[:,None],r[k]*w,rcond=None)[0]; z=r[k]-M@q; w=1/(1+(z/e[k]/2)**2)
        W=(w[:,None]*M).T@(w[:,None]*M)
        ch=np.sum(4*np.log1p((z/e[k]/2)**2)); er=np.sqrt(np.linalg.pinv(W)[1,1])*np.median(e[k])
        if best is None or ch<best[0]: best=(ch,c,q[1],er,(V(p,c)[k]>.4).sum())
    return best
if __name__=='__main__':
    t,y,e=two.ogle('28161'); r=-100*(1-10**(-.4*(y-two.at(a,t,P1)))); yr=1995.8+t/365.25; er=np.full(len(t),1.4826*np.median(np.abs(r-np.median(r)))); out=[]
    def show(nm,Y,t,r,e):
        o=[]
        for c0 in (.32,.86): o.append(fit(t,r,e,c0))
        if None in o: return
        print(nm,'%.2f'%Y,' | '.join('dip %d: %5.1f+-%.1f%% at phase %.3f (%d)'%(j+1,x[2],x[3],x[1],x[4]) for j,x in enumerate(o))); out.append((nm,Y,*o[0][1:4],*o[1][1:4]))
    for lo,hi in ((2010,2010.7),(2010.7,2011.1),(2011.1,2011.6),(2011.6,2012.1),(2012.1,2012.6),(2012.6,2014.5),(2014.6,2016.6),(2016.6,2018.6),(2018.6,2020.5),(2021.5,2025)): k=(yr>lo)&(yr<hi); show('OGLE',np.median(yr[k]),t[k],r[k],er[k])
    import csv
    g=[]
    for q in csv.DictReader(open('d/EP_28161.csv')):
        try: g.append((float(q['g_obs_time'])-1802.5+7000,float(q['g_mag'])))
        except ValueError: pass
    g=np.array([x for x in g if np.isfinite(x[1])]).T; gy=g[1]-np.median(g[1]); gr=-100*(1-10**(-.4*(gy-two.at(a,g[0],P1)))); show('Gaia',1995.8+np.median(g[0])/365.25,g[0],gr,np.full(len(gr),1.4826*np.median(np.abs(gr-np.median(gr)))))
    for s in np.unique(D['s']): k=(D['s']==s)&(np.abs(D['y']-D['m'])<30); show('S%02d '%s,1995.8+np.median(D['t'][k])/365.25,D['t'][k],(D['y']-D['m'])[k],D['e'][k])
    o=[r for r in out if r[0]!='x']; open('dips_28161.csv','w').write('source,year,phase1,depth1,err1,phase2,depth2,err2\n'+''.join('%s,%.2f,%.3f,%.1f,%.1f,%.3f,%.1f,%.1f\n'%((r[0].strip(),)+r[1:]) for r in o))
