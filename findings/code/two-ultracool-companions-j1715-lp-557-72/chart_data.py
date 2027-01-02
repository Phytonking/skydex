"""Chart data: DESI DR1 spectra in 20 angstrom steps, scaled to 1 at 8100-8300 angstrom."""
import pickle,numpy as np,csv
W,T=pickle.load(open('dsp/tpl.pkl','rb')); Z=np.load('dsp/spec.npz'); e=np.arange(6500,9760,20); o=csv.writer(open('dsp/spectra.csv','w')); o.writerow(['star','wavelength_angstrom','relative_flux'])
def b(w,f,v): k=np.digitize(w,e); return np.array([np.sum(f[m]*v[m])/v[m].sum() if (m:=(k==j)&(v>0)&np.isfinite(f)).sum()>1 else np.nan for j in range(1,len(e))])
t={x[0]:x for x in T}; n='2MASSI J1426316+155701'
L=[('LP 557-72 B',b(*Z['3712955457380322048'])),(f'{n} (M9)',b(W,t[n][4][0],t[n][4][1]**-2)),('2MASS J1715+1809, both stars',b(*Z['4548303300550138112']))]
c=e[:-1]+10
for a,y in L:
    y=y/np.nanmean(y[(c>8100)&(c<8300)])
    for l,v in zip(c,y):
        if v==v: o.writerow([a,l,round(float(v),3)])
