#!/usr/bin/env python3
"""TIC 289383228: does one half of the light know the clock of the other half?   python3 halves.py [processes]   (reads light_curve.csv; writes halves.json; about 5 minutes; needs numpy and scipy)
Each half (2019 to 2022: sectors 19, 25, 26, 52; 2022 to 2024: sectors 59, 73, 79, 86) is searched alone at every period from 2 to 30 days, without being told anything. Its strongest period and moment are then taken to the other half.
Rules, written down before the first use: passed if the other half has at least 3 sigma at the predicted moments (within the error of the clock), and fewer than 1 % of all other phases of this clock are as deep.
Strengths come from the noise of every sector by itself (noise_model.py); in the search a single dip counts for at most 6 sigma."""
import json, os, sys
from multiprocessing import Pool
import numpy as np
import noise_model as an
DT, LEN, PMIN, PMAX, CUT = an.DT, (10, 13, 19, 26), 2., 30., 59; an.LENGTHS = LEN          # lengths of a dip in steps of 10 minutes
def job(s): return an.filtered(('light_curve.csv', s))
def strongest(a):
    S, periods, m = a; out = []; K = np.concatenate([s['first'] + np.arange(s['size']) for s in S]); D = np.concatenate([s['stat'][m][1] for s in S]); N = np.concatenate([np.minimum(s['stat'][m][0], 6 * np.sqrt(s['stat'][m][1])) for s in S]); g = D > 0; N, D, K = N[g], D[g], K[g]; b0 = K.min()
    for P in periods:
        n = int(round(P / DT)); j = np.minimum((((K - b0) * DT) % P / P * n).astype(int), n - 1); d = np.bincount(j, D, n); q = np.bincount(j, N, n) / np.sqrt(np.maximum(d, 1e-30)); q[d <= 0] = -9; x = int(q.argmax()); out.append((float(q[x]), float(P), float((b0 + .5) * DT + (x + .5) / n * P), m))
    return out
def dips(S, P, T, m):
    """N and D of every dip that lies in the light"""
    r = []
    for s in S:
        N, D = s['stat'][m]
        for k in range(int((s['first'] * DT - T) / P) - 1, int(((s['first'] + s['size']) * DT - T) / P) + 2):
            i = int(np.floor((T + k * P) / DT)) - s['first']
            if 0 <= i < s['size'] and D[i] > 0: r.append((s['sector'], N[i], D[i]))
    return r
sn = lambda r: sum(x[1] for x in r) / max(sum(x[2] for x in r), 1e-30)**.5 if len(r) else 0.
def best(S, ex):
    span = (max(s['first'] + s['size'] for s in S) - min(s['first'] for s in S)) * DT; P = np.exp(np.arange(np.log(PMIN), np.log(PMAX), .35 * min(LEN) * DT / span)); out = []
    for r in sorted((r for o in ex.imap_unordered(strongest, [(S, P[i::12], m) for m in LEN for i in range(12)]) for r in o), reverse=True):
        if len(dips(S, *r[1:])) >= 3 and all(abs(r[1] / o[1] - 1) > .004 for o in out): out.append(r)
        if len(out) == 3: return out, len(P)
if __name__ == '__main__':
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 2) as ex:
        S = ex.map(job, an.sectors('light_curve.csv')); old, new = [s for s in S if s['sector'] < CUT], [s for s in S if s['sector'] >= CUT]; J = {}
        for name, A, B in (('older half predicts newer', old, new), ('newer half predicts older', new, old)):
            f, n = best(A, ex); s0, P, T, m = f[0]; lo, hi = min(s['first'] for s in A) * DT, max(s['first'] + s['size'] for s in A) * DT; far = max(abs(s['first'] * DT - (lo + hi) / 2) for s in B); slack = min(.5 * P, .35 * m * DT * far / (hi - lo) * 2 + .05)
            h = max((sn(dips(B, P, T + a, m)), a) for a in np.arange(-slack, slack + .001, DT)); w = max(1, int(round(2 * slack / (2 * DT)))); v = np.array([sn(dips(B, P, T + a, m)) for a in np.arange(0, P, 2 * DT)]); away = np.abs((np.arange(len(v)) * 2 * DT - h[1] + P / 2) % P - P / 2) > .2; windows = np.array([np.roll(v, -k)[:w].max() for k in range(0, len(v), max(1, w // 2)) if np.roll(away, -k)[:w].all()])
            J[name] = dict(periods_searched=n, strongest=[dict(sigma=round(x[0], 2), period_d=round(x[1], 4)) for x in f], predicted_within_h=round(24 * slack, 1), other_half_sigma=round(float(h[0]), 2), off_by_h=round(24 * float(h[1]), 1), dips=len(dips(B, P, T + h[1], m)), other_phases_highest_sigma=round(float(v[away].max()), 2), other_windows=len(windows), other_windows_as_deep=int((windows >= h[0]).sum())); print(name, json.dumps(J[name]), flush=True)
    json.dump(J, open(os.path.join(an.HERE, 'halves.json'), 'w'), indent=1)
