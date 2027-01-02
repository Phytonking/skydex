"""Independent check of the TESS light curve and first light of AT 2023ljj.
Usage: python3 tess_audit.py --cache DIR --out DIR   (numpy, scipy, astropy, matplotlib; downloads about 500 MB from MAST, then about 10 s)
Steps: sector 66 cutout (45 x 45 pixels) -> 2-hour means -> minus the quiet days before BTJD 3104 -> star shape + background fitted
at the supernova and at 86 empty places, in five ways -> half-day means -> fits of a rise -> the same fits on planted rises."""
import argparse, csv, glob, io, json, os, urllib.request, zipfile, numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ap = argparse.ArgumentParser(); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); A = ap.parse_args(); os.makedirs(A.cache, exist_ok=True); os.makedirs(A.out, exist_ok=True)
RA, DEC, Z, R = 302.81553, -80.95707, .0186, {}
B66 = f"{A.cache}/b66.npz"
if not os.path.exists(B66):
    u = f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={RA}&dec={DEC}&x=45&y=45&units=px&sector=66"
    z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(u, timeout=1200).read())); f = fits.open(io.BytesIO(z.read(z.namelist()[0])), memmap=False); t = f[1].data
    T, Q, F = np.array(t["TIME"], float), np.array(t["QUALITY"]), np.array(t["FLUX"], np.float32); ok = np.isfinite(T) & np.isfinite(F).all((1, 2)) & (Q == 0); b = np.floor(T * 12); o = []
    for x in np.unique(b[ok]):
        g = ok & (b == x)
        if g.sum() < 9: continue
        y = F[g]; m = np.median(y, 0); sd = 1.4826 * np.median(abs(y - m), 0) + .01; k = abs(y - m) < 4 * sd; o.append((T[g].mean(), (y * k).sum(0) / k.sum(0), g.sum()))
    np.savez(B66, t=np.array([v[0] for v in o]), F=np.array([v[1] for v in o]), n=np.array([v[2] for v in o]), xy=np.array(WCS(f[2].header).all_world2pix(RA, DEC, 0)))
z = np.load(B66); t, F, n = z["t"], z["F"].astype(float), z["n"]; x0, y0 = z["xy"]; N = F.shape[1]; yy, xx = np.mgrid[:N, :N].astype(float)
ref = np.median(F[(t > 3097.6) & (t < 3104.)], 0); D = F - ref; I = D[(t > 3120.3) & (t < 3121.4)].mean(0); s = np.s_[int(y0) - 4:int(y0) + 6, int(x0) - 4:int(x0) + 6]
def star(x, y, a, b, th):
    u, v = xx - x, yy - y; U, V = u * np.cos(th) + v * np.sin(th), v * np.cos(th) - u * np.sin(th); o = 0; k = (np.arange(5) + .5) / 5 - .5
    for i in k:
        for j in k: o = o + np.exp(-.5 * ((U + i * np.cos(th) + j * np.sin(th)) / a) ** 2 - .5 * ((V + j * np.cos(th) - i * np.sin(th)) / b) ** 2)
    return o / 25 / (2 * np.pi * a * b)
p = least_squares(lambda p: (p[0] * star(*p[1:6]) + p[6] + p[7] * (xx - x0) + p[8] * (yy - y0) - I)[s].ravel(), [55, x0, y0, .8, .8, .3, np.median(I), 0, 0]).x
gy, gx = np.gradient(ref); base = np.percentile(ref, 10)
def series(x, y, h, deg, grad=True, cap=150):
    i, j = int(round(x)), int(round(y)); q = np.s_[j - h:j + h + 1, i - h:i + h + 1]; u, v = (xx[q] - i) / h, (yy[q] - j) / h; m = (ref[q] - base) < cap
    C = [star(x, y, *p[3:6])[q]] + [u ** a * v ** b for a in range(deg + 1) for b in range(deg + 1 - a)] + ([gx[q] / 100, gy[q] / 100] if grad else [])
    return np.linalg.lstsq(np.array([c[m] for c in C]).T, D[:, q[0], q[1]][:, m].T, rcond=None)[0][0]
fx, fy = p[1] % 1, p[2] % 1
places = [(i + fx, j + fy) for j in range(8, N - 9, 2) for i in range(8, N - 9, 2) if np.hypot(i + fx - p[1], j + fy - p[2]) > 6 and (ref[j - 1:j + 4, i - 1:i + 4] - base).max() < 60]
WAYS = [("box 6, curved background", dict(h=6, deg=2)), ("box 5, curved background", dict(h=5, deg=2)), ("box 4, sloping background", dict(h=4, deg=1)), ("box 7, cubic background", dict(h=7, deg=3)), ("box 6, no pointing terms", dict(h=6, deg=2, grad=False))]
K = [k for w in np.arange(3097.5, 3126.5, .5) for k in [(t >= w) & (t < w + .5)] if k.sum() >= 3]; half = lambda a: np.array([np.average(a[..., k], axis=-1, weights=n[k]) for k in K]).T
T = half(t); sky = half(np.median(D.reshape(len(D), -1), 1)); FV, EV = [], []
for _, kw in WAYS: FV.append(half(series(p[1], p[2], **kw))); EV.append(half(np.array([series(a, b, **kw) for a, b in places])))
FV, EV = np.array(FV), np.array(EV); SD = 1.4826 * np.median(abs(EV - np.median(EV, 1)[:, None]), 1)
# --- rise fits: straight power law and the bent one of arXiv:2307.11815; exponent weighted with 1.93 +/- 0.57 from the same paper
k = T > 3119; g1 = np.linspace(-2.5, 2.5, 2001); pk = [(3122 + g1[v.argmax()], v.max()) for f in FV for v in [np.polyval(np.polyfit(T[k] - 3122, f[k], 3), g1)]]; tpk = np.median([a for a, _ in pk])
G, X, sub = np.arange(3098, 3111.01, .1), np.arange(.6, 5.01, .1), np.linspace(-.23, .23, 7); prior = np.exp(-.5 * ((X - 1.93) / .57) ** 2)
straight = np.array([[(np.clip(T[:, None] + sub - a, 0, None) ** b).mean(1) for b in X] for a in G])
def bend(a, b): x = np.clip((T[:, None] + sub - a) / (1 + Z), 1e-9, None); r = (tpk - a) / (1 + Z); return np.where(x > 1e-8, x ** (b * np.clip(1 - x / (r * (1 + np.log(r))), .1, None)), 0).mean(1)
bent = np.array([[bend(a, b) for b in X] for a in G])
def post(f, E, end, M, w):
    k = T < end; E = E - np.median(E, 0); C = np.cov(E[:, k].T); C = .7 * C + .3 * np.diag(np.diag(C)) + np.eye(k.sum()) * .09 + .25; I = np.linalg.inv(C); m = M[:, :, k]
    a = np.einsum("ijk,kl,l->ij", m, I, f[k]); b = np.einsum("ijk,kl,ijl->ij", m, I, m); b = np.where(b > 0, b, np.inf); c = -a ** 2 / b; L = np.exp(-.5 * (c - c.min())) * w; return L.sum(1) / L.sum(), L.sum(0) / L.sum()
pct = lambda q, x: [round(float(v), 2) for v in np.interp((.025, .16, .5, .84, .975), np.cumsum(q) / q.sum(), x)]
def run(M, w): P = [post(FV[i], EV[i], e, M, w) for i in range(5) for e in (3113.6, 3115.1)]; return np.mean([a for a, _ in P], 0), np.mean([b for _, b in P], 0)
S, B = run(straight, prior), run(bent, prior); S1, B1 = run(straight, 1.), run(bent, 1.); both = (S[0] + B[0]) / 2
# --- planted rises
pl = {}
for a, b in ((3107.5, 2.3), (3106., 2.5)):
    m = straight[np.argmin(abs(G - a)), np.argmin(abs(X - b))]; j = np.argmin(abs(T - 3115.25)); y = FV[0][j] / m[j] * m; r = []
    for e in range(len(places)): q = post(y + EV[0][e] - np.median(EV[0], 0), np.delete(EV[0], e, 0), 3115.1, straight, prior)[0]; r.append(np.interp(.5, np.cumsum(q), G))
    pl[f"planted at {a}, exponent {b}"] = [round(float(v), 2) for v in np.percentile(r, [16, 50, 84])]
rank = (EV >= FV[:, None]).sum(1); beats = [float(round(T[max(np.where(r > 0)[0]) + 1], 2)) for r in rank]
hr = [float(np.interp(v / 2, f[(T > 3110) & (T < 3120)], T[(T > 3110) & (T < 3120)])) for f, (_, v) in zip(FV, pk)]
J = lambda b: round(b - 3095.5, 2)      # BTJD -> day of June 2023 (BTJD 3096.5 = 1.0 June)
q = pct(both, G); R = dict(places=len(places), half_days=len(T), fitted_pixel=[round(float(v), 2) for v in p[1:3]], first_light_btjd=dict(straight=pct(S[0], G), bent=pct(B[0], G), both=q, straight_any_exponent=pct(S1[0], G), bent_any_exponent=pct(B1[0], G)), first_light_june=[J(v) for v in q], exponent=dict(straight=pct(S[1], X), bent=pct(B[1], X)), planted_rises=pl,
    above_all_empty_places_from_btjd=dict(zip([w for w, _ in WAYS], beats)), peak_btjd=[round(float(a), 2) for a, _ in pk], peak_june_median=J(float(tpk)), peak_flux=[round(float(v), 1) for _, v in pk], half_peak_btjd=[round(h, 2) for h in hr], share_of_peak_at_3109_75=[round(float(f[np.argmin(abs(T - 3109.75))] / v), 3) for f, (_, v) in zip(FV, pk)])
json.dump(R, open(f"{A.out}/results.json", "w"), indent=1); print(json.dumps(R, indent=1))
with open(f"{A.out}/light_curve.csv", "w") as o:
    w = csv.writer(o, lineterminator="\n"); w.writerow(["btjd", "day_of_june", "flux_e_s", "err_e_s", "brightest_empty_place", "sky_above_quiet_e_s_px"] + [f"flux_way_{i + 1}" for i in range(1, 5)])
    for i in range(len(T)): w.writerow([f"{T[i]:.3f}", f"{J(T[i]):.2f}", f"{FV[0][i]:.2f}", f"{SD[0][i]:.2f}", f"{EV[0][:, i].max():.2f}", f"{sky[i]:.1f}"] + [f"{v[i]:.2f}" for v in FV[1:]])
orig = None; here = os.path.dirname(os.path.abspath(__file__))
for c in (f"{here}/../../../../code/at-2023ljj-supernova-from-first-light/tess_halfday.csv", f"{A.cache}/tess_halfday.csv"):
    if os.path.exists(c): orig = np.array([[float(r["btjd"]), float(r["flux_e_s"])] for r in csv.DictReader(open(c))]); break
with open(f"{A.out}/chart.csv", "w") as o:
    w = csv.writer(o, lineterminator="\n"); w.writerow(["day", "ours", "finding", "empty"])
    for i in range(len(T)): w.writerow([J(T[i]), round(100 * FV[0][i] / pk[0][1], 2), round(100 * float(np.interp(T[i], *orig.T)) / 58.3, 2), round(100 * EV[0][:, i].max() / pk[0][1], 2)])
plt.rcParams.update({"font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "legend.frameon": False, "legend.fontsize": 7.5})
BL, OR, GY = "#1f5fa8", "#c8501e", "#8a8a8a"; d = T - 3095.5; u = 100 / pk[0][1]; fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.1), layout="constrained"); leg = dict(loc="upper center", bbox_to_anchor=(.5, -.2), ncols=2, handletextpad=.4, columnspacing=1)
ax[0].plot(d, EV[0].T * u, color=GY, lw=.3, alpha=.35); ax[0].plot([], [], color=GY, lw=.8, label="86 empty places"); ax[0].plot(orig[:, 0] - 3095.5, orig[:, 1] / .583, "s", ms=3, mfc="none", color=OR, mew=.8, label="The finding"); ax[0].errorbar(d, FV[0] * u, SD[0] * u, fmt="o", ms=2.8, lw=.8, color=BL, label="This check")
ax[0].axvspan(9.5, 16, color="#f3ead2", lw=0, zorder=0); ax[0].text(9.7, 23.2, "stray light", fontsize=7, va="top"); ax[0].set(xlim=(2, 16.6), ylim=(-7, 24), xlabel="Day of June 2023 (UTC)", ylabel="Light (% of the peak)", title="a  The start, measured twice"); ax[0].legend(**{**leg, "ncols": 3})
ax[1].plot(G - 3095.5, both / both.max(), color=BL, lw=1.5, label="Both rise shapes"); ax[1].plot(G - 3095.5, S[0] / both.max(), color=BL, lw=.9, ls="--", label="Straight"); ax[1].plot(G - 3095.5, B[0] / both.max(), color=BL, lw=.9, ls=":", label="Bent")
ax[1].axvspan(12 - 1.2, 12 + .9, color=OR, alpha=.2, lw=0); ax[1].text(10.7, 1.98, "the finding's\nrange", color="#9c3c12", fontsize=7, ha="right", va="top"); ax[1].set(xlim=(3, 15), ylim=(0, 2.05), xlabel="Day of first light, June 2023", ylabel="Relative probability", title="b  When the light began"); ax[1].legend(**{**leg, "ncols": 3, "handlelength": 1.6}); fig.savefig(f"{A.out}/figure.png", dpi=220); plt.close(fig)
