"""Two more checks after audit.py, for the two objects near a resonance.
DSO0616: how long each spell of locking lasts, and the other angles of the 7:3 resonance, which also use the node (a tilted orbit can be locked through them). DSO0877: the lock with each single night of the orbit's last years left out (2018, 2021, 2023), 11 orbits for 2 million years each.
Usage: python3 mixed.py NAME --cache DIR --out DIR      NAME: dso0616 or dso0877. Writes mixed.json. About 2 minutes."""
import argparse, json, pickle, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); ap.add_argument("--positions"); ap.add_argument("--reuse-runs", action="store_true"); A = ap.parse_args()
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import common; from common import *
n = A.name; setup(A.cache); C_ = common.CACHE; p, q = {"dso0616": (7, 3), "dso0877": (5, 3)}[n]; R = {}
def ang(E, N, s): E = E.astype(float); return np.degrees((p*E[..., 3] - q*N[:, None, 0] - (p - q - s)*E[..., 4] - s*(E[..., 4] - E[..., 5])) % (2*np.pi))    # s: number of nodes in the angle
def gap(w): u = np.sort(w, 0); return np.diff(np.vstack([u, u[:1] + 360]), axis=0).max(0)
def share(w, K): m = len(w)//K; return float(np.mean([(gap(w[i*K:(i + 1)*K]) >= 30) for i in range(m)]))
z = np.load(f"{C_}/{n}_plot.npz")
R["angles"] = {k: [dict(nodes=s, n_locked_whole_run=int((gap(ang(z[k + "_E"], z[k + "_N"], s)) >= 30).sum()), half_swing=round(float(np.median(np.ptp(ang(z[k + "_E"], z[k + "_N"], s), axis=0)/2)), 1), share_of_time_locked={"pieces of 0.1 Myr": round(share(ang(z[k + "_E"], z[k + "_N"], s), 200), 3), "pieces of 1 Myr": round(share(ang(z[k + "_E"], z[k + "_N"], s), 2000), 3)}) for s in range(0, p - q + 1, 2)] for k in ("main", "moved")}
# any of the angles locked in a piece
def anylock(k, K=200): W = [ang(z[k + "_E"], z[k + "_N"], s) for s in range(0, p - q + 1, 2)]; m = len(W[0])//K; return np.any([[gap(w[i*K:(i + 1)*K]) >= 30 for i in range(m)] for w in W], axis=0)
for k in ("main", "moved"): L = anylock(k); R[f"{k}_share_of_time_any_angle_locked"] = [round(float(v), 2) for v in L.mean(0)]
if n == "dso0616":     # locked = within 100,000 years the semi-major axis swings to both sides of the centre of the resonance (by 0.03 au or more)
    K = 200; a = z["main_E"][..., 0].astype(float); om = np.degrees(z["main_E"][..., 5].astype(float)) % 360; m = len(a)//K; B = a[:m*K].reshape(m, K, -1); c = 52.90; L = (B.max(1) > c + .03) & (B.min(1) < c - .03); O = np.degrees(np.angle(np.exp(1j*np.radians(om[:m*K].reshape(m, K, -1))).mean(1))); d = np.abs((O + 90) % 180 - 90)   # distance of the argument of perihelion from 0 or 180 degrees
    first = [int(np.argmin(L[:, j]))*.1 if not L[:, j].all() else m*.1 for j in range(L.shape[1])]; on = [int(((~L[:-1, j]) & L[1:, j]).sum()) + int(L[0, j]) for j in range(L.shape[1])]; mv = z["moved_E"][..., 0].astype(float)[:m*K].reshape(m, K, -1); cr = np.unwrap(np.radians(om), axis=0); rate = (cr[-1] - cr[0])/2/np.pi
    R["in_and_out"] = dict(centre_au=c, n_locked_now=int(L[0].sum()), first_lock_ends_Myr=[round(float(v), 2) for v in np.percentile(first, [0, 25, 50, 75, 100])], share_of_time=[round(float(v), 2) for v in np.percentile(L.mean(0), [0, 25, 50, 75, 100])], spells_in_10Myr=[int(v) for v in np.percentile(on, [0, 50, 100])], locked_share_by_distance_of_perihelion_argument_from_0_or_180={f"{u}-{u + 15} deg": round(float(L[(d >= u) & (d < u + 15)].mean()), 2) for u in range(0, 90, 15)}, turns_of_perihelion_argument_in_10Myr=round(float(np.median(rate)), 2), a_swing_locked=[round(float(a.min()), 2), round(float(a.max()), 2)], moved_orbits_locked_share=round(float(((mv.max(1) > c + .03) & (mv.min(1) < c - .03)).mean()), 3), angle_half_swing_best_first_500kyr=round(float(np.ptp(ang(z["main_E"][:1001, :1], z["main_N"][:1001], 0))/2), 0))
if n == "dso0877":
    obs_ = load(n, find_root(A.positions)); yr = lambda o: int(Time(o[0], format="mjd").jyear)
    def one(y):
        F = first_fit(n, [o for o in obs_ if yr(o) != y]); pickle.dump({"main": dict(x=F["x"], cov=F["cov"], ep=F["ep"])}, open(f"{C_}/{n}_no{y}.pkl", "wb")); f = f"{C_}/{n}_no{y}.npz"
        if not (A.reuse_runs and os.path.exists(f)): subprocess.run([sys.executable, f"{H}/dyn.py", "main", f"{C_}/{n}_no{y}.pkl", f, "2", "0", "11"], stdout=subprocess.DEVNULL, check=True)
        v = np.load(f); w = ang(v["E"], v["N"], 0); return y, dict(a=round(float(elements(F["x"], F["ep"])["a"]), 4), a_error=round(float(np.std([elements(s, F["ep"])["a"] for s in np.random.default_rng(3).multivariate_normal(F["x"], F["cov"], 200)])), 4), orbits=11, n_locked_2Myr=int((gap(w) >= 30).sum()), half_swing=[round(float(u), 1) for u in np.ptp(w, axis=0)/2])
    R["without_year"] = {y: one(y)[1] for y in (2018, 2021, 2023)}
json.dump(R, open(f"{A.out}/mixed.json", "w"), indent=1); print(json.dumps(R))
