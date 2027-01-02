"""After audit.py: runs the best orbit and 20 variations 100 million years forward, and looks for a resonance with Neptune among all ratios p:q with q up to 8.
Usage: python3 longrun.py NAME --cache DIR --out DIR      NAME: dso0229 or dso0235. Writes longrun.json and long_chart.npz in the cache. About 15 minutes on 4 cores."""
import argparse, json, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); ap.add_argument("--positions"); ap.add_argument("--reuse-runs", action="store_true"); ap.add_argument("--myr", type=float, default=100); A = ap.parse_args()
H = os.path.dirname(os.path.abspath(__file__)); C = os.path.abspath(A.cache); n = A.name
def run(job):
    i, j = job; f = f"{C}/{n}_long_{i}.npz"
    if not (A.reuse_runs and os.path.exists(f)): subprocess.run([sys.executable, f"{H}/dyn.py", "main", f"{C}/{n}_orbits.pkl", f, str(A.myr), str(i), str(j)], env={**os.environ, "STEP": "10000", "DE440": f"{C}/de440s.bsp"}, stdout=subprocess.DEVNULL, check=True)
    return dict(np.load(f))
with ThreadPoolExecutor(4) as p: Z = list(p.map(run, [(0, 6), (6, 11), (11, 16), (16, 21)]))
E = np.concatenate([z["E"] for z in Z], axis=1).astype(float); t = Z[0]["t"]/1e6; a, e, inc = E[..., 0], E[..., 1], np.degrees(E[..., 2]); bound = (a > 0) & np.isfinite(a) & (a < 2000)
alive = np.logical_and.accumulate(bound, axis=0); a = np.where(alive, a, np.nan); q = a*(1 - e); inc = np.where(alive, inc, np.nan); np.savez_compressed(f"{C}/{n}_longplot.npz", t=t, a=a, q=q, i=inc)
ev = []                                                       # time at which the semi-major axis has first changed by 3 au (range so far)
for j in range(a.shape[1]):
    x = np.where(np.isnan(a[:, j]), 1e9, a[:, j]); r = np.maximum.accumulate(x) - np.minimum.accumulate(x); ev.append(float(t[np.argmax(r >= 3)]) if (r >= 3).any() else None)
R = dict(object=n, million_years=A.myr, orbits=a.shape[1], lost=int((~alive[-1]).sum()), lost_at_Myr=sorted(round(float(t[np.argmin(alive[:, j])]), 1) for j in range(a.shape[1]) if not alive[-1, j]),
         a_changed_3au_at_Myr=[None if v is None else round(v, 2) for v in ev], n_a_changed_less_than_3au=sum(v is None for v in ev), a_change=[round(float(v), 2) for v in np.nanmax(a, 0) - np.nanmin(a, 0)], a_end=[None if np.isnan(v) else round(float(v), 1) for v in a[-1]],
         q_min=[round(float(v), 1) for v in np.nanmin(q, 0)], q_max=[round(float(v), 1) for v in np.nanmax(q, 0)], i_min=[round(float(v), 1) for v in np.nanmin(inc, 0)], i_max=[round(float(v), 1) for v in np.nanmax(inc, 0)], best_orbit_by_10Myr=dict(a=[round(float(v), 2) for v in np.nanmedian(a[:-1, 0].reshape(10, -1), 1)], q=[round(float(v), 2) for v in np.nanmedian(q[:-1, 0].reshape(10, -1), 1)], i=[round(float(v), 2) for v in np.nanmedian(inc[:-1, 0].reshape(10, -1), 1)]))
# resonance scan over the first 10 million years of audit.py's main run (every 500 years): every p:q within 1.5 au, every angle with an even number of nodes
z = np.load(f"{C}/{n}_plot.npz"); X = z["main_E"].astype(float); N = z["main_N"]; am = np.median(X[:200, :, 0]); found = []; tried = 0
from math import gcd
for qq in range(1, 9):
    for pp in range(qq + 1, 10*qq):
        ares = 30.07*(pp/qq)**(2/3)
        if gcd(pp, qq) > 1 or abs(ares - am) > 1.5: continue
        for s in range(-(pp - qq), 2*(pp - qq) + 1, 2 if True else 1):       # s = number of nodes
            if s % 2: continue
            tried += 1; w = np.degrees((pp*X[..., 3] - qq*N[:, None, 0] - (pp - qq - s)*X[..., 4] - s*(X[..., 4] - X[..., 5])) % (2*np.pi)); best = 0
            for T, name in ((2000, "first 1 Myr"), (len(w), "10 Myr")):
                u = np.sort(w[:T], 0); gap = np.diff(np.vstack([u, u[:1] + 360]), axis=0).max(0); k = int((gap >= 30).sum())
                if k: found.append(dict(resonance=f"{pp}:{qq}", nodes=s, span=name, orbits_locked=k))
R["resonance_scan"] = dict(a_first_100kyr=round(float(am), 2), angles_tried=tried, found=found)
json.dump(R, open(f"{A.out}/longrun.json", "w"), indent=1); print(json.dumps(R))
