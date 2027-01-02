#!/usr/bin/env python3
"""TIC 289383228: transit fit of the folded dips in light_curve.csv (10-minute averages of the TESS-SPOC light).   python3 fit.py [free]
Free: period, mid-time, radius ratio, impact parameter, density of the star (circular orbit). With "free" the density may be anything between 0.007 and 150 suns; without it, the density of the star itself is used (28% error).
Every dip is straightened with a line through the light 2.2 to 7 hours beside it; the noise of a sector is the scatter of that light, enlarged by BETA = 1.3, because the depths of the single dips scatter 1.3 times more than these errors promise (dips.py). The exposures of 2019 and 2020 (sectors 19, 25, 26) lasted 30 minutes and fill three steps of 10 minutes each: their errors are raised by the square root of 3, and the model is averaged over 30 minutes. Needs only numpy; about 2 minutes."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); FREE = 'free' in sys.argv[1:]; rng = np.random.default_rng(289383228)
P0, T0, RS, ES, MS, U1, U2 = 4.11888, 2935.0817, 1.19, .05, 1.08, .28, .27; RHO, ERHO = MS / RS**3, .28
A = np.genfromtxt(os.path.join(HERE, 'light_curve.csv'), delimiter=',', names=True); A = A[A['covered'] > 3]; t, y, s = A['btjd'], A['flux_ppm'] * 1e-6, A['sector']; T, Y, E, Z, used = [], [], [], [], []
for q in np.unique(s):
    tt, yy = t[s == q], y[s == q]; n = np.round((tt - T0) / P0); x = tt - T0 - n * P0; X = []
    for k in np.unique(n):
        w = (n == k) & (abs(x) < 7 / 24); o = w & (abs(x) > 2.2 / 24); i = w & (abs(x) < 1.3 / 24)
        if i.sum() < 10 or min((o & (x < 0)).sum(), (o & (x > 0)).sum()) < 10: continue
        c = np.polyfit(x[o], yy[o], 1); r = yy[o] - np.polyval(c, x[o]); g = abs(r) < 4 * 1.4826 * np.median(abs(r)); c = np.polyfit(x[o][g], yy[o][g], 1); X.append((tt[w], yy[w] - np.polyval(c, x[w]), abs(x[w]) > 2.2 / 24)); used.append(int(k))
    out = np.concatenate([v[2] for v in X]); d = np.concatenate([v[1] for v in X]); e = 1.4826 * np.median(abs(d[out])); T.append(np.concatenate([v[0] for v in X])); Y.append(d); E.append(np.full(len(d), e * (3**.5 if q < 27 else 1))); Z.append(np.full(len(d), 3. if q < 27 else 1.))
T, Y, E, Z = map(np.concatenate, (T, Y, E, Z)); keep = abs(Y) < .004; T, Y, E, Z = T[keep], Y[keep], E[keep], Z[keep]; x = (T - T0 + P0 / 2) % P0 - P0 / 2; o = abs(x) > 2.2 / 24
B = []                                                                       # scatter of 3-hour averages beside the dips against what single points promise
for k in np.unique(np.round((T - T0) / P0)):
    for side in (-1, 1):
        w = o & (np.round((T - T0) / P0) == k) & (x * side > 2.4 / 24) & (x * side < 5.4 / 24)
        if w.sum() > 12: B.append(Y[w].mean() / (E[w].mean() / w.sum()**.5))
BETA = max(1.3, 1.4826 * float(np.median(np.abs(B))))
def model(t, P, c, k, b, rho, z=1.):
    ar = 4.2083 * (P * P * rho) ** (1 / 3); f = 2 * np.pi * (t[:, None] + np.reshape(z, (-1, 1)) * (np.arange(5) - 2) / 5 / 144 - c) / P; q = np.where(np.cos(f) > 0, np.hypot(ar * np.sin(f), b * np.cos(f)), 9.); I = lambda q: (lambda mu: (1 - U1 * (1 - mu) - U2 * (1 - mu)**2) / (1 - U1 / 3 - U2 / 6))(np.sqrt(np.clip(1 - np.minimum(q, .9999)**2, 0, 1)))
    a = np.where(q <= 1 - k, k * k, 0.); e = (q > 1 - k) & (q < 1 + k); d = q[e]; u = np.clip((d * d + k * k - 1) / (2 * d * k), -1, 1); w = np.clip((d * d + 1 - k * k) / (2 * d), -1, 1); a[e] = (k * k * np.arccos(u) + np.arccos(w) - .5 * np.sqrt(np.clip((1 + k - d) * (d + k - 1) * (d - k + 1) * (d + k + 1), 0, None))) / np.pi
    return -(a * I(q)).mean(1)
near = abs(x) < 4 / 24; tt, yy, ee, zz = T[near], Y[near], E[near], Z[near]
def logp(v):
    P, c, k, b, lr = v
    if not (abs(P - P0) < .003 and abs(c - T0) < .08 and .003 < k < .08 and 0 <= b < 1 + k and -5 < lr < 5): return -np.inf
    r = np.clip((yy - model(tt, P, c, k, b, np.exp(lr), zz)) / ee, -5, 5); return -.5 * (r @ r) - (0 if FREE else .5 * ((np.exp(lr) / RHO - 1) / ERHO)**2)
N = 20; Q = np.array([P0, T0, .0185, .3, np.log(RHO)]) + rng.normal(0, 1, (N, 5)) * [2e-5, .003, .0008, .1, .1]; Q[:, 3] = abs(Q[:, 3]); L = np.array([logp(q) for q in Q]); C = []
for step in range(4000):                                                     # sampler with stretch moves (Goodman & Weare 2010)
    for h in (0, 1):
        for i in range(h, N, 2):
            j = rng.integers(N // 2) * 2 + 1 - h; g = (1 + rng.random())**2 / 2; q = Q[j] + g * (Q[i] - Q[j]); l = logp(q)
            if np.log(rng.random()) < 4 * np.log(g) + l - L[i]: Q[i], L[i] = q, l
    if step >= 1200 and step % 5 == 0: C.append(Q.copy())
C = np.concatenate(C); P, c, k, b, rho = *C[:, :4].T, np.exp(C[:, 4]); ar = 4.2083 * (P * P * rho)**(1 / 3); T14 = 24 * P / np.pi * np.arcsin(np.clip(np.sqrt(np.clip((1 + k)**2 - b * b, 0, None)) / ar / np.sqrt(np.clip(1 - (b / ar)**2, 1e-9, None)), 0, 1)); R = k * rng.normal(RS, ES, len(k)) * 109.076
pc = lambda v, d: [round(float(z), d) for z in np.percentile(v, [50, 15.87, 84.13])]; m = np.median(C[:, :4], 0); mr = float(np.exp(np.median(C[:, 4]))); r = (yy - model(tt, *m, mr, zz)) / ee
J = dict(period_d=pc(P, 6), mid_time_bjd_tdb=pc(c + 2457000, 4), radius_ratio=pc(k, 4), impact=pc(b, 2), density_solar=pc(rho, 2), density_expected=round(RHO, 2), length_h=pc(T14, 2), radius_earth=pc(R, 2), radius_95=round(float(np.percentile(R, 95)), 2), distance_au=round(float((MS * (P0 / 365.25)**2)**(1 / 3)), 4), dips=len(used), points=len(tt), chi2_per_point=round(float((r * r).mean()), 2), beta=round(BETA, 2))
json.dump(J, open(os.path.join(HERE, 'fit_free.json' if FREE else 'fit.json'), 'w'), indent=1); print(json.dumps(J))
if not FREE:
    p, c0 = m[0], m[1]; x = 24 * ((T - c0 + p / 2) % p - p / 2); e = np.arange(-6, 6.01, 1 / 3); rows = []
    for a_ in e[:-1]:
        i = (x >= a_) & (x < a_ + 1 / 3); w = E[i]**-2.; rows.append('%.3f,%.6f,%.6f,' % (a_ + 1 / 6, 1 + (w * Y[i]).sum() / w.sum(), w.sum()**-.5))
    h = np.r_[-6, np.arange(-2.2, 2.21, .1), 6]; mo = 1 + model(h / 24 + c0, p, c0, m[2], m[3], mr)
    open(os.path.join(HERE, 'graph.csv'), 'w').write('hours_from_mid_transit,tess_average,tess_error,planet_model\n' + '\n'.join(rows + ['%.2f,,,%.6f' % z for z in zip(h, mo)]) + '\n')
