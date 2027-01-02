# neighbour-light control: does the orbit survive in positions AND in velocities once terms for the neighbour's light are allowed?
import sys,json,math,numpy as np; sys.path[:0]=['lib','wob','hvy','tri']; import orbit as O; from f import mass,rvshape; from b import rows,rob,cost; from predict import rv; from concurrent.futures import ProcessPoolExecutor as X
from scipy.optimize import minimize
S={s['source_id']:s for s in json.load(open('tri/src.json'))}
def go(h):
    i=h['id']; d=O.reduce_epochs(rows(i)); s=np.hypot(d['s'],h['fl']); a,b=S[i],S[h['mate']]; f=lambda r,k:float(r[k])
    dx=(f(b,'ra')-f(a,'ra'))*math.cos(math.radians(f(a,'dec')))*3.6e6; dy=(f(b,'dec')-f(a,'dec'))*3.6e6; psi=d['psi']; g=dx*np.sin(psi)+dy*np.cos(psi)
    L=lambda g,psi:np.column_stack([(g/150)*np.exp(-.5*(g/w)**2) for w in(150,400)]+[np.cos(2*psi),np.sin(2*psi)])
    X1=L(g,psi); c=lambda M:cost(rob(M,d['y'],s)[1],s); w=h['free']; x0=[w['P'],w['e'],w['T']]
    def orb(ex):
        q=lambda p:c(np.hstack([O.base(d,1),O.orbit_cols(d,math.exp(p[0]),min(max(p[1],0),.95),p[2])]+([X1] if ex else [])))
        r=minimize(q,[math.log(x0[0]),x0[1],x0[2]],method='Nelder-Mead',options=dict(maxiter=300,initial_simplex=[[math.log(x0[0]),x0[1],x0[2]],[math.log(x0[0])+.01,x0[1],x0[2]],[math.log(x0[0]),max(x0[1]-.05,0),x0[2]],[math.log(x0[0]),x0[1],x0[2]+.02*x0[0]]])); return r.fun,math.exp(r.x[0])
    p0=c(O.base(d,1)); pL=c(np.hstack([O.base(d,1),X1])); pO,_=orb(0); pOL,PL=orb(1)
    R=rv(i); e=np.hypot(R[:,2],.3); k=[int(np.argmin(abs(d['t']-t))) for t in R[:,0]]; near=np.array([abs(d['t'][j]-t)<.3/365 for j,t in zip(k,R[:,0])]); V=dict(nm=int(near.sum()))
    TI=np.array(w['x'][8:12]); sh=rvshape(R[:,0],w['P'],w['e'],w['T'],TI); m=w['K']*w['sg']*sh
    def wl(M,v,n): A=M/e[n][:,None]; q,*_=np.linalg.lstsq(A,v/e[n],rcond=None); return float(np.sum((v/e[n]-A@q)**2)),q
    n=near; one=np.ones(n.sum())[:,None]; XL=L(g[np.array(k)[n]],psi[np.array(k)[n]]); v=R[n,1]
    V['c'],V['cL']=wl(one,v,n)[0],wl(np.hstack([one,XL]),v,n)[0]; V['o'],q=wl(np.hstack([one,m[n][:,None]]),v,n); V['amp']=float(q[1]); V['oL'],q=wl(np.hstack([one,XL,m[n][:,None]]),v,n); V['ampL']=float(q[-1]); j=abs(R[:,1]-np.median(R[:,1]))
    return dict(id=i,gmin=float(np.abs(g).min()),pos=[p0,pL,pO,pOL],PL=PL,v=V,sepq=math.hypot(dx,dy)/1e3,dG=f(b,'phot_g_mean_mag')-f(a,'phot_g_mean_mag'),amp=S[i]['ipd_gof_harmonic_amplitude'],hi=S[i]['ipd_frac_high_gof'])
if __name__=='__main__':
    H=sorted([h for h in json.load(open('tri/h.json')) if h['ok']],key=lambda h:h['dark']['P'])
    with X() as x: Q=list(x.map(go,H))
    json.dump(Q,open('tri/light.json','w'))
    for h,q in zip(H,Q):
        v=q['v']; p=q['pos']; ok=p[1]-p[3]>25 and v['cL']-v['oL']>15 and abs(v['ampL']-1)<.3 and abs(q['PL']/h['free']['P']-1)<.2
        q['ok']=ok=bool(ok); print(h['id'],f"P{h['free']['P']:.2f} s{q['sepq']:.2f} dG{q['dG']:.1f} ipd {float(q['amp'] or 0):.2f}/{q['hi']} pos",*[f'{x:.0f}' for x in p],f"PL{q['PL']:.2f} vel n{v['nm']}/{h['nv']} {v['c']:.0f} {v['cL']:.0f} {v['o']:.0f} {v['oL']:.0f} amp{v['amp']:.2f} {v['ampL']:.2f}",'OK' if ok else '--')
    json.dump(Q,open('tri/light.json','w')); print(sum(q['ok'] for q in Q))
