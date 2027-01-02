"""Ordinary fast red dwarfs near the Sun (Gaia DR3 short-timescale list) with a light cycle of 1.2 to 4 hours like the two stars; all of them, in random order."""
import csv,numpy as np
R=[r for r in csv.DictReader(open('pool.csv'))];o=[]
for r in R:
    c=24/float(r['frequency']);M=float(r['phot_g_mean_mag'])+5*np.log10(float(r['parallax'])/100);v=4.74*np.hypot(float(r['pmra']),float(r['pmdec']))/float(r['parallax'])
    if 1.2<c<4 and float(r['amplitude_estimate'])<.25 and M>8:o.append((r['source_id'],r['ra'],r['dec'],'%.3f'%(c*60),'%.2f'%M,'%.0f'%v,r['phot_g_mean_mag'][:5],r['bp_rp'][:4]))
rg=np.random.default_rng(5);k=rg.permutation(len(o));print(len(R),'in the pool,',len(o),'fit,',len(k),'taken')
w=csv.writer(open('control.csv','w'));w.writerow('source_id ra dec cycle_min abs_mag sideways_kms g bp_rp'.split());[w.writerow(o[i]) for i in k]
