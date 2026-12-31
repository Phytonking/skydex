"""Reads a TESS cutout; star image as a round Gaussian"""
import glob,re,sys,numpy as np
from astropy.io import fits
from multiprocessing import Pool
BIN=.25; H=7
def cut(f):
    h=fits.open(f); d=h[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); q=np.array(d['QUALITY']); ok=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2))&(np.abs(F).sum((1,2))>0)
    from astropy.wcs import WCS
    import warnings; warnings.simplefilter('ignore')
    w=WCS(h[2].header); x,y=w.all_world2pix(76.02325,-68.85547,0); return t[ok]+7000,F[ok],float(x),float(y)
def psf(x0,y0,s=.75):
    from math import erf
    e=lambda a:np.array([.5*(erf((i+.5-a)/s/2**.5)-erf((i-.5-a)/s/2**.5)) for i in range(15)]); return np.outer(e(y0),e(x0))
