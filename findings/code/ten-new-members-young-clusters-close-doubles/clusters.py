import sys,json,numpy as np; sys.path[:0]=['lib']; from aip_tap import aq
from concurrent.futures import ThreadPoolExecutor as T
F=lambda r,k:float(r[k]) if r.get(k) not in(None,'','None') else np.nan
CL=dict(ComaBer=(186.0,26.0,11.64,-12.1,-9.0,-0.3),Pleiades=(56.6,24.1,7.36,19.95,-45.5,5.7),Praesepe=(130.05,19.65,5.42,-36.0,-12.9,34.9),AlphaPer=(51.9,48.9,5.72,22.9,-25.5,-.3),IC2602=(160.6,-64.4,6.58,-17.7,10.7,17.6),IC2391=(130.3,-53.0,6.60,-24.9,23.3,14.8),Blanco1=(0.85,-29.9,4.22,18.7,2.6,6.0),NGC2451A=(115.7,-38.3,5.19,-21.1,15.35,23.4))
C='source_id ra dec parallax parallax_error pmra pmra_error pmdec pmdec_error phot_g_mean_mag bp_rp ruwe radial_velocity radial_velocity_error visibility_periods_used'.split()
def b(a,d):
    a,d=np.radians(a),np.radians(d); return np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]),np.array([-np.sin(a),np.cos(a),0*a]),np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)])
def test(r,c,V,rot=0):
    a0,d0,p0=c[:3]; R,e,n=b(F(r,'ra'),F(r,'dec')); p,ep=F(r,'parallax'),F(r,'parallax_error'); dp=10*p0**2/1000
    if not abs(p-p0)<dp+3*ep: return False
    k=4.74047/p0; s,cs=np.sin(np.radians(rot)),np.cos(np.radians(rot)); ve,vn=cs*(e@V)-s*(n@V),s*(e@V)+cs*(n@V)
    # depth: allow the cluster's own distance range when turning motion into speed
    dv=np.hypot(F(r,'pmra')*k-ve,F(r,'pmdec')*k-vn); ev=k*np.hypot(F(r,'pmra_error'),F(r,'pmdec_error'))/1.41
    r['ddv'],r['eev']=float(dv),float(ev); return dv<1.5+2*ev
def run(nm):
    c=CL[nm]; R,e,n=b(c[0],c[1]); V=c[5]*R+4.74047/c[2]*(c[3]*e+c[4]*n); rad=np.degrees(10*c[2]/1000); Q={}
    def q(i):
        ring=np.sqrt(np.linspace(0,1,7)); lo,hi=ring[i]*rad,ring[i+1]*rad; pm=np.hypot(c[3],c[4])
        for o in(0,1):
            w=f"1=contains(point('ICRS',ra,dec),circle('ICRS',{c[0]},{c[1]},{hi}))"+(f" and 0=contains(point('ICRS',ra,dec),circle('ICRS',{c[0]},{c[1]},{lo}))" if lo>0 else '')+f" and parallax between {c[2]*.72} and {c[2]*1.35} and parallax_over_error>7 and pmra*pmra+pmdec*pmdec between {(pm*.7)**2} and {(pm*1.35)**2}"
            try: return [dict(r) for r in aq(f"select {','.join(C)} from gaiadr4.gaia_source where {w}")]
            except Exception as x: err=x
        print(nm,'ERR',i,repr(err)[:80]); return []
    for z in T(4).map(q,range(6)):
        for r in z: Q[r['source_id']]=r
    Q=[r for r in Q.values() if F(r,'visibility_periods_used')>=10]; rt=[int(sum(test(r,c,V,a) for r in Q)) for a in(40,90,180,270,320)]
    M=[dict(r) for r in Q if test(r,c,V)]; ids=[m['source_id'] for m in M]; G={}; N={}
    for i in range(0,len(ids),150):
        l=','.join(ids[i:i+150])
        for r in map(dict,aq(f"select source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,ruwe from gaiadr3.gaia_source where source_id in ({l})")): G[r['source_id']]=r
        for t in('nss_two_body_orbit','nss_acceleration_astro','nss_non_linear_spectro','nss_multiple_orbits','nss_multiplicity'):
            for r in map(dict,aq(f"select distinct source_id from gaiadr4.{t} where source_id in ({l})")): N.setdefault(r['source_id'],[]).append(t[4:])
    for m in M:
        g=G.get(m['source_id']); m['g3']=dict(g) if g else None; m['nss']=N.get(m['source_id'],[]); m['cl']=nm
        m['st']='no DR3 source' if not g else 'no DR3 parallax' if not np.isfinite(F(g,'parallax')) else 'ok' if test(dict(g),c,V) else 'DR3 fails'
        m['wd']=bool(F(m,'phot_g_mean_mag')+5*np.log10(c[2])-10>9.7+3.3*F(m,'bp_rp') and F(m,'bp_rp')<1.6)
    print(nm,'field',len(Q),'members',len(M),'rotated',rt,{s:(sum(m['st']==s for m in M),sum(m['st']==s and bool(m['nss']) for m in M)) for s in('ok','no DR3 source','no DR3 parallax','DR3 fails')},'WD',sum(bool(m['wd']) for m in M),flush=True); json.dump(M,open(f'clu/m_{nm}.json','w'))
for nm in sys.argv[1:] or CL: run(nm)
