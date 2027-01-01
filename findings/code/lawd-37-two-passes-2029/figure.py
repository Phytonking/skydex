import sys,re,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates
src=open('predict.py').read().split('# control')[0].replace('os.path.abspath(__file__)','"x"'); exec(src)
Hh=fits.open('lawd/fits/hst_15961_01_wfc3_uvis_f814w_ie4d01_drc.fits'); im=Hh[1].data.astype(float); w=WCS(Hh[1].header); c=np.cos(np.radians(S[1]))
g=np.linspace(-1800,1800,721); E,N=np.meshgrid(-g,g); x,y=w.all_world2pix(S[0]+E/3.6e6/c,S[1]+N/3.6e6,0); z=map_coordinates(np.nan_to_num(im),[y,x],order=1)
fig,a=plt.subplots(figsize=(9,9)); v=np.percentile(z,[20,99.7]); a.imshow(z,origin='lower',extent=(1.8,-1.8,-1.8,1.8),cmap='gray',vmin=v[0],vmax=v[1])
T=np.arange(2028.3,2030.6,1/365.25); X,Y,_,_=track(T); a.plot(X/1e3,Y/1e3,color='#ffb000',lw=2)
for yy,l in ((2029.0,'Jan 2029'),(2029.379,'19 May'),(2029.527,'12 Jul'),(2029.84,'Nov 2029')):
    i=abs(T-yy).argmin(); a.plot(X[i]/1e3,Y[i]/1e3,'o',color='#ffb000',ms=8); a.annotate(l,(X[i]/1e3,Y[i]/1e3),xytext=(0,16 if 'Jan' in l or 'Dec' in l else -26),textcoords='offset points',color='#ffb000',fontsize=14,ha='center')
p=D[3] if False else min(D,key=lambda d:abs(d['t']-2019.859))
for k,dy in(('A',.17),('B',.17)): a.annotate('Star '+k,(p[k][0]/1e3,p[k][1]/1e3+dy),color='#7fd4ff',fontsize=16,ha='center',weight='bold')
a.plot([1.6,1.1],[-1.6,-1.6],color='w',lw=3); a.text(1.35,-1.52,'0.5 arcsec',color='w',fontsize=14,ha='center'); a.set_xlim(1.8,-1.8); a.set_ylim(-1.8,1.8); a.axis('off'); plt.subplots_adjust(0,0,1,1); plt.savefig('lawd/path.png',dpi=100)
