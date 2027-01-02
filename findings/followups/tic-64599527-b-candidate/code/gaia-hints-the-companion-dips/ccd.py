"""Gaia's nine single detector readings of B at every pass."""
from pas import *
def ccd(i):
    o={}
    for r in csv.DictReader(open('d/cc_'+i)):
        t=nums(r['af_obs_time']) if r['af_obs_time'] else np.array([np.nan]);f=nums(r['af_flux']) if r['af_flux'] else np.array([np.nan]);e=nums(r['af_flux_error']) if r['af_flux_error'] else np.array([np.nan]);g=np.isfinite(t)&np.isfinite(f)
        if g.sum()<4:continue
        o[np.nanmean(t)+(2455197.5 if np.nanmean(t)<1e5 else 0)]=(t,f,e,r['transit_id'],r)
    return o
def fov(tid):return (int(tid)>>15)&3
if __name__=='__main__':
    c=ccd(B);T=table();med=np.median([np.nanmedian(v[1]) for v in c.values()]);th=(T['psi']-344.23+180)%360-180
    for t in sorted(c):
        j=abs(T['t']-t).argmin();v=c[t];print('%8.2f tel %d ang %6.1f h %6.2f %s'%(t-2457000,fov(v[3]),th[j],T['h'][j],'<<' if abs(T['h'][j])<.9 else '  '),' '.join('%.3f'%x for x in v[1]/med),'| e %.3f'%np.nanmedian(v[2]/med))
