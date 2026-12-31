"""17989 pair 2 without any orbit: median light in small phase windows, block by block, and the same for random windows"""
import numpy as np,o17 as S
p=((S.t-6000)/S.P2)%1; g=np.random.default_rng(2)
for lo,hi in ((2001,2005),(2005,2009.65),(2010.9,2011.6),(2011.6,2012.6),(2012.6,2014.6),(2014.6,2016.6),(2016.6,2018.6),(2018.6,2025)):
    k=(S.yr>=lo)&(S.yr<hi); r=S.r[k]-np.median(S.r[k]); o=[]
    for c in (.55,.60,.65,.72,.01,.045,.35): j=np.abs((p[k]-c+.5)%1-.5)<.022; n=j.sum(); N=[np.median(r[g.integers(0,len(r),n)]) for _ in range(4000)] if n else [0]; o.append('%.2f: %5.1f (%d, chance %.4f)'%(c,np.median(r[j]) if n else np.nan,n,np.mean(np.array(N)<=np.median(r[j])) if n else 1))
    print('%.1f-%.1f'%(lo,hi),' | '.join(o))
