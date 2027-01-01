import urllib.request,urllib.parse,numpy as np,os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import fits; from astropy.wcs import WCS
H=[('CDS/P/2MASS/K','2MASS, infrared','1999',1999.5),('CDS/P/PanSTARRS/DR1/y','Pan-STARRS, near infrared','2010 to 2014',2012)]
fig,ax=plt.subplots(1,2,figsize=(9,4.75)); ra,de=288.2335,-1.7098
for a,(h,l,t,y) in zip(ax,H):
    try: b=urllib.request.urlopen('https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=h,width=300,height=300,fov=30/3600,projection='TAN',coordsys='icrs',ra=ra,dec=de,format='fits')),timeout=90).read()
    except Exception as e: print(h,e); continue
    p='ldw/'+h.replace('/','_')+'.fits'; open(p,'wb').write(b); f=fits.open(p)[0]; im=np.nan_to_num(f.data.astype(float)); W=WCS(f.header); m=np.median(im); s=1.48*np.median(abs(im-m))+1e-9
    a.imshow(np.arcsinh((im-m)/s/3),origin='lower',cmap='gray_r',vmin=-.7,vmax=np.arcsinh(np.percentile(im-m,99)/s/3))
    for e,c in ((1999.5,'#1c7ed6'),(2017.5,'#d6336c')):
        q=W.all_world2pix([[288.23321+(e-2017.5)*-150.5/3.6e6,-1.71085+(e-2017.5)*-405.7/3.6e6]],0)[0]; a.add_patch(plt.Circle(q,20,fc='none',ec=c,lw=1.8))
    a.set_xticks([]); a.set_yticks([]); a.set_title(f'{l}, {t}',fontsize=11,loc='left')
plt.tight_layout(); plt.savefig('ldw/j1912.png',dpi=95)
