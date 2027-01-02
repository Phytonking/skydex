"""Does DESI DR1 hold more than one exposure of any of the seven stars? Speeds of single exposures from DESI's stellar catalogue."""
import glob,csv,numpy as np
from astropy.io import fits
for r in csv.DictReader(open('seven.csv')):
    for f in sorted(glob.glob('d/rv/*.fits')):
        h=fits.open(f);a=h['RVTAB'].data;b=h['FIBERMAP'].data;k=(abs(a['TARGET_DEC']-float(r['dec_deg']))<.0006)&(abs(a['TARGET_RA']-float(r['ra_deg']))<.001)
        for i in np.flatnonzero(k):print(r['star'],f[5:-5],'exposure',b['EXPID'][i],'start MJD %.5f, %.0f s, speed %.1f +- %.1f km/s, warning flag %d; finding %s'%(b['MJD'][i],b['EXPTIME'][i],a['VRAD'][i],a['VRAD_ERR'][i],a['RVS_WARN'][i],r['speed_measured_kms']))
