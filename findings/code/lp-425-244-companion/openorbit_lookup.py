"""OpenOrbit v2.4 (arXiv:2612.30798) local lookup. oo.get(ids) -> {id: row dict}."""
import os,numpy as np
from astropy.io import fits
F=os.path.join(os.path.dirname(__file__),'../refs/openorbit/oo.fits')
_d=None
def table():
    global _d
    if _d is None: _d=fits.open(F,memmap=True)[1].data
    return _d
def get(ids,cols=('period_days','sigma_period_days','eccentricity','a0_mas','mass_function_msun','flag_bits','reduced_chi2_orbit')):
    d=table(); s=np.asarray(d['source_id']); out={}
    for i in ids:
        k=np.searchsorted(s,int(i))
        if k<len(s) and int(s[k])==int(i): r=d[int(k)]; out[str(i)]={c:(r[c].item() if hasattr(r[c],'item') else r[c]) for c in cols}
    return out
