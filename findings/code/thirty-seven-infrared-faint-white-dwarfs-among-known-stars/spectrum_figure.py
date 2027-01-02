"""Three DESI DR1 spectra (from SPARCL, all exposures combined) against a black body matched below 5300 angstrom."""
import numpy as np,math,csv,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Z=np.load('dsp/spec.npz'); N=[('J1519+2136','1214994502274335360'),('J1515-0119','4418212520726313472'),('J2258+0128','2655449228235108224')]
e=np.arange(3650,9850,20); o=csv.writer(open('irg/spectra3.csv','w')); o.writerow(['star','wavelength_a','flux_1e-17','error']); fig,ax=plt.subplots(3,1,figsize=(8,9.5),sharex=True)
for a,(n,i) in zip(ax,N):
    w,f,v=Z[i]; k=np.digitize(w,e); q=np.array([(e[j-1]+10,np.sum(f[m]*v[m])/v[m].sum(),v[m].sum()**-.5) for j in range(1,len(e)) for m in [(k==j)&(v>0)] if m.sum()>3]).T
    for z in zip(*q): o.writerow([n,z[0],round(z[1],3),round(z[2],3)])
    w,f,s=q; B=lambda l,T:(5500/l)**5*(math.exp(1.4388e8/5500/T)-1)/(np.exp(1.4388e8/l/T)-1); m=w<5300
    c,T,A=min(((lambda A:(np.sum(((f[m]-A*B(w[m],T))/s[m])**2),T,A))(np.sum(f[m]*B(w[m],T)/s[m]**2)/np.sum((B(w[m],T)/s[m])**2)) for T in range(2500,15000,25)))
    r=np.average(f[abs(w-9000)<100],weights=s[abs(w-9000)<100]**-2)/(A*B(9000,T)); print(n,T,round(c/m.sum(),2),'at 9000:',round(r,2))
    a.plot(w,A*B(w,T),'--',color='#8a8a8a',lw=1.5,label='Plain glowing body matched to the blue half'); a.plot(w,f,color='#1c4e80',lw=1.2,label='DESI DR1 spectrum'); a.set_ylim(0); a.set_title(n,loc='left'); a.set_ylabel('Flux (10$^{-17}$ erg/s/cm$^2$/Å)'); a.spines[['top','right']].set_visible(False)
ax[0].legend(frameon=False); ax[2].set_xlabel('Wavelength (Å)'); plt.tight_layout(); plt.savefig('irg/three.webp',dpi=110)
