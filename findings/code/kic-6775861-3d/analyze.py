"""Measures the 3.30038-day dips of KIC 6775861 in the light curve from the Kepler images. Needs numpy only: python3 analyze.py
Writes results.json, dips.csv (every dip) and folded_light_curve.csv (the graph)."""
import csv, glob, json, numpy as np
P, T0, HALF = 3.3003845, 170.509253, .6            # days, BJD_TDB - 2454833, half length used for the strength (hours)
X = .0204342                                         # one exposure, days
R = np.array([[float(r[k]) for k in ('quarter', 'time_bjd_minus_2454833', 'change', 'error')] for f in sorted(glob.glob('light_curve_*.csv')) for r in csv.DictReader(open(f))])
q, t, y, e = R.T; o = np.argsort(t); q, t, y, e = q[o], t[o], y[o], e[o]; y = np.clip(y, -6*e, 5*e); w = 1/e**2
ph = (t-T0+P/2) % P-P/2; n = np.round((t-T0-ph)/P).astype(int); h = ph*24; inn, out = abs(h) < HALF, (abs(h) > 2) & (abs(h) < 6)
def depth(k):
    a, b = k & inn, k & out; d = (y*w)[b].sum()/w[b].sum()-(y*w)[a].sum()/w[a].sum(); s = np.sqrt(1/w[a].sum()+1/w[b].sum()); return float(d), float(s)
al = np.ones(len(t), bool); D = {'all': depth(al), 'odd dips': depth(n % 2 != 0), 'even dips': depth(n % 2 == 0)}
c = np.median(n[inn]); D['first half'], D['second half'] = depth(n <= c), depth(n > c)
for s in range(4): D['season %d' % s] = depth(q % 4 == s)
def box(t0):
    a = abs((t-t0+P/2) % P-P/2)*24 < HALF; return -(y*w)[a].sum()/np.sqrt(w[a].sum())
S = np.array([box(T0+x*P) for x in np.arange(0, 1, .25*X/P)]); D['strength at the dip'] = round(float(box(T0)), 2); far = abs((np.arange(len(S))*.25*X/P+.5) % 1-.5)*P*24 > 2
D['strongest at any other moment of the orbit'], D['strongest brightening'] = round(float(S[far].max()), 2), round(float(-S.min()), 2)
with open('dips.csv', 'w', newline='') as f:
    g = csv.writer(f); g.writerow(['dip', 'quarter', 'mid_time_bjd_tdb', 'depth', 'error', 'exposures']); N = 0
    for k in np.unique(n[inn]):
        m = n == k; a, b = m & inn, m & out
        if a.sum() and b.sum() > 3: d, s = depth(m); g.writerow([k, int(q[a][0]), round(2454833+T0+k*P, 4), round(d, 5), round(s, 5), int(a.sum())]); N += 1
D['dips with data'] = N
with open('folded_light_curve.csv', 'w', newline='') as f:
    g = csv.writer(f); g.writerow(['hours_from_mid_dip', 'change_ppm', 'error_ppm']); b = np.arange(-6, 6.001, .5); b0 = (y*w)[out].sum()/w[out].sum()
    for lo, hi in zip(b, b[1:]):
        a = (h >= lo) & (h < hi); g.writerow([round((lo+hi)/2, 3), round(1e6*((y*w)[a].sum()/w[a].sum()-b0)), round(1e6/np.sqrt(w[a].sum()))])
json.dump(D, open('results.json', 'w'), indent=1); print(json.dumps(D, indent=1))
