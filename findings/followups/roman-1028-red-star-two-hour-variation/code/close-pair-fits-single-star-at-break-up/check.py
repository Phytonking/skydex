"""Recomputes the numbers of the follow-up from the attached tables. Needs numpy only.

  python3 check.py           all numbers except the orbit models (seconds)
  python3 check.py models    also fits the Roche-geometry models (about a minute)
"""
import csv, os, sys
import numpy as np

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)


def table(name):
    with open(os.path.join(here, name)) as f:
        return list(csv.DictReader(f))


rows = table("f129_own_photometry.csv")
T = np.array([float(r["hours_since_2026_10_20_21ut"]) for r in rows if r["used"] == "1"])
Y = np.array([float(r["relative_flux"]) for r in rows if r["used"] == "1"])
comp = table("f129_comparison_stars.csv")
used = np.array([r["used"] == "1" for r in rows])
names = [k for k in comp[0] if k.startswith("star_")]
C = np.array([[float(r[k]) for r in comp] for k in names])[:, used]


def design(t, period, harmonics):
    cols = [np.ones_like(t)]
    for k in harmonics:
        cols += [np.sin(2 * np.pi * k * t / period), np.cos(2 * np.pi * k * t / period)]
    return np.array(cols).T


def fit(t, y, period, harmonics):
    a = design(t, period, harmonics)
    c = np.linalg.lstsq(a, y, rcond=None)[0]
    return ((y - a @ c) ** 2).sum(), c


# 1. Period and size of the variation in our own photometry
sigma = float(np.median([c.std() for c in C if c.std() < 0.008]))
grid = np.linspace(1.8, 2.2, 4001)
ss = np.array([fit(T, Y, p, [1])[0] for p in grid]) / sigma**2
P = grid[ss.argmin()]
inside = grid[ss < ss.min() + 1]
_, c = fit(T, Y, P, [1])
print(f"1. {len(T)} exposures; scatter of similar stars {100 * sigma:.2f} %")
print(f"   period {P:.3f} +/- {(inside.max() - inside.min()) / 2:.3f} h, half-amplitude {100 * np.hypot(c[1], c[2]):.2f} %")
amp_c = [np.hypot(*fit(T, y, P, [1])[1][1:3]) for y in C]
print(f"   the same fit on {len(C)} comparison stars: largest half-amplitude {100 * max(amp_c):.2f} %")

# 2. Do alternate cycles differ? (a term at twice the period)
P2 = 2 * P
s_a, _ = fit(T, Y, P2, [2])
s_b, cb = fit(T, Y, P2, [1, 2])
amp_sub = np.hypot(cb[1], cb[2])
amp_sub_c = np.array([np.hypot(*fit(T, y, P2, [1])[1][1:3]) for y in C])
print(f"2. orbit of {P2:.3f} h: term at the orbital period {100 * amp_sub:.2f} %, chi-square falls by {(s_a - s_b) / sigma**2:.1f}")
print(f"   comparison stars with a term at least this large: {(amp_sub_c >= amp_sub).sum()} of {len(C)}")

# 3. The 15 F087 exposures against the F129 sine wave carried forward
f87 = table("f087_raw_ramp_photometry.csv")
t87 = np.array([float(r["hours_since_2026_10_20_21ut"]) for r in f87])
y87 = np.array([float(r["relative_flux"]) for r in f87])
e87 = np.array([float(r["flux_error"]) for r in f87])
det = [r["detector"] for r in f87]
pred = design(t87, P, [1]) @ c - 1.0
dets = sorted(set(det))


def chi87(alpha):
    tot = 0.0
    for d in dets:
        m = np.array([x == d for x in det])
        shape = 1 + alpha * pred[m]
        w = 1 / e87[m] ** 2
        off = (w * y87[m] * shape).sum() / (w * shape**2).sum()
        tot += (w * (y87[m] - off * shape) ** 2).sum()
    return tot


al = np.linspace(-1, 3, 4001)
ch = np.array([chi87(a) for a in al])
best = al[ch.argmin()]
ok = al[ch < ch.min() + 1]
print(f"3. F087: size relative to F129 {best:.2f} +/- {(ok.max() - ok.min()) / 2:.2f}; chi-square {ch.min():.1f} with, {chi87(0.0):.1f} without variation")

# 4. Fastest possible spin of a single red dwarf (Roche model: equator 1.5 times the polar radius)
print("4. shortest possible rotation of a single star, and 2.008 h as a share of it")
for m in (0.25, 0.30, 0.36, 0.40, 0.44):
    r = 0.0282 + 0.935 * m  # solar radii, straight-line fit to measured red dwarfs
    p_crit = 2.7853 * 1.5**1.5 * np.sqrt(r**3 / m)
    print(f"   {m:.2f} solar masses, {r:.2f} solar radii: {p_crit:.2f} h, ratio {p_crit / P:.2f}")

# 5. Roche-geometry models of a pair in the doubled period
if len(sys.argv) > 1 and sys.argv[1] == "models":
    from roche import lightcurve

    sig = float(np.sqrt(s_a / len(T)))  # scatter actually left after the sine wave
    ph = np.linspace(0, 1, 120, endpoint=False)
    print(f"5. sine wave: chi-square {s_a / sig**2:.1f} for {len(T)} points (scatter {100 * sig:.2f} %)")

    def lobe(q):
        return 0.49 * q ** (2 / 3) / (0.6 * q ** (2 / 3) + np.log(1 + q ** (1 / 3)))

    for m1, m2, dark in ((0.20, 0.20, False), (0.25, 0.25, False), (0.30, 0.30, False), (0.35, 0.35, False),
                         (0.40, 0.40, False), (0.40, 0.28, False), (0.20, 0.6, True), (0.30, 0.6, True), (0.40, 0.6, True)):
        a = 4.2075 * (m1 + m2) ** (1 / 3) * (P2 / 24) ** (2 / 3)
        r1 = (0.0282 + 0.935 * m1) / a
        r2 = 0.0 if dark else (0.0282 + 0.935 * m2) / a
        res = []
        for inc in np.arange(20, 90.1, 2.5):
            m = lightcurve(ph, inc, m2 / m1, r1, r2, 0.0 if dark else (m2 / m1) ** 2, companion_dark=dark)
            best_c = 1e9
            for sh in np.linspace(0, 1, 240, endpoint=False):
                mm = np.interp((T / P2 + sh) % 1, np.r_[ph, 1], np.r_[m, m[0]])
                k = (Y * mm).sum() / (mm * mm).sum()
                best_c = min(best_c, (((Y - k * mm) / sig) ** 2).sum())
            res.append((best_c, inc))
        res = np.array(res)
        j = res[:, 0].argmin()
        ecl = (not dark) and np.cos(np.radians(res[j, 1])) < r1 + r2
        kind = "white dwarf" if dark else "red dwarf"
        print(f"   {m1:.2f} + {m2:.2f} ({kind}): separation {a:.2f} solar radii, fills {r1 / lobe(m1 / m2):.2f} of its lobe, "
              f"best tilt {res[j, 1]:.0f} deg, chi-square {res[j, 0]:.1f}, eclipses {'yes' if ecl else 'no'}")
