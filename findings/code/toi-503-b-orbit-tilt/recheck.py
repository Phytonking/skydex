"""A short check of the direction and the tilt, in about half a minute. Needs numpy.
Average line profiles of the star (46 exposures) minus their mean outside the crossing leave the light that the brown dwarf blocks.
Model: a grid over the blocked part of a star that turns like a solid body. Free: tilt and strength. Every exposure may have its own level and slope."""
import csv, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P, AR, B, K, VSINI, WIDTH = 3.67735535, 7.27, .967, .077, 25., 6.      # period (days), orbit size, closest approach, size (all in star radii); km/s
g = np.linspace(-1, 1, 25); gx, gy = np.meshgrid(g, g); disk = gx**2+gy**2 <= 1; gx, gy = K*gx[disk], K*gy[disk]
def centre(v, mean):
    """The star's own speed: middle of its average line, from the points left and right of it at six depths."""
    lo, hi = mean.min(), np.median(mean[abs(v) > 50]); i = mean.argmin(); mids = []
    for f in (.3, .4, .5, .6, .7, .8):
        y = lo+f*(hi-lo); mids.append((np.interp(y, mean[:i+1][::-1], v[:i+1][::-1])+np.interp(y, mean[i:], v[i:]))/2)
    return np.mean(mids), np.ptp(mids)
def track(hours, v, lam):
    out = np.zeros((len(hours), len(v)))
    for i, h in enumerate(hours):
        for dt in (-.03, 0, .03):                                      # an exposure lasts 5 minutes
            a = 2*np.pi*(h+dt)/24/P; x = AR*np.sin(a)+gx; y = B*np.cos(a)+gy; r2 = x*x+y*y; on = r2 < 1
            if on.any() and abs(h) < 2:
                light = 1-.5*(1-np.sqrt(1-r2[on])); vel = VSINI*(x[on]*np.cos(lam)-y[on]*np.sin(lam))
                out[i] += (light[:, None]*np.exp(-.5*((v-vel[:, None])/WIDTH)**2)).sum(0)/3
    return out
for name in ('all', 'green', 'red'):
    R = list(csv.reader(open(f'data/line-profiles-{name}.csv'))); v = np.array([float(c[1:]) for c in R[0][3:]]); X = np.array(R[1:], float)
    hours, out, prof = X[:, 1], X[:, 2] == 1, X[:, 3:]; zero, skew = centre(v, prof[out].mean(0)); v = v-zero; use = abs(v) < 45; v, prof = v[use], prof[:, use]
    D = prof-prof[out].mean(0); A = np.c_[np.ones(len(v)), v/45]; Q = np.linalg.qr(A)[0]; clean = lambda m: m-(m@Q)@Q.T
    D = clean(D); noise = D[out].std()*1.02
    C = np.array([np.mean(D[out][:, k:]*D[out][:, :D.shape[1]-k])/np.mean(D[out]**2) for k in range(6)]); corr = 1+2*C[1:].clip(0).sum()   # neighbouring points are not independent
    def fit(shift=0):
        res = []
        for deg in np.arange(-180, 180, 1. if shift == 0 else 2.):
            M = clean(track(hours, v-shift, np.radians(deg))); s = (M*D).sum()/(M*M).sum(); res.append((((D-s*M)**2).sum()/noise**2/corr, deg, s))
        return np.array(res)
    F = fit(); ok = F[:, 2] > 0; best = F[ok][F[ok][:, 0].argmin()]; back = F[ok & (abs(F[:, 1]) > 90)][:, 0].min()
    near = F[ok & (abs(F[:, 1]-best[1]) < 40)]; err = np.ptp(near[near[:, 0] < best[0]+1][:, 1])/2
    print(f'{name}: star at {zero:+.2f} km/s on this scale (between depths: {skew:.2f}); tilt {best[1]:+.0f} degrees (noise alone: about {max(err, .5):.1f}); orbits against the spin fit worse by {back-best[0]:.0f} in chi-squared; no crossing at all is worse by {(D**2).sum()/noise**2/corr-best[0]:.0f}')
    if name == 'all':
        S = fit(1.); S = S[S[:, 2] > 0]; print(f'   moving the zero of the speed by 1 km/s changes the tilt to {S[S[:, 0].argmin()][1]:+.0f} degrees')
