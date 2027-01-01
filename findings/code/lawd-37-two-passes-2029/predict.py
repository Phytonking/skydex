"""LAWD 37 passes two faint stars in 2029. Needs numpy and astropy. Writes chart.csv and prints every number on the page.
positions.json: A and B in mas (east, north) from the point S, per visit, then the error and relative brightness, from measure_hubble.py
and measure_webb.py (Gaia DR4 frame). Webb errors (6 and 15 mas) come from fake pairs planted in the image, planted_pairs.py."""
import csv, json, os, warnings
import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.time import Time
warnings.filterwarnings("ignore")
H = os.path.dirname(os.path.abspath(__file__)) + "/"
S = (176.4798953526396, -64.84433299466467); MAS = np.pi / 180 / 3.6e6
L = {k: float(v) for k, v in next(csv.DictReader(open(H + "lawd37.csv"))).items() if k != "source_id" and v}
D = json.load(open(H + "positions.json")); rng = np.random.default_rng(3)
te = np.sqrt(8.144 * 0.56 * L["parallax"]); print("Einstein radius for 0.56 Suns: %.1f mas" % te)
shift = lambda s, th=te: 0.5 * (np.sqrt(s**2 + 4 * th**2) - s)
iso = lambda y: Time(y, format="jyear").iso[:10]

def track(T):
    """LAWD 37 east, north of S in mas, with parallax; and the parallax factors"""
    e = get_body_barycentric("earth", Time(T, format="jyear")).xyz.to("AU").value
    a, d = np.radians([L["ra"], L["dec"]])
    p = np.array([-np.sin(a), np.cos(a), 0]); q = np.array([-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)])
    r = np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])
    x = r[:, None] + (p[:, None] * L["pmra"] + q[:, None] * L["pmdec"]) * MAS * (T - 2017.5)
    A, B = np.radians(S); P = np.array([-np.sin(A), np.cos(A), 0]); Q = np.array([-np.sin(B) * np.cos(A), -np.sin(B) * np.sin(A), np.cos(B)])
    R = np.array([np.cos(B) * np.cos(A), np.cos(B) * np.sin(A), np.sin(B)])
    return P @ x / (R @ x) / MAS - L["parallax"] * (p @ e), Q @ x / (R @ x) / MAS - L["parallax"] * (q @ e), -(p @ e), -(q @ e)

def line(star, i, use):
    t = np.array([d["t"] for d in use]) - 2020; y = np.array([d[star][i] for d in use])
    s = np.array([np.sqrt(1.5**2 + (2 * d["rms"])**2 / d["n"] + d[star][2]**2) for d in use])
    A = np.c_[np.ones(len(t)), t] / s[:, None]; C = np.linalg.inv(A.T @ A); p = C @ A.T @ (y / s); c2 = ((A @ p - y / s)**2).sum()
    return p, C * max(1, c2 / max(len(t) - 2, 1)), c2

# control: the 2019 event that Hubble observed
T = np.arange(2019.0, 2021.0, 1 / 365.25); X, Y, fe, fn = track(T)
for g in csv.DictReader(open(H + "gaia_field.csv")):
    if g["source_id"] == "5332606350796955904":
        x = (float(g["ra"]) - S[0]) * np.cos(np.radians(float(g["dec"]))) * 3.6e6 + float(g["pmra"]) * (T - 2017.5) + float(g["parallax"]) * fe
        y = (float(g["dec"]) - S[1]) * 3.6e6 + float(g["pmdec"]) * (T - 2017.5) + float(g["parallax"]) * fn
        s = np.hypot(x - X, y - Y); print("control, 2019 event: closest %s at %.0f mas (published: 2019-11-11 +- 4 d, 380 +- 10 mas)" % (iso(T[s.argmin()]), s.min()))

T = np.arange(2028.0, 2031.0, 1 / 365.25); X, Y, _, _ = track(T); cols = {}
for star in "AB":
    def closest(use, n=0):
        px, Cx, c1 = line(star, 0, use); py, Cy, c2 = line(star, 1, use); out = []
        for k in range(max(n, 1)):
            ax = rng.multivariate_normal(px, Cx) if n else px; ay = rng.multivariate_normal(py, Cy) if n else py
            # LAWD 37's own error: 0.05 mas/yr over 12 yr, and an unknown line-of-sight speed (+-30 km/s)
            per = rng.normal(0, 30) / 4.74047 * L["parallax"] * MAS * -144 if n else 0
            dx = ax[0] + ax[1] * (T - 2020) - X - per * L["pmra"] + (rng.normal(0, .6) if n else 0)
            dy = ay[0] + ay[1] * (T - 2020) - Y - per * L["pmdec"] + (rng.normal(0, .6) if n else 0)
            s = np.hypot(dx, dy); j = s.argmin(); out.append((T[j], s[j]))
        return np.array(out), s, (px, py, np.sqrt(Cx[1, 1]), np.sqrt(Cy[1, 1]), c1, c2)
    _, s, f = closest(D); mc, _, _ = closest(D, 3000); q = np.percentile(mc, [16, 50, 84], axis=0)
    print("\nStar", star, "motion east %.1f +- %.1f, north %.1f +- %.1f mas/yr; chi2 %.1f and %.1f for 6 degrees of freedom" % (f[0][1], f[2], f[1][1], f[3], f[4], f[5]))
    print("  closest %s (%s to %s), %.0f mas (%.0f to %.0f)" % (iso(q[1, 0]), iso(q[0, 0]), iso(q[2, 0]), q[1, 1], q[0, 1], q[2, 1]))
    print("  shift at closest %.1f mas (%.1f to %.1f)" % (shift(q[1, 1]), shift(q[2, 1]), shift(q[0, 1])))
    print("  leaving out one visit:", [(iso(c[0][0][0]), round(c[0][0][1])) for c in (closest([d for d in D if d is not x]) for x in D)])
    for lim in (500, 1000):
        z = T[s < lim]; print("  within %d mas: %s to %s; shift there %.1f mas" % (lim, iso(z[0]), iso(z[-1]), shift(lim)))
    cols[star] = s
with open(H + "chart.csv", "w") as o:
    o.write("year,star_A,star_B\n")
    for i in range(0, len(T), 4):
        if 2028.7 < T[i] < 2030.0: o.write("%.3f,%.0f,%.0f\n" % (T[i], cols["A"][i], cols["B"][i]))
