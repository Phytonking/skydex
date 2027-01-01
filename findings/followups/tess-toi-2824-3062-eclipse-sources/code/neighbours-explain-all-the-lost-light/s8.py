import numpy as np,glob
from astropy.io import fits
from astropy.wcs import WCS
f=glob.glob('d/tc_a_8/*.fits')[0]; h=fits.open(f); d=h[1].data; t=d['TIME']; q=d['QUALITY']; F=d['FLUX']; k=np.isfinite(t); o=k&(q==0)
print('sector 8: days %.2f to %.2f, %d pictures, %d with a clean flag, median light %.1f, camera %s chip %s, star at pixel'%(t[k][0],t[k][-1],k.sum(),o.sum(),np.nanmedian(F[k]),h[2].header.get('CAMERA',h[0].header.get('CAMERA')),h[0].header.get('CCD')),np.round(WCS(h[2].header).all_world2pix(117.6801597,-28.3216591,0),1)); print('columns with light:',int((np.nanmedian(F[k],0)>0).any(0).sum()),'of 13; zero pixels',int((np.nanmedian(F[k],0)==0).sum()),'of 169')
