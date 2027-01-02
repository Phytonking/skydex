#!/usr/bin/env python3
"""Standard library only. DR4 orbit against the TESS ephemeris, and a heartbeat (tidal) fit to lc_bins.csv."""
import csv, math, os, random
here = os.path.dirname(os.path.abspath(__file__))
v = {r['quantity']: (float(r['value']), float(r['error'])) for r in csv.DictReader(open(os.path.join(here, 'inputs.csv')))}
Pt, t0 = v['P_tess_d'][0], v['t0_tess_bjd'][0]
TAU = 2 * math.pi

d = v['P_tess_d'][0] - v['P_dr4_d'][0]
print('TESS - DR4 period: %+.4f d = %.1f sigma' % (d, d / v['P_dr4_d'][1]))

def conj(P, T, e, w, nu_plus_w):
    nu = math.radians(nu_plus_w - w)
    E = 2 * math.atan2(math.sqrt(1 - e) * math.sin(nu / 2), math.sqrt(1 + e) * math.cos(nu / 2))
    t = 2457936.875 + T + P * (E - e * math.sin(E)) / TAU
    return (t - t0 + P / 2) % P - P / 2          # predicted minus observed

random.seed(1)
for name, angle in (('A', 90), ('B', 270)):
    best = conj(v['P_dr4_d'][0], v['Tperi_dr4_d'][0], v['e_dr4'][0], v['w_dr4_deg'][0], angle)
    r = v['corr_Tperi_w'][0]
    out = []
    while len(out) < 40000:
        z1, z2 = random.gauss(0, 1), random.gauss(0, 1)
        e = random.gauss(*v['e_dr4'])
        if not 0 <= e < 0.8:
            continue
        x = conj(random.gauss(*v['P_dr4_d']), v['Tperi_dr4_d'][0] + v['Tperi_dr4_d'][1] * z1, e,
                 v['w_dr4_deg'][0] + v['w_dr4_deg'][1] * (r * z1 + math.sqrt(1 - r * r) * z2), angle)
        out.append((x - best + v['P_dr4_d'][0] / 2) % v['P_dr4_d'][0] - v['P_dr4_d'][0] / 2)
    out.sort()
    print('conjunction %s: predicted - observed %+.2f d, 68%% half-width %.2f d' % (name, best, (out[33654] - out[6346]) / 2))

# companion mass if it adds no light, and the velocity amplitude that follows
a0 = v['a0_mas'][0] / v['plx_mas'][0]                        # au
for M1 in (v['M1_msun'][0], 1.73):
    fm = a0 ** 3 / (v['P_dr4_d'][0] / 365.25) ** 2           # solar masses
    lo, hi = 0.01, 10.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m ** 3 / (M1 + m) ** 2 < fm else (lo, m)
    print('M1 = %.2f: dark companion mass %.2f Msun' % (M1, lo))

rows = list(csv.DictReader(open(os.path.join(here, 'lc_bins.csv'))))
segs = {}
for r in rows:
    segs.setdefault(r['segment'], []).append((float(r['btjd']) + 2457000, float(r['rel_flux_minus_1'])))
segs = list(segs.values())

def detrend(t, y):
    """remove offset and slope from y"""
    n = len(t); mt = sum(t) / n; my = sum(y) / n
    u = [a - mt for a in t]
    b = sum(a * c for a, c in zip(u, y)) / sum(a * a for a in u)
    return [c - my - b * a for a, c in zip(u, y)]

Y = [detrend([a for a, _ in s], [b for _, b in s]) for s in segs]
yy = sum(a * a for s in Y for a in s); N = sum(len(s) for s in Y)
print('%d half-hour bins, %d segments, rms after offsets and slopes: %.0f ppm' % (N, len(segs), 1e6 * math.sqrt(yy / N)))

def project(models):
    M = [detrend([a for a, _ in s], m) for s, m in zip(segs, models)]
    ym = sum(a * b for p, q in zip(Y, M) for a, b in zip(p, q))
    mm = sum(b * b for q in M for b in q)
    return ym / mm, math.sqrt(max(yy - ym * ym / mm, 0) / N)

def heartbeat(e, w, inc=math.radians(85)):
    """Kumar et al. 1995 equilibrium tide; primary eclipse fixed at nu + w = 90 deg"""
    nuc = math.pi / 2 - w
    Ec = 2 * math.atan2(math.sqrt(1 - e) * math.sin(nuc / 2), math.sqrt(1 + e) * math.cos(nuc / 2))
    Mc = Ec - e * math.sin(Ec)
    out = []
    for s in segs:
        m = []
        for t, _ in s:
            M = (Mc + TAU * (t - t0) / Pt) % TAU
            E = M if e < 0.8 else math.pi
            for _ in range(8):
                E -= (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
            nu = 2 * math.atan2(math.sqrt(1 + e) * math.sin(E / 2), math.sqrt(1 - e) * math.cos(E / 2))
            m.append((1 - 3 * math.sin(inc) ** 2 * math.sin(nu + w) ** 2) / (1 - e * math.cos(E)) ** 3)
        out.append(m)
    return out

def score(e, w):
    S, rms = project(heartbeat(e, math.radians(w)))
    return (rms if S > 0 else 1e9), S

best = min((score(e / 20, w) + (e / 20, w) for e in range(0, 13) for w in range(0, 360, 15)))
for de, dw in ((0.01, 3), (0.002, 0.5)):
    e0, w0 = best[2], best[3]
    best = min(score(e0 + i * de, w0 + j * dw) + (e0 + i * de, w0 + j * dw) for i in range(-5, 6) for j in range(-5, 6))
rms, S, e, w = best
print('heartbeat: e = %.3f, w = %.0f deg, amplitude %.0f ppm, rms %.0f ppm' % (e, w % 360, 1e6 * S, 1e6 * rms))
S0, rms0 = project(heartbeat(0.0, 0.0))
print('circular tide: rms %.0f ppm' % (1e6 * rms0))

# dark-companion velocity amplitude at that e, and the eclipse geometry it implies
K1 = TAU * a0 * 1.495978707e8 * math.sin(math.radians(85)) / (v['P_dr4_d'][0] * 86400 * math.sqrt(1 - e * e))
es = e * math.sin(math.radians(w))
print('K1 for a dark companion: %.0f km/s (more if it is luminous)' % K1)
print('impact parameter ratio secondary/primary: %.2f' % ((1 + es) / (1 - es)))
print('speed at primary eclipse / circular: %.2f' % ((1 + e * math.cos(math.pi / 2 - math.radians(w))) / math.sqrt(1 - e * e)))
