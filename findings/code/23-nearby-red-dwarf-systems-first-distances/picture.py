import urllib.request,urllib.parse,numpy as np,os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import fits; from astropy.wcs import WCS
H=[('CDS/P/DSS2/NIR','Plate, far red','about 1995'),('CDS/P/2MASS/K','2MASS, infrared','1997'),('CDS/P/PanSTARRS/DR1/y','Pan-STARRS, near infrared','2010 to 2014')]
fig,ax=plt.subplots(1,3,figsize=(12,4.35)); ra,de=103.14,22.5152
for a,(h,l,t) in zip(ax,H):
    p='nbr/img/'+h.replace('/','_')+'.fits'
    if not os.path.exists(p): open(p,'wb').write(urllib.request.urlopen('https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=h,width=300,height=300,fov=50/3600,projection='TAN',coordsys='icrs',ra=ra,dec=de,format='fits')),timeout=90).read())
    f=fits.open(p)[0]; im=np.nan_to_num(f.data.astype(float)); W=WCS(f.header); m=np.median(im); s=1.48*np.median(abs(im-m))+1e-9
    a.imshow(np.arcsinh((im-m)/s/3),origin='lower',cmap='gray_r',vmin=-.7,vmax=np.arcsinh(np.percentile(im-m,99.7)/s/3)); y={'NIR':1995.5,'K':1997.9,'y':2012}[h.split('/')[-1]]-2017.5
    q=W.all_world2pix([[103.1416+y*405/3.6e6/np.cos(np.radians(de)),22.5127-y*839/3.6e6]],0)[0]; a.add_patch(plt.Circle(q,22,fc='none',ec='#d6336c',lw=1.8)); q=W.all_world2pix([[103.14150,22.51305]],0)[0]; a.add_patch(plt.Circle(q,22,fc='none',ec='#1c7ed6',lw=1.8)); a.set_xticks([]); a.set_yticks([]); a.set_title(f'{l}, {t}',fontsize=11,loc='left')
plt.tight_layout(); plt.savefig('nbr/j0652.png',dpi=95)
