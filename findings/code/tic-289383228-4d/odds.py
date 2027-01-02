#!/usr/bin/env python3
"""TIC 289383228: how likely is it that the dips are something else than a planet of this star? Calculated with TRICERATOPS (Giacalone et al. 2021; pip install triceratops).   python3 odds.py [runs] [first seed]
odds_light.csv: 41 dips of the official light folded, in steps of 20 minutes, each dip against the light beside it.
odds_background.csv: Gaia DR3 stars within 0.18 degrees of the star plus an invented fainter tail (1.4 times as many stars per magnitude, 4 magnitudes further); their masses and colours are rough estimates from the Gaia colour.
An unseen star is allowed inside the limits LIMIT (separation in arcsec, magnitudes fainter: what Gaia would have seen next to a star of this brightness, taken cautiously); beyond 7 arcsec the images exclude it (position.py).
Gaia's RUWE (0.90) and its steady speed (28 visits) are NOT used in the number; both speak against an unseen star, so they could only make it smaller."""
import csv, os, sys, warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, triceratops.triceratops as tr
from scipy.special import logsumexp
from pytransit import QuadraticModel
if not hasattr(QuadraticModel, 'evaluate_pv'): QuadraticModel.evaluate_pv = lambda s, p, ldc, copy=True: s.evaluate(p[:, 0].copy(), ldc, *[p[:, k].copy() for k in range(1, 7)])          # renamed in newer PyTransit
os.chdir(os.path.dirname(os.path.abspath(__file__))); runs, first = [int(x) for x in sys.argv[1:3]] + [4, 0][len(sys.argv) - 1:]
TIC, P, RA, DEC, PLX = 289383228, 4.11888, 48.5975701, 74.1898166, 5.581; M, R, T = 1.08, 1.19, 5936; G, c = 10.487, 0.787          # mass, radius (Sun = 1) and temperature; Gaia G and BP-RP
LIMIT = [(0, 0), (.7, .5), (1, 2), (1.5, 3.5), (2, 4.5), (3, 6), (4, 7), (5, 8), (7, 8), (7.01, 20), (9, 20)]; open('limit_%d.txt' % first, 'w').write(''.join('%s,%s\n' % q for q in LIMIT))
tess = lambda g, x: g - .00522555 * x**3 + .0891337 * x**2 - .633923 * x + .0324473; L = list(csv.DictReader(open('odds_light.csv')))
x, y, e = (np.array([float(r[k]) for r in L]) for k in ('hours', 'flux_change_ppm', 'error_ppm')); depth = -1e-6 * float(np.median(np.sort(y[abs(x) < 1.3]))); m = abs(x) < 6.4
row = {'ID': TIC, 'Tmag': tess(G, c), 'Jmag': G + .029 - 1.4 * c, 'Hmag': G + .1621 - 1.968 * c + .1328 * c * c, 'Kmag': G + .1885 - 2.092 * c + .1345 * c * c, 'ra': RA, 'dec': DEC, 'mass': M, 'rad': R, 'Teff': T, 'plx': PLX, 'fluxratio': 1., 'tdepth': depth, 'sep (arcsec)': 0., 'PA (E of N)': 0.}
t = tr.target.__new__(tr.target)
for k, v in dict(ID=TIC, mission='TESS', sectors=np.array([]), search_radius=8, N_pix=18, background_population_source='gaia', trilegal_fname='odds_background.csv', trilegal_url=None, stars=pd.DataFrame([row]), TESS_images=[], col0s=[], row0s=[], pix_coords=[]).items(): setattr(t, k, v)
Z = []
for seed in range(first, first + runs): np.random.seed(seed); t.calc_probs(time=x[m] / 24, flux_0=1 + 1e-6 * y[m], flux_err_0=1e-6 * max(np.median(e), y[abs(x) > 2.2].std()), P_orb=P, contrast_curve_file='limit_%d.txt' % first, filt='TESS', N=200000, parallel=True, verbose=0, exptime=.0139, nsamples=5); Z.append(t.lnZ.copy())
N = t.probs.scenario.values.astype(str); Z = np.array(Z);
Z[:, np.isin(N, ['BTP', 'BEB', 'BEBx2P', 'DEB', 'DEBx2P'])] += np.log(np.pi)          # the program takes the area of a circle as r squared: the missing factor pi for stars in the background
Z[:, N == 'DTP'] = -np.inf          # the same planet of this star, counted a second time
os.remove('limit_%d.txt' % first); out = []
for name, cut in (('light and sky only', []),):
    k = ~np.isin(N, cut); norm = lambda z: np.where(k, np.exp(z - logsumexp(z[k])), 0); p = norm(logsumexp(Z, axis=0)); f = lambda q, s: q[np.isin(N, s)].sum(); a = ['TP', 'PTP']; one = [1 - f(norm(z), a) for z in Z]
    out.append('%s: planet of this star %.4f, planet of an unseen star %.4f, no planet %.4f | not a planet of this star: single runs %.4f to %.4f' % (name, f(p, a), f(p, ['STP', 'BTP']), 1 - f(p, a + ['STP', 'BTP']), min(one), max(one))); out.append('   cases above 0.0005: ' + ', '.join('%s %.4f' % (n, v) for v, n in sorted(zip(p, N), reverse=True) if v > 5e-4))
open('odds_%d.txt' % first if len(sys.argv) > 2 else 'odds.txt', 'w').write('%d runs of 200000\n' % runs + '\n'.join(out) + '\n'); print('\n'.join(out))
