#!/usr/bin/env python3
"""TIC 289383228: are the dips equally deep in every TESS sector?   python3 sectors.py   (reads dips.csv and light_curve.csv, writes sectors.json; 2 minutes; needs numpy and scipy)
First the plain light: the depths of dips.csv, in each of the three light curves and in their average. Then the official light after the noise model of noise_model.py, which the blind search, the halves and the chance calculation use.
Measure of the difference: the sum of n * (mean of a sector - mean of all)^2. It is compared with the same sum after the sector names of the dips were shuffled, 4,000 times; the share that is at least as large is the chance of such a difference between equal dips."""
import csv, json, os
from multiprocessing import Pool
import numpy as np
import noise_model as an
P, T0, LENGTH = 4.11888, 2935.0793, 19; an.LENGTHS = (LENGTH,); rng = np.random.default_rng(1)          # length of a dip in steps of 10 minutes
def job(s): return an.filtered(('light_curve.csv', s))
def test(s, v):
    s, v = np.array(s), np.array(v, float); s, v = s[np.isfinite(v)], v[np.isfinite(v)]; f = lambda s: sum((s == q).sum() * (v[s == q].mean() - v.mean())**2 for q in np.unique(s)); a = f(s)
    return dict(sector_means_ppm={int(q): round(float(v[s == q].mean())) for q in np.unique(s)}, as_large_by_chance=round(float(np.mean([f(rng.permutation(s)) >= a for _ in range(4000)])), 3))
if __name__ == '__main__':
    R = list(csv.DictReader(open(os.path.join(an.HERE, 'dips.csv')))); K = [k for k in R[0] if k.startswith('loss')]; V = np.array([[float(r[k]) if r[k] else np.nan for k in K] for r in R]); s = [int(r['sector']) for r in R]
    J = {k.replace('loss_ppm_', ''): test(s, V[:, i]) for i, k in enumerate(K)}; J['all three averaged'] = test(s, np.nanmean(V, 1)); D = []
    with Pool(2) as ex: S = ex.map(job, an.sectors('light_curve.csv'))
    for q in S:
        N, E = q['stat'][LENGTH]
        for k in range(int((q['first'] * an.DT - T0) / P) - 1, int(((q['first'] + q['size']) * an.DT - T0) / P) + 2):
            i = int(np.floor((T0 + k * P) / an.DT)) - q['first']
            if 0 <= i < q['size'] and E[i] > 0: D.append((q['sector'], 1e3 * N[i] / E[i], 1e3 / E[i]**.5))
    D = np.array(D); w = D[:, 2]**-2.; m = (w * D[:, 1]).sum() / w.sum(); x = test(D[:, 0].astype(int), D[:, 1]); c = 0; x['weighted_ppm'] = {}
    for q in np.unique(D[:, 0]): k = D[:, 0] == q; a, e = (w[k] * D[k, 1]).sum() / w[k].sum(), w[k].sum()**-.5; c += ((a - m) / e)**2; x['weighted_ppm'][int(q)] = [round(float(a)), round(float(e))]
    x.update(dips=len(D), chi2_between_sectors=round(float(c), 1), degrees_of_freedom=len(np.unique(D[:, 0])) - 1); J['official light after the noise model'] = x
    json.dump(J, open(os.path.join(an.HERE, 'sectors.json'), 'w'), indent=1); [print(k, v) for k, v in J.items()]
