import glob,re,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from stars import S
for n in ('an',):
    for f in sorted(glob.glob(f'd/t/{n}/*/*.fits'),key=lambda f:int(f.split('/')[3])):
        h=fits.open(f);I=np.nanmedian(h[1].data['FLUX'],0);x,y=WCS(h[2].header).all_world2pix(S[n][0],S[n][1],0);H=h[1].header
        print(f.split('/')[3],'cam',h[0].header['CAMERA'],h[0].header['CCD'],'x,y %.2f %.2f'%(x,y),'corner',H.get('1CRV5P'),H.get('2CRV5P'),'zero columns',(I==0).all(0).sum(),'rows',(I==0).all(1).sum(),'max',I.max())
