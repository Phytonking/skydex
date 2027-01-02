"""Looks through the Minor Planet Center's file of unlinked detections (ITF) for tracklets that fit an orbit made only from the finding's own positions.
Usage: python3 itf_search.py NAME --cache DIR --out DIR     Writes itf_tracklets.csv: every line of each matching tracklet, with its miss from the prediction."""
import argparse, csv, gzip, os, sys, json
ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); ap.add_argument("--positions"); A = ap.parse_args()
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
name = A.name; setup(A.cache); root = find_root(A.positions); obs_ = load(name, root); F = first_fit(name, obs_)
x, cov, ep = F["x"], F["cov"], F["ep"]; itf = get("https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz", "itf.txt.gz")
# place every 10 days from 2000 to the end of 2026, seen from the centre of the Earth, for the best orbit and 30 variations
g = np.arange(51544., 61410., 5.); jg, og = observer(g, [None]*len(g)); S = np.vstack([x, np.random.default_rng(5).multivariate_normal(x, cov, 30)]); a, d, _ = sky(S, ep, jg, og)
a0, d0 = np.unwrap(np.radians(a[:, 0])), d[:, 0]; err = np.hypot((a[:, 1:] - a[:, :1])*np.cos(np.radians(d0))[:, None], d[:, 1:] - d[:, :1]).std(1)*3600
from scipy.interpolate import CubicSpline
fa, fd = CubicSpline(g, a0), CubicSpline(g, d0); MD = {}
def mjd_day(y, mo, dd):
    k = (y, mo)
    if k not in MD: MD[k] = Time(f"{y}-{mo}-01", scale="utc").mjd
    return MD[k] + float(dd) - 1
hits = {}; n = 0; seen = 0
# coarse cut on declination and right ascension degrees from a table by month, then the exact comparison
box = {}
for y in range(2000, 2027):
    for mo in range(1, 13):
        t = mjd_day(str(y), f"{mo:02d}", 1) + np.arange(0, 32, 2); box[f"{y} {mo:02d}".encode()] = (np.degrees(fa(t)) % 360, fd(t))
lim = {k: (v[1].min() - .1, v[1].max() + .1, v[0]) for k, v in box.items()}
for l in gzip.open(itf, "rb"):
    b = lim.get(l[15:22])
    if b is None: continue
    n += 1
    try: dg = int(l[45:47]) + int(l[48:50])/60
    except ValueError: continue
    if l[44:45] == b"-": dg = -dg
    if not b[0] - .03 < dg < b[1] + .03: continue
    s = l.decode("ascii", "replace")
    try: r = 15*(int(s[32:34]) + int(s[35:37])/60 + float(s[38:44])/3600); q = (abs(int(s[45:47])) + int(s[48:50])/60 + float(s[51:56])/3600)*(-1 if s[44] == "-" else 1); t = mjd_day(s[15:19], s[20:22], s[23:32])
    except ValueError: continue
    dr = (r - np.degrees(fa(t)) + 180) % 360 - 180; seen += 1
    if np.hypot(dr*np.cos(np.radians(q)), q - fd(t))*3600 < 20 + 4*np.interp(t, g, err): hits.setdefault(s[5:12], []).append((t, r, q, s[77:80], s[65:71].strip()))
rows = []
for k, v in hits.items():
    v.sort(); t = np.array([h[0] for h in v]); site = [h[3] if h[3] in SITE else None for h in v]; j, o = observer(t, site); a, d, _ = sky(S, ep, j, o); c = np.cos(np.radians(d[:, 0]))
    dx = (np.array([h[1] for h in v]) - a[:, 0])*c*3600; dy = (np.array([h[2] for h in v]) - d[:, 0])*3600; p = np.hypot((a[:, 1:] - a[:, :1])*c[:, None], d[:, 1:] - d[:, :1]).std(1)*3600
    if np.hypot(np.median(dx), np.median(dy)) > 2 + 4*p.max() or np.hypot(dx - np.median(dx), dy - np.median(dy)).max() > 3: continue    # wrong place or wrong motion
    for h, e, f, q in zip(v, dx, dy, p): rows.append([k.strip(), round(h[0], 6), round(h[1], 6), round(h[2], 6), h[3], h[4], round(float(e), 2), round(float(f), 2), round(float(q), 2)])
with open(f"{A.out}/itf_tracklets.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(["tracklet", "mjd_utc", "ra_deg", "dec_deg", "site", "mag", "miss_E_arcsec", "miss_N_arcsec", "prediction_error_arcsec"]); w.writerows(rows)
print(name, "lines in date range", n, "near in declination", seen); [print(*r) for r in rows]
