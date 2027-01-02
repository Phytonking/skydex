"""TIC 64599527: Gaia's brightness of companion B alone at every pass, with the scan angle; which passes fall in the 3.232-d dips?"""
import csv,numpy as np
csv.field_size_limit(10**9)
A,B='5611405700286465024','5611405700298272512';P,T0=3.23208029,2460700.696587
nums=lambda s:np.array([float(x) if x.strip() not in('','null') else np.nan for x in s.strip('()').split(',')])
def angles():
    o=[]
    for i in(A,B):
        for r in csv.DictReader(open('d/as_'+i)):
            t=nums(r['obs_time_tcb']);a=nums(r['scan_pos_angle']) if r['scan_pos_angle'] else np.array([np.nan]);t=t[np.isfinite(t)];a=a[np.isfinite(a)]
            if len(a) and len(t):o.append((t[0],a.mean()))
    return np.array(sorted(o))
def phot(i):
    o=[]
    for r in csv.DictReader(open('d/ph_'+i)):
        if r['g_obs_time'] and r['g_flux']:o.append((float(r['g_obs_time'])+2455197.5,float(r['g_flux']),float(r['g_flux_error']),sum(f!=0 for f in nums(r['phot_ccd_proc_flags'])[1:10]),float(r['rp_flux'] or 'nan')))
    return np.array(o)
an=angles()
def table():
    b=phot(B);a=phot(A);q=b[:,0];g=an[:,0]/1e9/86400;g=g if g[0]>1e5 else g
    off=2455197.5;t=g+off;j=np.abs(t[:,None]-q).argmin(0);d=(t[j]-q)*1440;psi=np.where(abs(d)<30,an[j,1],np.nan)
    ja=np.abs(a[:,0][:,None]-q).argmin(0);fa=np.where(abs(a[ja,0]-q)<.01,a[ja,1]/np.median(a[:,1]),np.nan)
    h=(((q-T0)/P+.5)%1-.5)*P*24;return dict(t=q,f=b[:,1]/np.median(b[:,1]),e=b[:,2]/np.median(b[:,1]),fl=b[:,3],rp=b[:,4],psi=psi%360,h=h,fa=fa,d=d)
if __name__=='__main__':
    T=table();print('passes',len(T['t']),'with angle',np.isfinite(T['psi']).sum(),'match min',np.nanmax(abs(T['d'])))
    th=(T['psi']-344.23+180)%360-180;al=1.635*np.cos(np.radians(th))
    for i in np.argsort(th):print('%8.1f angle from the A-B line %6.1f  along %5.2f  flux %.4f +- %.4f  flags %d  h %6.2f %s'%(T['t'][i]-2457000,th[i],al[i],T['f'][i],T['e'][i],T['fl'][i],T['h'][i],'<<<<' if abs(T['h'][i])<.9 else ''))
