#!/usr/bin/env python3
"""TIC 289383228: every dip measured in the same way in three light curves that different teams made from the same TESS pixels.   python3 dips.py   (needs only numpy; a few minutes)
light_curve.csv = TESS-SPOC (official), light_qlp.csv = Quick-Look Pipeline, light_tars.csv = TARS; averages of 10 minutes, or the original 30 minutes.
A dip = the mean light within 1.4 hours of the predicted middle, against a straight line through the light from 2.0 to 6.8 hours on both sides. The three light curves share their noise, because the pixels are the same. They are
therefore NOT three independent proofs: for the combined numbers the three depths of a dip are averaged first, so every dip counts once.
Errors come from repeating the whole measurement at 1,500 random phases of the same clock, with the dips left out. Writes dips.json and dips.csv."""
import csv, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); P, T0, H = 4.11888, 2935.0793, 3.1; rng = np.random.default_rng(5); S = {}; TEAMS = ('TESS-SPOC', 'QLP', 'TARS')
for team, f in zip(TEAMS, ('light_curve.csv', 'light_qlp.csv', 'light_tars.csv')):
    A = np.genfromtxt(os.path.join(HERE, f), delimiter=',', names=True); A = A[A['covered'] > 3]
    for s in np.unique(A['sector']): S.setdefault(int(s), {})[team] = (A['btjd'][A['sector'] == s], A['flux_ppm'][A['sector'] == s], np.median(np.diff(A['btjd'][A['sector'] == s])))
def one(L, c):
    t, y, step = L; w = slice(*np.searchsorted(t, [c - H * 2.2 / 24, c + H * 2.2 / 24])); x = (t[w] - c) * 24; y = y[w]; i = abs(x) < H * .45; o = abs(x) > H * .65; least = max(2, .6 * H * .9 / 24 / step)
    if i.sum() < least or min((x[o] < 0).sum(), (x[o] > 0).sum()) < least: return np.nan
    q = np.polyfit(x[o], y[o], 1); return np.polyval(q, x[i].mean()) - y[i].mean()
def run(z, teams):
    R = []
    for s in sorted(S):
        L = [S[s][m] for m in teams if m in S[s]]
        if not L: continue
        for k in range(int((min(l[0][0] for l in L) - z) / P) - 1, int((max(l[0][-1] for l in L) - z) / P) + 2):
            v = [x for x in (one(l, z + k * P) for l in L) if x == x]
            if v: R.append((s, k, np.mean(v)))
    return np.array(R)
phases = rng.uniform(H / 24 * 1.6, P - H / 24 * 1.6, 1500); J = {}
for name, teams in [(m, (m,)) for m in TEAMS] + [('all three averaged', TEAMS)]:
    R = run(T0, teams); O = [run(T0 + x, teams) for x in phases]; A = np.vstack(O); mad = lambda v: 1.4826 * np.median(abs(v - np.median(v))); sd = {s: mad(A[A[:, 0] == s, 2]) for s in np.unique(R[:, 0])}
    def numbers(R):
        R = R[np.isin(R[:, 0], list(sd))]; w = np.array([sd[s]**-2 for s in R[:, 0]]); even = R[:, 1] % 2 == 0; f = lambda k: (w[k] * R[k, 2]).sum() / w[k].sum() if k.any() else 0.; m = f(w > 0); return m, f(even), f(~even), f(even) - f(~even), (w * (R[:, 2] - m)**2).sum() / (len(R) - 1)
    B = np.array([numbers(x) for x in O if len(x) > .6 * len(R)]); a, e = numbers(R), B.std(0); h = numbers(run(T0 + P / 2, teams)); one_ = np.array([sd[s] for s in R[:, 0]])
    J[name] = dict(dips=len(R), depth_ppm=round(a[0]), error_ppm=round(e[0]), sigma=round(a[0] / e[0], 1), largest_of_random_phases_ppm=round(B[:, 0].max()), even_ppm=round(a[1]), even_error=round(e[1]), odd_ppm=round(a[2]), odd_error=round(e[2]), even_minus_odd_ppm=round(a[3]), even_minus_odd_error=round(e[3]),
                   share_of_random_phases_with_such_a_difference=round(float((abs(B[:, 3]) >= abs(a[3])).mean()), 3), half_an_orbit_later_ppm=round(h[0]), chi2_per_dip=round(a[4], 2), share_of_random_phases_with_such_a_chi2=round(float((B[:, 4] >= a[4]).mean()), 3), sectors={int(s): [round(float(R[R[:, 0] == s, 2].mean())), round(float(sd[s] / (R[:, 0] == s).sum()**.5))] for s in sd})
    print(name, json.dumps(J[name]), flush=True)
json.dump(J, open(os.path.join(HERE, 'dips.json'), 'w'), indent=1); K = {}
for m in TEAMS:
    for s, k, v in run(T0, (m,)): K.setdefault((int(s), int(k)), {})[m] = v
with open(os.path.join(HERE, 'dips.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['sector', 'orbit', 'expected_middle_btjd'] + ['loss_ppm_' + m for m in TEAMS]); [w.writerow([s, k, '%.4f' % (T0 + k * P)] + ['%.0f' % v[m] if m in v else '' for m in TEAMS]) for (s, k), v in sorted(K.items())]
