"""Independent audit of a trans-Neptunian finding from its published positions. Usage:
  python3 itf_search.py NAME --cache DIR --out DIR && python3 audit.py NAME --cache DIR --out DIR      NAME: dso0616, dso0877, dso0229 or dso0235
1 fits the orbit; 2 predicts each night from the others; 3 moves one night on purpose (must be rejected); 4 compares with other observers' unlinked tracklets (itf_tracklets.csv) and adds them to the fit;
5 runs the best orbit and 40 variations drawn from the fit's covariance 10 million years forward, with half the time step as a check; 6 does the same for a known object of the same resonance and for the same orbit moved in and out;
7 compares with every object on the Minor Planet Center's distant list. Writes results.json. 2 to 6 minutes on 4 cores."""
import argparse, json, pickle, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); ap.add_argument("--positions", help="folder findings/code of the repository"); ap.add_argument("--reuse-runs", action="store_true", help="use forward runs already in the cache"); A = ap.parse_args()
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import common; from common import *
name = A.name; setup(A.cache); C_ = common.CACHE; O_ = os.path.abspath(A.out); os.makedirs(O_, exist_ok=True); pub = load(name, find_root(A.positions)); R = {"object": name}
RES, CTRL = {"dso0616": ((7, 3), "2001 XT254"), "dso0877": ((5, 3), "2001 XP254"), "dso0229": ((21, 4), "2013 RG124"), "dso0235": ((13, 2), "2013 RG124")}[name]
ERR = {"W84": .15, "T09": .15, "568": .3, "V00": .4, "G96": .8, "V06": .4}     # errors given to other observers' positions, arcsec
SAME = {"RTN46"}                                        # the same exposures that the finding already uses
def draw(x, cov, n, seed=11): return np.random.default_rng(seed).multivariate_normal(x, cov, n)
def spread(x, cov, ep):
    e = elements(x, ep); E = [elements(s, ep) for s in draw(x, cov, 400, 3)]; return {k: [round(float(e[k]), 6), round(float(np.std([q[k] for q in E])), 6)] for k in e}
class Set:
    def __init__(s, L, x0, ep): s.m, s.ra, s.de, s.sg = arrays(L); s.jd, s.ob = observer(s.m, [o[4] for o in L]); s.ep = ep; s.night = nights(s.m); s.x, s.cov, s.r, _ = fit(s.jd, s.ob, s.ra, s.de, s.sg, x0, ep); s.n = len(L)
    def summary(s): return dict(positions=s.n, nights=len(set(s.night)), arc_years=round(float(np.ptp(s.m))/365.25, 1), chi2=round(float((s.r**2).sum()), 1), dof=2*s.n - 6, rms_arcsec=round(float(np.sqrt(((s.r.reshape(2, -1)*s.sg)**2).mean())), 3), elements_barycentric=spread(s.x, s.cov, s.ep), epoch_jd=s.ep)
    def predict(s, keep):
        """Fit `keep`, predict the rest, one line per night: mean miss (E, N arcsec), 1-sigma prediction error, chi2 with 2 degrees of freedom."""
        y, c, q, _ = fit(s.jd, s.ob, s.ra, s.de, s.sg, s.x, s.ep, keep=keep); S = np.vstack([y, draw(y, c, 200, 3)]); a, d, _ = sky(S, s.ep, s.jd, s.ob); out = []
        for k in sorted(set(s.night[~keep])):
            w = np.where((s.night == k) & ~keep)[0]; W = 1/s.sg[w]**2; W /= W.sum(); co = np.cos(np.radians(s.de[w]))*3600
            v = np.array([W@((s.ra[w] - a[w, 0])*co), W@((s.de[w] - d[w, 0])*3600)]); D = np.cov(np.array([W@((a[w, 1:] - a[w, :1])*co[:, None]), W@((d[w, 1:] - d[w, :1])*3600)])); e2 = max(1/np.sum(1/s.sg[w]**2), .03**2)
            out.append(dict(mjd=round(float(W@s.m[w]), 4), n=len(w), miss_E=round(float(v[0]), 3), miss_N=round(float(v[1]), 3), pred_err=round(float(np.sqrt(np.trace(D))), 3), chi2=round(float(v@np.linalg.solve(D + np.eye(2)*e2, v)), 2)))
        return out
f0 = first_fit(name, pub); P = Set(pub, f0["x"], f0["ep"]); ep = P.ep; R["fit_published"] = P.summary()
lo = []
for k in sorted(set(P.night)): lo += P.predict(P.night != k)
R["leave_one_night_out"] = [v for v in lo if v["pred_err"] < 60]     # with one of only three nights left out, the other two do not fix an orbit
T = [r for r in csv.DictReader(open(f"{O_}/itf_tracklets.csv"))] if os.path.exists(f"{O_}/itf_tracklets.csv") else []; TR = {}
for r in T: TR.setdefault(r["tracklet"], []).append(r)
R["other_observers_tracklets"] = {k: dict(date=Time(float(v[0]["mjd_utc"]), format="mjd").iso[:10], site=sorted({r["site"] for r in v}), n=len(v), mean_miss_E=round(float(np.mean([float(r["miss_E_arcsec"]) for r in v])), 2), mean_miss_N=round(float(np.mean([float(r["miss_N_arcsec"]) for r in v])), 2), prediction_error=float(v[0]["prediction_error_arcsec"]), same_exposures_as_finding=k in SAME) for k, v in TR.items()}
add = [(float(r["mjd_utc"]), float(r["ra_deg"]), float(r["dec_deg"]), ERR.get(r["site"], .5), r["site"] if r["site"] in SITE else None, k) for k, v in TR.items() if k not in SAME for r in v]
Q = Set(sorted(pub + add, key=lambda o: o[0]), P.x, ep) if add else P; R["fit_with_tracklets"] = Q.summary() if add else None
if add: R["leave_one_night_out_with_tracklets"] = [v for k in sorted(set(Q.night)) for v in Q.predict(Q.night != k)]
B = {}
for s_ in (1., 3.):
    c2 = []
    for k in sorted(set(Q.night)):
        for dx, dy in ((s_, 0), (0, s_)):
            f = Q.night == k; q = fit(Q.jd, Q.ob, Q.ra + f*dx/3600/np.cos(np.radians(Q.de)), Q.de + f*dy/3600, Q.sg, Q.x, ep)[2]; c2.append(float((q**2).sum()))
    B[str(s_)] = [round(min(c2), 1), round(float(np.median(c2)), 1)]
R["planted_shift_arcsec_to_min_and_median_chi2"] = B
# --- orbits to run forward
c_ = lambda ch: int(ch) if ch.isdigit() else ord(ch) - 55; L = []
for l in open(get("https://www.minorplanetcenter.net/iau/MPCORB/Distant.txt", "Distant.txt")):
    try: L.append((l[166:194].strip() or l[:7], l[20:25], float(l[92:103]), float(l[70:79]), float(l[59:68]), float(l[48:57]), float(l[37:46]), float(l[26:35])))
    except ValueError: pass
L = [v for v in L if v[2] > 0 and v[3] < .99]; epoch = lambda e_: Time(f"{c_(e_[0])*100 + int(e_[1:3])}-{c_(e_[3]):02d}-{c_(e_[4]):02d}", scale="tt").jd; kn = [v for v in L if v[0].endswith(CTRL)][0]
el = elements(Q.x, ep); DA = (-1.5, -1., -.7, -.4, -.2, .2, .4, .7, 1., 1.5)
W = {"main": dict(x=Q.x, cov=Q.cov, ep=ep), "half_step": dict(X=np.array([Q.x]), ep=ep), "known": dict(X=np.array([from_elements(*kn[2:], epoch(kn[1]))]), ep=epoch(kn[1])), "moved": dict(X=np.array([from_elements(el["a"] + d, el["e"], el["i"], el["node"], el["peri"], el["M"], ep, helio=False) for d in DA]), ep=ep)}
pickle.dump(W, open(f"{C_}/{name}_orbits.pkl", "wb"))
def run(job):
    k, i, j = job; f = f"{C_}/{name}_{k}_{i}.npz"
    if not (A.reuse_runs and os.path.exists(f)): subprocess.run([sys.executable, f"{H}/dyn.py", k, f"{C_}/{name}_orbits.pkl", f, "10", str(i), str(j)], env={**os.environ, "DT": "90" if k == "half_step" else "180"}, stdout=subprocess.DEVNULL, check=True)
    return k, i, dict(np.load(f))
size = {k: len(v["X"]) if "X" in v else 41 for k, v in W.items()}; jobs = [(k, i, min(i + 11, size[k])) for k in W for i in range(0, size[k], 11)]; Z = {}
with ThreadPoolExecutor(4) as pool:
    for k, i, z in pool.map(run, jobs): Z[k] = z if i == 0 else dict(t=z["t"], N=Z[k]["N"], E=np.concatenate([Z[k]["E"], z["E"]], axis=1))
np.savez_compressed(f"{C_}/{name}_plot.npz", da=DA, **{f"{k}_{v}": Z[k][v] for k in Z for v in ("E", "N", "t")})
def angle(E, N, p, q): return np.degrees((p*E[..., 3].astype(float) - q*N[:, None, 0] - (p - q)*E[..., 4]) % (2*np.pi))
def gap(a):
    a = np.sort(a[np.isfinite(a)]); return float(np.diff(np.r_[a, a[0] + 360]).max()) if len(a) > 50 else 0.
def locked(ph, K=200):   # share of 100,000 year pieces in which the angle leaves a gap of 30 degrees or more
    n = len(ph)//K; return np.array([[gap(ph[i*K:(i + 1)*K, j]) >= 30 for j in range(ph.shape[1])] for i in range(n)])
def describe(E, N):
    a, e = E[..., 0].astype(float), E[..., 1].astype(float); ok = (a > 0) & np.isfinite(a); lost = ~ok.all(0); w = angle(E, N, *RES); K = locked(w); g = np.array([gap(w[:, j]) for j in range(w.shape[1])]); aa = np.where(ok, a, np.nan); da = np.nanmax(aa, 0) - np.nanmin(aa, 0)
    first = [int(np.argmin(K[:, j])) if not K[:, j].all() else len(K) for j in range(K.shape[1])]; am = np.median(a[:200], 0)
    o = dict(orbits=E.shape[1], resonance="%d:%d" % RES, n_locked_whole_run=int((g >= 30).sum()), n_locked_every_100kyr_piece=int(K.all(0).sum()), n_locked_first_100kyr=int(K[0].sum()), share_of_time_locked=round(float(K.mean()), 3), share_of_time_locked_best=round(float(K[:, 0].mean()), 3), lock_ends_Myr_median=round(float(np.median(first))*.1, 1), a_change_median=round(float(np.median(da)), 3), a_change_max=round(float(np.max(da)), 3), n_a_change_below_1p5=int(((da < 1.5) & ~lost).sum()), n_unbound=int(lost.sum()), q_min=round(float(np.nanmin(np.where(ok, a*(1 - e), np.nan))), 2), mean_a_first_100kyr=[round(float(am.min()), 3), round(float(am.max()), 3)], n_scattered_1p5_within_Myr={str(t): int((np.nanmax(aa[:int(t*2000) + 1], 0) - np.nanmin(aa[:int(t*2000) + 1], 0) >= 1.5).sum()) for t in (.1, 1, 3, 10)})
    G = g >= 30
    if G.any(): sw = np.ptp((w[:, G] + (0 if RES != (1, 1) else 0)), axis=0)/2; o["half_swing_median"] = round(float(np.median(sw)), 1); o["half_swing_range"] = [round(float(sw.min()), 1), round(float(sw.max()), 1)]; o["angle_centre"] = round(float(np.median((w[:, G].max(0) + w[:, G].min(0))/2)), 1)
    return o
R["forward_10Myr"] = {k: describe(Z[k]["E"], Z[k]["N"]) for k in ("main", "half_step", "known")}; R["forward_10Myr"]["known"]["name"] = CTRL
R["forward_10Myr"]["moved"] = [dict(da_au=d, **describe(Z["moved"]["E"][:, [j]], Z["moved"]["N"])) for j, d in enumerate(DA)]
# --- Minor Planet Center distant list
i0, i1 = int(Q.m.argmin()), int(Q.m.argmax()); sel = [i0, i1]; best = []
for e_ in {v[1] for v in L}:
    S = [v for v in L if v[1] == e_]; E_ = epoch(e_); a, d, _ = sky(np.array([from_elements(*v[2:], E_) for v in S]), E_, Q.jd[sel], Q.ob[sel])
    s = np.hypot(((a - Q.ra[sel][:, None] + 180) % 360 - 180)*np.cos(np.radians(Q.de[sel]))[:, None], d - Q.de[sel][:, None])*60; best += [(float(s[:, j].max()), S[j][0], *map(float, s[:, j])) for j in range(len(S))]
best.sort(); R["mpc_distant_list"] = dict(objects=len(L), within_1_arcmin_on_both_dates=sum(b[0] < 1 for b in best), nearest=[dict(name=b[1], arcmin_first=round(b[2], 1), arcmin_last=round(b[3], 1)) for b in best[:3]])
json.dump(R, open(f"{O_}/results.json", "w"), indent=1); print(json.dumps(R))
