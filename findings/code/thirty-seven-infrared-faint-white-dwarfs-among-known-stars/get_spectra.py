import urllib.request,os,numpy as np,json
from astropy.io import fits
import importlib
def get(u,p):
    if not os.path.exists(p) or os.path.getsize(p)<5000:
        try: b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=300).read(); open(p,'wb').write(b)
        except Exception as e: return repr(e)[:90]
    return os.path.getsize(p)
O={}
for n,pl,mj,fi in (('J1135+1316',5376,55987,312),('J1205+5235',6682,56390,602),('J2258+0128',4290,55527,290)):
    f=f'spec-{pl:04d}-{mj}-{fi:04d}.fits'; p='irg/sp/'+f
    for v in ('v5_13_2','v5_13_0'):
        r=get(f'https://data.sdss.org/sas/dr17/eboss/spectro/redux/{v}/spectra/lite/{pl}/{f}',p); print(n,v,r)
        if isinstance(r,int): break
    if isinstance(r,int):
        d=fits.open(p)[1].data; O[n+' SDSS']=(10**d['loglam'],d['flux'],d['ivar'])
try: import healpy as hp; H=lambda a,d:hp.ang2pix(64,a,d,nest=True,lonlat=True)
except Exception:
    from astropy_healpix import HEALPix; import astropy.units as U; H=lambda a,d:int(HEALPix(64,'nested').lonlat_to_healpix(a*U.deg,d*U.deg))
for n,a,d,t in (('J1515-0119',228.81378,-1.33379,39627758367671554),('J2258+0128',344.57498,1.46965,39627826747410834)):
    h=int(H(a,d))
    for prog in('dark','bright'):
        p=f'irg/sp/coadd-{prog}-{h}.fits'; u=f'https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/main/{prog}/{h//100}/{h}/coadd-main-{prog}-{h}.fits'
        r=get(u,p); print(n,h,prog,r)
        if isinstance(r,int):
            f=fits.open(p); i=np.where(f['FIBERMAP'].data['TARGETID']==t)[0]
            if len(i):
                for b in 'BRZ': O[f'{n} DESI {prog} {b}']=(f[b+'_WAVELENGTH'].data.astype(float),f[b+'_FLUX'].data[i[0]].astype(float),f[b+'_IVAR'].data[i[0]].astype(float))
np.savez('irg/spec.npz',**{k:np.array(v,dtype=float) for k,v in O.items()}); print(list(O))
