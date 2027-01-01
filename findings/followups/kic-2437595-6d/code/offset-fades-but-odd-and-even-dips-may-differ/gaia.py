"""Gaia DR4 signs of a hidden companion, against stars of the same brightness within a quarter of a degree."""
import csv,numpy as np
r=list(csv.DictReader(open('d/like.csv')));me=[x for x in r if x['source_id']=='2051293014985318528'][0];print(len(r),'stars, G 17.6-18.0')
for k in('ruwe','ipd_frac_multi_peak','ipd_gof_harmonic_amplitude','astrometric_excess_noise'):v=np.array([float(x[k] or 'nan') for x in r]);print('%-28s target %.3f median %.3f, higher than the target: %.0f%%'%(k,float(me[k]),np.nanmedian(v),100*np.nanmean(v>float(me[k]))))
