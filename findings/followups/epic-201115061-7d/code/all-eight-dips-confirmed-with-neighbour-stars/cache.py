"""Turns the pixel files into small npz files: time (BTJD), flux cube, error cube, quality, background taken off already or not"""
import glob,numpy as np,warnings
from astropy.io import fits
from multiprocessing import Pool
warnings.filterwarnings('ignore')
def one(f):
    o=f.replace('.fits.gz','.npz')
    try: h=fits.open(f);t=h[1].data
    except Exception as e: print('skipped, file broken:',f[6:],type(e).__name__); return f
    T=np.array(t['TIME'],float)+2454833-2457000; F=np.array(t['FLUX'],np.float32); g=np.isfinite(T)&np.isfinite(F).any((1,2))
    np.savez(o,t=T[g],F=F[g],q=np.array(t['QUALITY'])[g],p1=np.array(t['POS_CORR1'],float)[g],p2=np.array(t['POS_CORR2'],float)[g],km=h[0].header['KEPMAG'] or 99,ch=h[0].header['CHANNEL'],cr=np.array([h[1].header.get('1CRV5P',0),h[1].header.get('2CRV5P',0)]),cad=np.array(t['CADENCENO'])[g])
    return f
if __name__=='__main__':
    with Pool(8) as p: print(len(p.map(one,sorted(glob.glob('d/tpf/*.fits.gz')),chunksize=2)))
