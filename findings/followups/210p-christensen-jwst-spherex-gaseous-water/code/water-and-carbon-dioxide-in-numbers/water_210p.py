"""Water at comet 210P: amount from Webb's public cubes, growth with the circle, a comet with a printed amount (238P) as a test, and SPHEREx six days earlier.
Needs numpy, astropy. Four files (47 or 44 MB each) from https://stpubdata.s3.amazonaws.com/jwst/public/ into the folder named on the command line:
  jw12499/L3/t/o002/jw12499-o002_t001_nirspec_prism-clear_s3d.fits (210P)   jw12499/L3/t/o001/jw12499-o001_t002_nirspec_prism-clear_s3d.fits (its empty sky)
  jw01252/L3/t/o006/jw01252-o006_t003_nirspec_prism-clear_s3d.fits (238P)   jw01252/L3/t/o007/jw01252-o007_t003_nirspec_prism-clear_s3d.fits (its empty sky)
run: python water_210p.py FOLDER"""
import sys, glob, numpy as np
from astropy.io import fits
AU, H, C = 1.495978707e11, 6.62607e-34, 2.998e8
G1, TAU, WL = 3.2e-4, 83000., 2.68e-6                       # photons per molecule and second at 1 au; life in seconds at 1 au; middle of the band

def column(r, D, rho):
    "molecules in a circle of rho arcseconds when one a second leaves the nucleus: straight flight at 0.8/sqrt(r) km/s, life 83,000 s x r^2"
    R = rho/206265*D*AU; v = 800/r**.5; L = v*TAU*r*r
    s = R*(np.arange(4000)+.5)/4000; th = (np.arange(400)+.5)/400*np.pi/2           # s: distance from the line of sight, th: angle along it
    return float((np.exp(-s[:, None]/np.cos(th)/L).mean(1)/(4*v)*2*np.pi).sum()*R/4000)
def kg(flux, r, D, rho): return flux*4*np.pi*(D*AU)**2/(column(r, D, rho)*G1/r**2*H*C/WL)*18.015*1.6605e-27

def cube(folder, name):
    with fits.open(glob.glob(f'{folder}/*{name}*s3d.fits')[0]) as h:
        c = h['SCI'].data.astype(float); c[(h['DQ'].data & 1) != 0] = np.nan; c[h['WMAP'].data == 0] = np.nan
        return c, h['SCI'].header['CRVAL3']+.005*np.arange(len(c))
def circle(I, x, y, rho):
    "light in a circle, pixels at the edge by their share; MJy/sr -> W/m2/Hz"
    yy, xx = np.mgrid[:I.shape[0], :I.shape[1]]; g = (np.arange(7)-3)/7
    s = sum((np.hypot(yy+a-y, xx+b-x) <= rho*10).astype(float) for a in g for b in g)/49
    return np.nansum(I*s)*(.1/206265)**2*1e-20
def comet(folder, on, off, r, D, name):
    A, l = cube(folder, on); B, _ = cube(folder, off); A = A-np.nanmedian(B.reshape(len(B), -1), 1)[:, None, None]
    lo, hi, w = (l > 2.45) & (l < 2.57), (l > 2.80) & (l < 2.92), (l >= 2.62) & (l <= 2.74)
    a, b = np.nanmean(A[lo], 0), np.nanmean(A[hi], 0); line = lambda q: a+(b-a)*(q-2.51)/.35
    W = np.nansum([(A[i]-line(l[i]))*C/(l[i]*1e-6)**2*.005e-6 for i in np.flatnonzero(w)], 0)         # water light, integrated over color
    K = np.nan_to_num((a+b)/2); yy, xx = np.mgrid[:K.shape[0], :K.shape[1]]; K[np.hypot(yy-26, xx-26) > 15] = 0
    j, i = np.unravel_index(K.argmax(), K.shape); m = np.hypot(yy-j, xx-i) < 2.6; x, y = (K*xx*m).sum()/(K*m).sum(), (K*yy*m).sum()/(K*m).sum()
    F = {q: circle(W, x, y, q) for q in (.2, .3, .5, .8, 1.0, 1.2)}
    print(f'\n{name}: Sun {r} au, Earth {D} au\n circle   water light    amount')
    for q, f in F.items(): print(f'  {q:.1f}"   {f:.3e} W/m2   {kg(f, r, D, q):.2f} kg/s')
    print('  growth of the light with the circle, 0.3" to 1.2": power %.2f' % (np.log(F[1.2]/F[.3])/np.log(4)))
    S = np.array([circle(A[i]-line(l[i]), x, y, 1.0) for i in range(len(l))]); return S, l, F

def blur_share(fw, pix, rho, ring=None, n=9):
    "a cloud that falls as 1/distance, blurred: light in the circle (less the ring's middle value) over the unblurred light in the circle"
    N = 2*int(26*n)+1; h = pix/n; x = (np.arange(N)-N//2)*h; X, Y = np.meshgrid(x, x); R = np.hypot(X, Y); I = 1/np.maximum(R, h/3.5)
    k = np.exp(-.5*(x/(fw/2.3548))**2); k /= k.sum(); K = np.fft.rfft2(np.fft.ifftshift(np.outer(k, k))); I = np.fft.irfft2(np.fft.rfft2(I)*K, s=I.shape)
    c = R <= rho; s = I[c].sum()*h*h; s -= np.median(I[(R > ring[0]) & (R < ring[1])])*c.sum()*h*h if ring else 0
    return s/(2*np.pi*rho)

if __name__ == '__main__':
    d = sys.argv[1]
    comet(d, 'jw01252-o006', 'jw01252-o007', 2.428, 2.091, '238P, 8 September 2022, printed amount 0.30 +- 0.03 kg/s')
    S, l, F = comet(d, 'jw12499-o002', 'jw12499-o001', 1.608, 1.247, '210P, 17 February 2026')
    # SPHEREx, 12 February 2026: Webb's own spectrum through SPHEREx's filters, grown to SPHEREx's circle
    col, FW = np.array([2.5745, 2.6442, 2.7153, 2.7893]), 1/35.3
    grow = column(1.533, 1.244, 12.3)/column(1.608, 1.247, 1.0)*(1.608/1.533)**2*blur_share(6.4, 6.15, 12.3, (30.75, 55.35))/blur_share(.18, .1, 1.0)
    T = np.array([np.nansum(np.nan_to_num(S)*q)/q.sum() for q in (np.where((l > 2.3) & (l < 3.1), np.exp(-.5*((l-c)/(c*FW/2.3548))**2), 0) for c in col)])*1e29*grow
    print('\nSPHEREx 12 February against Webb 17 February (growth factor %.2f); steady light left free' % grow)
    for n, v, e in (('our measurement ', [.557, 1.528, 1.874, .604], [.066, .054, .053, .070]), ("the page's table", [.4043, 1.5397, 1.7833, .4575], [.06]*4)):
        v, e = np.array(v), np.hypot(e, .03*np.array(v)); M = np.stack([T, np.ones(4)], 1)/e[:, None]; V = np.linalg.inv(M.T@M); p = V@(M.T@(v/e))
        print('  %s: SPHEREx / Webb = %.2f +- %.2f, steady light %.2f mJy' % (n, p[0], V[0, 0]**.5, p[1]))
