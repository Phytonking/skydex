#!/usr/bin/env python3
"""TIC 430958353: fit the speeds of the 9.788-day pair and the eclipse times of the 1.106-day pair together.
Two orbits are fitted to the Gaia DR4 speeds. The slow one must also explain the eclipse times, in the opposite sense.
Free for the times: a constant shift, a small change of the period and the size of the delay.
Needs numpy and scipy. Usage: python3 quad_orbit.py   (reads the two CSV files beside it, writes chart_tic430958353.csv)"""
import csv, pathlib
import numpy as np
from scipy.optimize import least_squares
H = pathlib.Path(__file__).resolve().parent
T0, EXTRA = 1000.0, 0.5            # reference time (BTJD); minutes added in quadrature to the timing errors
def read(name, cols):
    rows = [r for r in csv.DictReader(open(H / name, encoding="utf-8-sig")) if r["tic"] == "430958353"]
    return [np.array([float(r[c]) for r in rows]) for c in cols]
t, v, ev = read("mutual_orbit_speeds.csv", ["btjd", "speed_km_s", "error_km_s"])
te, oc, eo = read("mutual_orbit_eclipse_times.csv", ["btjd", "eclipse_delay_min", "error_min"])
w = 1 / np.hypot(eo, EXTRA)
def nu(M, e):
    M = np.mod(M + np.pi, 2 * np.pi) - np.pi; E = M + e * np.sin(M)
    for _ in range(30): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
def delay(q, a, b, x):
    """Light delay in minutes of the pair with speeds: the summed outer speed divided by the speed of light."""
    P, e, M0 = q[3:]; g = np.linspace(0, 1, 2001); n = nu(2 * np.pi * g, e); s = a * np.cos(n) + b * np.sin(n)
    area = lambda y: np.sum((y[1:] + y[:-1]) / 2 * np.diff(g)); s = s - area(s)
    z = np.r_[0, np.cumsum((s[1:] + s[:-1]) / 2 * np.diff(g))] * P * 86400 / 299792.458 / 60
    return np.interp(((np.asarray(x) - T0) / P + M0 / 2 / np.pi) % 1, g, z - area(z))
def solve(A, y, k): return np.linalg.lstsq(A * k[:, None], y * k, rcond=None)[0]
def parts(q):
    A = [np.ones_like(t)]
    for j in (0, 1):
        n = nu(2 * np.pi * (t - T0) / q[3 * j] + q[3 * j + 2], q[3 * j + 1]); A += [np.cos(n), np.sin(n)]
    A = np.array(A).T; x = solve(A, v, 1 / ev)
    D = np.c_[np.ones(len(te)), (te - 2500) / 1000, -delay(q, x[3], x[4], te)]; s = solve(D, oc, w)
    return x, s, (A @ x - v) / ev, (D @ s - oc) * w
rng, best = np.random.default_rng(0), None
for _ in range(25):
    q0 = [9.7876 * (1 + rng.uniform(-.0015, .0015)), rng.uniform(0, .4), rng.uniform(0, 6.28), 186.9 * (1 + rng.uniform(-.06, .06)), rng.uniform(0, .5), rng.uniform(0, 6.28)]
    r = least_squares(lambda q: np.r_[parts(q)[2:]], q0, bounds=([9.768, 0, -20, 158.9, 0, -20], [9.807, .8, 20, 214.9, .8, 20]), x_scale=[1e-3, .1, 1, 9, .1, 1], max_nfev=120)
    if best is None or r.cost < best.cost: best = r
q = best.x; x, s, r1, r2 = parts(q); P = q[3]
alone = min((least_squares(lambda p: parts(p)[2], q + rng.normal(size=6) * np.array([1e-4, .003, .01, .3, .005, .01]), bounds=([9.768, 0, -20, 158.9, 0, -20], [9.807, .8, 20, 214.9, .8, 20]), x_scale=[1e-3, .1, 1, 9, .1, 1]) for _ in range(5)), key=lambda r: r.cost)
fixed = np.sum(parts(alone.x)[3] ** 2)      # orbit from the speeds alone; the times set only shift, period change and size
L = np.c_[np.ones(len(te)), te / 1000]; flat = np.sum(((L @ solve(L, oc, w) - oc) * w) ** 2)
L = np.c_[L, (te / 1000) ** 2]; drift = np.sum(((L @ solve(L, oc, w) - oc) * w) ** 2)
print(f"speeds {len(t)}, eclipse times {len(te)}; long orbit {P:.1f} d; chi-square of the times: constant period {flat:.1f}, steady drift {drift:.1f}, orbit from the speeds alone {fixed:.1f} (its period {alone.x[3]:.1f} d), orbit from both {np.sum(r2**2):.1f}; mass ratio {s[2]:.2f}")
rows = [[round(((a - T0) / P) % 1, 4), round(o - s[0] - s[1] * (a - 2500) / 1000, 3), round(float(np.hypot(e, EXTRA)), 3), "", ""] for a, o, e in zip(te, oc, eo)]
g = np.linspace(0, 1, 101); d = delay(q, x[3], x[4], T0 + g * P)
rows += [[round(a, 4), "", "", round(-s[2] * b, 3), round(b, 3)] for a, b in zip(g, d)]
with open(H / "chart_tic430958353.csv", "w", newline="") as f:
    o = csv.writer(f, lineterminator="\n"); o.writerow(["orbit_phase", "measured_delay_min", "error_min", "orbit_for_this_pair_min", "other_pair_from_speeds_min"]); o.writerows(rows)
