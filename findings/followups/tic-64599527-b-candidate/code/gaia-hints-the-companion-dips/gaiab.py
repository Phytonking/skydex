"""Is B fainter when the dip comes? Gaia passes of the clean kind (the bright star's light stays out of B's window), compared with passes at a like scan angle."""
from ccd import *
c=ccd(B);T=table();th=(T['psi']-344.23+180)%360-180
med=np.median([np.nanmedian(v[1]) for v in c.values()]);R=[]
for t,v in c.items():
    j=abs(T['t']-t).argmin()
    if not np.isfinite(th[j]):continue
    f=v[1]/med;R.append((t,th[j],np.nanmean(f[1:]),np.nanstd(f[1:],ddof=1),T['h'][j],fov(v[3])))
R=np.array(R);clean=(R[:,2]<1.06)&(abs(abs(R[:,1])-90)>15);X=R[clean];print('passes',len(R),'clean kind',len(X))
def pred(i,w,pool):
    d=abs((X[:,1]-X[i,1]+180)%360-180);k=np.exp(-.5*(d/w)**2)*pool;k[i]=0
    return (np.nan,0) if k.sum()<1.5 else (np.average(X[:,2],weights=k),k.sum())
dip=abs(X[:,4])<.46
for w in(3,5,8,12):
    r=np.array([X[i,2]-pred(i,w,~dip)[0] for i in range(len(X))]);o=~dip&np.isfinite(r);s=r[o].std();s68=np.percentile(abs(r[o]),68);print('angle window %2d deg: other passes %d scatter %.4f (68%% %.4f) lowest %.4f'%(w,o.sum(),s,s68,r[o].min()),'| passes in the dip:',[(round(X[i,0]-2457000,2),'%.2f h'%X[i,4],'%.4f'%X[i,2],'%+.4f'%r[i],'%.1f sigma'%(r[i]/s),'lower: %d of %d'%((r[o]<=r[i]).sum(),o.sum())) for i in np.where(dip)[0]])
