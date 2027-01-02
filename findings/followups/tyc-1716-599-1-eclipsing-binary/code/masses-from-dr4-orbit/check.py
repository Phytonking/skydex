#!/usr/bin/env python3
"""Standard library only. Masses, radii sum and period comparisons from inputs.csv and times.csv."""
import csv, math, os, random
here = os.path.dirname(os.path.abspath(__file__))
v = {r['quantity']: (float(r['value']), float(r['error'])) for r in csv.DictReader(open(os.path.join(here, 'inputs.csv')))}
G, MSUN, RSUN = 6.6743e-11, 1.98841e30, 6.957e8
random.seed(1)
res = {k: [] for k in ('m1sin3', 'm2sin3', 'M1', 'M2', 'q', 'a', 'Rsum', 'R1', 'R2')}
for _ in range(100000):
    P, e, inc, rs = (random.gauss(*v[k]) for k in ('P_d', 'ecc', 'incl_deg', 'r_sum_over_a'))
    c = v['corr_K1_K2'][0]
    z1, z2 = random.gauss(0, 1), random.gauss(0, 1)
    K1 = 1e3 * (v['K1_kms'][0] + v['K1_kms'][1] * z1)
    K2 = 1e3 * (v['K2_kms'][0] + v['K2_kms'][1] * (c * z1 + math.sqrt(1 - c * c) * z2))
    P *= 86400
    f = P * (1 - e * e) ** 1.5 * (K1 + K2) ** 2 / (2 * math.pi * G * MSUN)
    s = math.sin(math.radians(inc))
    a = P * (K1 + K2) * math.sqrt(1 - e * e) / (2 * math.pi * s * RSUN)
    k = random.uniform(0.72, 1.08)
    for name, x in zip(res, (f * K2, f * K1, f * K2 / s ** 3, f * K1 / s ** 3, K1 / K2, a, rs * a,
                             rs * a / (1 + k), rs * a * k / (1 + k))):
        res[name].append(x)
for name, x in res.items():
    x.sort()
    print('%-7s %.3f  (-%.3f +%.3f)' % (name, x[50000], x[50000] - x[15866], x[84134] - x[50000]))
for name, i in (('M1', 'm1_dr4_nssmasses'), ('M2', 'm2_dr4_nssmasses')):
    key = name.lower() + 'sin3'
    print('DR4 nss_masses %s = %.3f, minimum mass from the DR4 orbit = %.3f' % (name, v[i][0], res[key][50000]))
for other in ('P_DR3_d', 'P_d'):
    d = v[other][0] - v['P_TESS_d'][0]
    print('%s minus TESS: %+.6f d = %.1f sigma' % (other, d, d / math.hypot(v[other][1], v['P_TESS_d'][1])))

rows = list(csv.DictReader(open(os.path.join(here, 'times.csv'))))
def line(sel):
    x = [int(r['half_cycle']) / 2 for r in sel]
    t = [float(r['time_btjd']) for r in sel]
    w = [float(r['formal_err_d']) ** -2 for r in sel]
    S = sum(w); mx = sum(a * b for a, b in zip(w, x)) / S; mt = sum(a * b for a, b in zip(w, t)) / S
    Sxx = sum(a * (b - mx) ** 2 for a, b in zip(w, x))
    P = sum(a * (b - mx) * (c - mt) for a, b, c in zip(w, x, t)) / Sxx
    r = [c - mt - P * (b - mx) for b, c in zip(x, t)]
    chi = sum(a * b * b for a, b in zip(w, r)) / (len(r) - 2)
    return P, math.sqrt(max(chi, 1) / Sxx), 1440 * math.sqrt(sum(a * a for a in r) / len(r))
for name, f in (('all', lambda r: True), ('S56', lambda r: r['sector'] == '56'), ('S83', lambda r: r['sector'] == '83')):
    sel = [r for r in rows if f(r)]
    P, e, rms = line(sel)
    print('%-3s %d minima: P = %.7f +/- %.7f d, rms %.2f min' % (name, len(sel), P, e, rms))
