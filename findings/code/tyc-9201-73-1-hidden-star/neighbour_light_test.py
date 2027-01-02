# does the orbit survive when light from the neighbour is allowed for? adds terms in the along-scan gap to the neighbour
import sys,json,math,numpy as np; sys.path[:0]=['lib','wob','hvy']; import orbit as O; from b import rows,rob,cost
Z={z['id']:z for z in json.load(open('wob/b.json'))}
NB={'5221093125556586752':(121.96692157563984,-72.77173922937138),'2377684931469989504':(10.965674180751542,-10.602386226660267),'3450891666969533696':(88.59879059721331,31.695977998537867),'2586345506544833792':(22.064600728870143,11.73695990775025)}
S0={'5221093125556586752':(121.96772394707543,-72.77199338670825),'2377684931469989504':(10.965850696834323,-10.602790043198077),'3450891666969533696':(88.59860577794772,31.6962694708164),'2586345506544833792':(22.064624215299194,11.736684959489768)}
for i,(a,b) in NB.items():
    z=Z[i]; d=O.reduce_epochs(rows(i)); s=np.hypot(d['s'],z['fl']); a0,b0=S0[i]; dx=(a-a0)*math.cos(math.radians(b0))*3.6e6; dy=(b-b0)*3.6e6
    g=dx*np.sin(d['psi'])+dy*np.cos(d['psi']); u=g/150.; X=np.column_stack([np.exp(-.5*((g-c)/120.)**2) for c in(-450,-300,-150,150,300,450)]+[u*np.exp(-.5*u*u),np.cos(2*d['psi']),np.sin(2*d['psi'])])
    c=lambda M:cost(rob(M,d['y'],s)[1],s); o=O.orbit_cols(d,z['P'],z['e'],0)
    from scipy.optimize import minimize
    def best(ex):
        f=lambda q:cost(rob(np.hstack([O.base(d,1),O.orbit_cols(d,math.exp(q[0]),min(max(q[1],0),.95),q[2])]+([X] if ex else [])),d['y'],s)[1],s); p=np.load(f'wob/post_{i}.npy'); r=[minimize(f,[math.log(x[1]),x[2],x[3]],method='Nelder-Mead',options=dict(maxiter=500)) for x in p[np.random.default_rng(0).choice(len(p),8)]]; r=min(r,key=lambda r:r.fun); return r.fun,math.exp(r.x[0]),r.x[1]
    print(i,'visits',len(d['t']),'gap mas min',np.abs(g).min().round(0),'straight %.0f curve %.0f straight+light %.0f curve+light %.0f'%(c(O.base(d,1)),c(O.base(d,2)),c(np.hstack([O.base(d,1),X])),c(np.hstack([O.base(d,2),X]))),'orbit %.0f P%.1f e%.2f'%best(False),'orbit+light %.0f P%.1f e%.2f'%best(True))
