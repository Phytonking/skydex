import sys,json,numpy as np; sys.path[:0]=['lib']; from aip_tap import aq
from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
R=[r for r in json.load(open('clu/hy4.json')) if F(r,'visibility_periods_used')>=10]
def geo(R,plx='parallax'):
    a,d,p=[np.array([F(r,k) for r in R]) for k in('ra','dec',plx)]; a,d=np.radians(a),np.radians(d)
    r=np.c_[np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]; e=np.c_[-np.sin(a),np.cos(a),0*a]; n=np.c_[-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)]; return r,e,n,p
V=np.array([-6.059,45.691,5.544]); C=np.array([17.16,41.26,13.69])
def dev(R,V,rot=0):
    r,e,n,p=geo(R); k=4.74047/p; pa=np.array([F(x,'pmra') for x in R])*k; pd=np.array([F(x,'pmdec') for x in R])*k
    ve,vn=e@V,n@V; c,s=np.cos(np.radians(rot)),np.sin(np.radians(rot)); ve,vn=c*ve-s*vn,s*ve+c*vn
    dv=np.hypot(pa-ve,pd-vn); ep=np.array([F(x,'parallax_error') for x in R]); ev=np.hypot(np.hypot(pa,pd)*ep/p,k*np.array([F(x,'pmra_error') for x in R])); return dv,ev,r*(1000/p)[:,None],r@V
if __name__=='__main__':
    rv=np.array([F(x,'radial_velocity') for x in R]); erv=np.array([F(x,'radial_velocity_error') for x in R])
    for it in range(3):
        dv,ev,X,vr=dev(R,V); D=np.linalg.norm(X-C,axis=1); m=(D<9)&(dv<1.5+2*ev); C=np.median(X[m],0); print(m.sum(),C,np.median((rv-vr)[m&(erv<1)]))
    def sel(rot,lo,hi):
        dv,ev,X,vr=dev(R,V,rot); D=np.linalg.norm(X-C,axis=1); return (D>=lo)&(D<hi)&(dv<1.5+2*ev)&(ev<2)&~(abs(rv-vr)>5+2*erv)
    for lo,hi in((0,10),(10,20)): print(lo,hi,'members',sel(0,lo,hi).sum(),'rotated',[int(sel(a,lo,hi).sum()) for a in(40,80,120,180,240,280,320)])
    dv,ev,X,vr=dev(R,V); D=np.linalg.norm(X-C,axis=1); M=[dict(r,D=float(D[i]),ddv=float(dv[i]),eev=float(ev[i]),vr=float(vr[i])) for i,r in enumerate(R) if sel(0,0,20)[i]]
    ids=[m['source_id'] for m in M]; G={}
    def g3(i): return [dict(r) for r in aq(f"select source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,ruwe from gaiadr3.gaia_source where source_id in ({','.join(ids[i:i+150])})")]
    for z in T(4).map(g3,range(0,len(ids),150)):
        for r in z: G[r['source_id']]=r
    N={}
    for t in('nss_two_body_orbit','nss_acceleration_astro','nss_non_linear_spectro','nss_multiple_orbits','nss_multiplicity'):
        for i in range(0,len(ids),150):
            for r in map(dict,aq(f"select distinct source_id from gaiadr4.{t} where source_id in ({','.join(ids[i:i+150])})")): N.setdefault(r['source_id'],[]).append(t[4:])
    for m in M:
        g=G.get(m['source_id']); m['g3']=g; m['nss']=N.get(m['source_id'],[])
        if not g: m['st']='no DR3 source'
        elif not np.isfinite(F(g,'parallax')): m['st']='no DR3 parallax'
        else:
            d3,e3,X3,_=dev([g],V); ok=np.linalg.norm(X3[0]-C)<20 and d3[0]<1.5+2*e3[0]; m['st']='ok' if ok else 'DR3 fails'; m['D3']=float(np.linalg.norm(X3[0]-C)); m['d3']=float(d3[0])
    json.dump(M,open('clu/mem.json','w'))
    for lo,hi in((0,10),(10,20)):
        for s in('ok','no DR3 source','no DR3 parallax','DR3 fails'):
            z=[m for m in M if m['st']==s and lo<=m['D']<hi]; print(lo,hi,s,len(z),'with DR4 companion',sum(bool(m['nss']) for m in z))
