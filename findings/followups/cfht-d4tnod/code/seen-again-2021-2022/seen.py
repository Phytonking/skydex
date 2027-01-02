"""Adds 20 public pictures of one night along the path of a body and prints how strongly it stands out. Needs numpy, scipy and astropy.
    python3 seen.py pictures-d4tnod.csv 2021      (or 2022, or the other table)
Loads about 100 MB once into the folder "pictures", five seconds apart, from NOIRLab's Astro Data Archive (Dark Energy Camera, one chip of each exposure). If the archive doesn't answer, start again later: what is loaded stays.
Each picture is laid on one grid of the sky. The middle value of all pictures is what stands still, stars and galaxies; it is taken off. Places of bright stars are left out. The rest is added twice: along the body's path and, as a test, along the same path run backwards."""
import csv,os,sys,time,urllib.request,warnings,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import binary_dilation,gaussian_filter,map_coordinates
warnings.simplefilter('ignore'); PX=.263
rows=[r for r in csv.DictReader(open(sys.argv[1])) if r['middle_UTC'].startswith(sys.argv[2])]; os.makedirs('pictures',exist_ok=True)
ra=np.array([float(r['ra_deg']) for r in rows]); de=np.array([float(r['dec_deg']) for r in rows]); r0,d0=ra.mean(),de.mean(); east=(ra-r0)*np.cos(np.radians(d0))*3600; north=(de-d0)*3600
half=int((max(abs(east).max(),abs(north).max())+22)/PX); g=np.arange(-half,half+1)*PX; E,N=np.meshgrid(g,g); R=r0+E/3600/np.cos(np.radians(d0)); D=d0+N/3600; cube=[]
for r in rows:
    f='pictures/'+r['file']
    if not os.path.exists(f):
        q=urllib.request.Request(r['link'],headers={'User-Agent':'catalog-check/1.0'})
        try: b=urllib.request.urlopen(q,timeout=120).read()
        except OSError as e: sys.exit(f'The archive did not send {r["file"]} ({e}). Start again later, the program goes on from there.')
        open(f,'wb').write(b); time.sleep(5)
    with fits.open(f,memmap=False) as h: a=h[1].data.astype(float); w=WCS(h[1].header); s=10**(-.4*(h[0].header.get('MAGZERO',h[1].header.get('MAGZERO',30))-30))
    x,y=w.all_world2pix(float(r['ra_deg']),float(r['dec_deg']),0)
    if not(0<=x<a.shape[1] and 0<=y<a.shape[0]): sys.exit(f'{r["file"]}: the place of the body is not on this chip')
    x,y=w.all_world2pix(R.ravel(),D.ravel(),0); c=map_coordinates(a,[y,x],order=1,mode='constant',cval=np.nan).reshape(R.shape); c=(c-np.nanmedian(c))*s; cube.append(c)
cube=np.array(cube); still=np.nanmedian(cube,0); diff=cube-still; noise=np.array([1.48*np.nanmedian(abs(d-np.nanmedian(d))) for d in diff]); k=np.arange(-45,46)*PX
bright=binary_dilation(gaussian_filter(np.nan_to_num(still),1)>2*np.median(noise),iterations=3); diff[:,bright]=np.nan   # stars leave rests, so their places are left out
def along(sign):
    top=bottom=0
    for d,s,e,n in zip(diff,noise,east,north):
        Y,X=np.meshgrid((k+sign*n)/PX+half,(k+sign*e)/PX+half,indexing='ij'); ok=np.isfinite(d)&(abs(d)<12*s); top=top+map_coordinates(np.where(ok,d,0),[Y,X],order=1)/s**2; bottom=bottom+map_coordinates(ok.astype(float),[Y,X],order=1)/s**2
    m=gaussian_filter(top,.5/PX)/np.sqrt(np.maximum(gaussian_filter(bottom,.5/PX),1e-9)); m[bottom<.4*bottom.max()]=0; v=m[m!=0]; return (m-np.median(v))*(m!=0)/(1.48*np.median(abs(v-np.median(v))))
for name,sign in(('along the path of the body',1),('along the same path backwards',-1)):
    m=along(sign); i=np.unravel_index(m.argmax(),m.shape); print(f'{name}: signal {m[43:48,43:48].max():.1f} at the foretold place; the strongest spot within 11 arcseconds has {m.max():.1f}, {np.hypot(*(np.array(i)-45))*PX:.1f} arcseconds away from it')
