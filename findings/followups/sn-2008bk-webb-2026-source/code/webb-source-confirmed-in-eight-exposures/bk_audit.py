"""Independent check of the faint Webb source at the place of SN 2008bk.
Usage: python3 bk_audit.py --cache DIR --out DIR   (numpy, scipy, astropy, photutils, matplotlib; downloads 1.9 GB of public Hubble and
Webb images the first time, then about 2 minutes)"""
import argparse, csv, json, os, urllib.request, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from snlib import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ap = argparse.ArgumentParser(); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); A = ap.parse_args(); os.makedirs(A.cache, exist_ok=True); os.makedirs(A.out, exist_ok=True)
S3 = "https://stpubdata.s3.amazonaws.com/"; RA, DEC = 359.460405, -32.555779
F = {"2011 F555W": "hst/public/ibku/hst_12285_01/hst_12285_01_wfc3_uvis_f555w_ibku01_drc.fits", "2011 F814W": "hst/public/ibku/hst_12285_01/hst_12285_01_wfc3_uvis_f814w_ibku01_drc.fits", "2017 F555W": "hst/public/id96/hst_14668_25/hst_14668_25_wfc3_uvis_f555w_id9625_drc.fits", "2017 F814W": "hst/public/id96/hst_14668_25/hst_14668_25_wfc3_uvis_f814w_id9625_drc.fits"}
JF = [f"jwst/public/jw10046/jw10046006005/jw10046006005_02101_0000{k}_nrcb3_cal.fits" for k in (1, 2, 3, 4)] + [f"jwst/public/jw10046/jw10046006006/jw10046006006_02101_0000{k}_nrcb1_cal.fits" for k in (1, 2, 3, 4)]
loc = lambda f: f"{A.cache}/{os.path.basename(f)}"
def need(f):
    if not os.path.exists(loc(f)): urllib.request.urlretrieve(S3 + f, loc(f))
with ThreadPoolExecutor(4) as p: list(p.map(need, [*F.values(), *JF]))
H = {k: image(loc(v)) for k, v in F.items()}; R = {}; AA = "2011 F814W"; W0 = H[AA][1]
x, y = map(float, W0.all_world2pix(RA, DEC, 0)); P0 = np.array(gauss(H[AA][0], *peak(H[AA][0], x - 1, y - .5, 1), 2.3)[:2]); P0 = np.array(P0, float)
with ThreadPoolExecutor(4) as p: SH = dict(zip(F, p.map(lambda k: stars(H[k][0], *map(float, H[k][1].all_world2pix(RA, DEC, 0)), 900, 2.2, 6), F)))
# --- Hubble: the fading, with the star shape of each image and the place carried from 2011
pj = {}; R["hubble_ab_mag"] = {}
for k in F:
    m0 = np.median(SH[k][SH[k][:, 2] > .3, 3]); e, _, _ = epsf(H[k][0], single(H[k][0], SH[k], m0 - .12, m0 + .12, .25)[:400], over=3); pj[k] = e; r = None if k == AA else register(SH[AA], W0, SH[k], H[k][1], *P0, 600); xy = P0 if k == AA else r["xy"]; v = []
    for rad, deg in ((2.5, 0), (3.5, 1), (5, 1)): i, j = int(round(xy[0])) - 9, int(round(xy[1])) - 9; f = e.fit(H[k][0][j:j + 19, i:i + 19], xy[0] - i, xy[1] - j, rad, deg=deg); v.append([H[k][2] - 2.5 * np.log10(f["f"] / .87), (f["x"] + i - xy[0]) * 39.62, (f["y"] + j - xy[1]) * 39.62])
    v = np.array(v); R["hubble_ab_mag"][k] = dict(ab=round(float(v[:, 0].mean()), 2), spread=round(float(np.ptp(v[:, 0])), 2), moved_from_2011_mas=np.round(v[:, 1:].mean(0), 1).tolist())
# --- Webb: tie every exposure to the 2011 image
J, REG, JAC, PSF, ROW = {}, {}, {}, {}, []
for f in JF:
    h = fits.open(loc(f)); s = h["SCI"].header; J[os.path.basename(f)[10:31]] = (h["SCI"].data.astype(float), WCS(s), h["ERR"].data, h["DQ"].data & 1, float(s["PIXAR_SR"]) * 1e15, s["DATE-BEG"] if "DATE-BEG" in s else h[0].header["DATE-BEG"])
def tie(n):
    d, w, e, q, nj, _ = J[n]; dd = np.where(np.isfinite(d) & (q == 0), d, 0.); S = stars(dd, *map(float, w.all_world2pix(RA, DEC, 0)), 700, 1.7, 12, sat=400); return n, S, register(SH[AA], W0, S, w, *P0, 500, terms=6)
with ThreadPoolExecutor(4) as p: T = list(p.map(tie, J))
SJ = {n: s for n, s, _ in T}; REG = {n: r for n, _, r in T}
for n in J: w = J[n][1]; g = lambda p: np.array(w.all_world2pix(*W0.all_pix2world(p[0], p[1], 0), 0), float); a = g(P0); JAC[n] = np.array([g(P0 + [25, 0]) - a, g(P0 + [0, 25]) - a]).T / 25
R["tie"] = dict(stars=[REG[n]["n"] for n in J], star_scatter_mas=round(float(np.mean([REG[n]["rms"] for n in J]) * 31), 1), error_mas=round(float(np.mean([REG[n]["err"] for n in J]) * 31), 1))
for det in ("nrcb1", "nrcb3"):
    n = [u for u in J if det in u][0]; d, _, _, q, _, _ = J[n]; dd = np.where(np.isfinite(d) & (q == 0), d, np.nan); S = SJ[n]; br = S[:, 2] > np.median(S[:, 2]); m0 = np.median(S[br, 3]); D = cKDTree(S[:, :2]).query(S[:, :2], k=2)[0][:, 1]; c = S[(D > 7) & br & (abs(S[:, 3] - m0) < .12)]; c = c[[bool(15 < a < 2030 and 15 < b < 2030 and np.isfinite(dd[int(b) - 9:int(b) + 10, int(a) - 9:int(a) + 10]).all()) for a, b in c[:, :2]]]; PSF[det], _, u = epsf(dd, c, over=3); R.setdefault("psf_stars", {})[det] = int(u.sum())
EEW = .87                                                       # share of F150W light inside 0.19 arcsec
def stamp(n, x, y, h=8):
    d, _, e, q, _, _ = J[n]; i, j = int(round(x)) - h, int(round(y)) - h
    if i < 4 or j < 4 or i + 2 * h + 1 > 2044 or j + 2 * h + 1 > 2044: return None
    s = np.s_[j:j + 2 * h + 1, i:i + 2 * h + 1]; c, er = d[s], e[s]; return np.nan_to_num(c), np.where((q[s] == 0) & np.isfinite(c) & np.isfinite(er) & (er > 0), er, np.inf), i, j
def joint(dp, rad=3, deg=1, which=None):
    """One brightness (nJy) for all exposures at the place dp (2011 pixels from the supernova), own background in each."""
    a = b = 0.
    for n in which or J:
        x, y = REG[n]["xy"] + JAC[n] @ np.asarray(dp, float); s = stamp(n, x, y)
        if s is None: continue
        c, er, i, j = s; yy, xx = np.mgrid[0:17, 0:17]; X, Y = xx + i - x, yy + j - y; m = (np.hypot(X, Y) <= rad) & np.isfinite(er)
        if m.sum() < 8: continue
        X, Y, W = X[m], Y[m], 1 / er[m]; P = PSF[n[-5:]](X, Y) * W; B = np.array([X ** u * Y ** v for u in range(deg + 1) for v in range(deg + 1 - u)]).T * W[:, None]; Q, _ = np.linalg.qr(B); P = P - Q @ (Q.T @ P); nj = J[n][4]; a += (P * c[m] * W).sum() / nj; b += (P * P).sum() / nj ** 2
    return (a / b / EEW, b ** -.5 / EEW) if b > 0 else (np.nan, np.nan)
def best(dp, reach, step):
    g = np.arange(-reach, reach + 1, step); o = (-9, (0, 0), 0.)
    for a in g:
        for b in g:
            if a * a + b * b <= reach ** 2 + 1: f, e = joint(np.asarray(dp) + np.array([a, b]) / 39.62); o = max(o, (f / e, (a, b), f))
    return o
at = joint((0, 0)); R["webb_at_supernova_place_nJy"] = dict(flux=round(at[0]), formal_error=round(at[1]), other_fits=[round(joint((0, 0), *v)[0]) for v in ((2.5, 0), (4, 1), (4, 2))], by_exposure={n: [round(v) for v in joint((0, 0), which=[n])] for n in J}, by_detector={d: [round(v) for v in joint((0, 0), which=[n for n in J if d in n])] for d in ("nrcb1", "nrcb3")})
b = best((0, 0), 24, 2); R["webb_best_place"] = dict(west_mas=float(b[1][0]), north_mas=float(b[1][1]), flux_nJy=round(b[2]), by_detector={d: None for d in ()})
# --- control places, 0.25 to 3.2 arcsec away
rng = np.random.default_rng(7); C = []
while len(C) < 1000:
    r, t = rng.uniform(.25 ** 2, 3.2 ** 2) ** .5, rng.uniform(0, 2 * np.pi); dp = np.array([np.cos(t), np.sin(t)]) * r / .03962
    if all(stamp(n, *(REG[n]["xy"] + JAC[n] @ dp)) is not None for n in J): C.append(dp)
C = np.array(C); fc = np.array([joint(c)[0] for c in C]); mad = float(1.4826 * np.median(abs(fc - np.median(fc)))); R["control_places"] = dict(n=len(C), median_nJy=round(float(np.median(fc)), 1), scatter_nJy=round(mad, 1), source_over_scatter=round(float((at[0] - np.median(fc)) / mad), 1), as_bright_or_brighter_percent=round(100 * float((fc >= at[0]).mean()), 1))
near = [best(C[i], 12, 6) for i in rng.choice(1000, 400, False)]; R["control_places"]["as_bright_within_12_mas_percent"] = round(100 * float(np.mean([v[2] >= b[2] for v in near])), 1)
# --- planted sources: how well is the place recovered?
yy, xx = np.mgrid[0:17, 0:17]; rec = []
for dp in C[abs(fc - np.median(fc)) < 46][:60]:
    keep = []
    for n in J:
        x, y = REG[n]["xy"] + JAC[n] @ dp; i, j = int(round(x)) - 8, int(round(y)) - 8; d = J[n][0]; keep.append((d, i, j, d[j:j + 17, i:i + 17].copy())); d[j:j + 17, i:i + 17] += PSF[n[-5:]]((xx + i - x).ravel(), (yy + j - y).ravel()).reshape(17, 17) * b[2] * EEW / J[n][4]
    rec.append(best(dp, 24, 4))
    for d, i, j, k in keep: d[j:j + 17, i:i + 17] = k
off = np.array([r[1] for r in rec], float); R["planted_sources"] = dict(n=len(rec), place_scatter_mas=np.round(off.std(0), 1).tolist(), share_found_as_far_off_percent=round(100 * float((np.hypot(*off.T) >= np.hypot(*b[1]) - .5).mean())), flux_mean_nJy=round(float(np.mean([r[2] for r in rec]))), flux_scatter_nJy=round(float(np.std([r[2] for r in rec]))))
del R["webb_best_place"]["by_detector"]; json.dump(R, open(f"{A.out}/results.json", "w"), indent=1); print(json.dumps(R))
bins = np.arange(-60, 241, 15); hc = np.histogram(fc, bins)[0]
with open(f"{A.out}/chart.csv", "w") as o:
    q = csv.writer(o, lineterminator="\n"); q.writerow(["exposure", "flux_nJy"]); q.writerows([[k + 1, v[0]] for k, v in enumerate(R["webb_at_supernova_place_nJy"]["by_exposure"].values())])
# --- figure
N, st = 81, .016; g = (np.arange(N) - N // 2) * st; stack, wt = np.zeros((N, N)), np.zeros((N, N)); gx, gy = np.meshgrid(g / .03962, g / .03962)
for n in J:
    c, q = J[n][0], J[n][3]; xy = REG[n]["xy"][:, None, None] + np.einsum("ij,jkl->ikl", JAC[n], np.array([gx, gy])); i, j = np.round(xy).astype(int); ok = (i > 3) & (j > 3) & (i < 2044) & (j < 2044); i, j = np.clip(i, 0, 2047), np.clip(j, 0, 2047); v = c[j, i] * J[n][4]; ok &= np.isfinite(v) & (q[j, i] == 0); stack[ok] += v[ok]; wt[ok] += 1
stack /= np.maximum(wt, 1); i, j = np.round(P0).astype(int); h = 16; c = H[AA][0][j - h:j + h + 1, i - h:i + h + 1]
plt.rcParams.update({"font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "axes.titlelocation": "left", "legend.frameon": False, "legend.fontsize": 7.5})
B, O, G = "#1f5fa8", "#c8501e", "#8a8a8a"; fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.7), layout="constrained", width_ratios=[1, 1, 1.5]); e = [(i - h - .5 - P0[0]) * .03962, (i + h + .5 - P0[0]) * .03962, (j - h - .5 - P0[1]) * .03962, (j + h + .5 - P0[1]) * .03962]
for a, im, ex, t in ((ax[0], c, e, "a  Hubble, May 2011, F814W"), (ax[1], stack, [g[0], g[-1], g[0], g[-1]], "b  Webb, Nov 2026, F150W")):
    a.imshow(im, origin="lower", extent=ex, cmap="gray_r", vmin=np.percentile(im, 3), vmax=np.percentile(im, 98.5)); a.set(xlim=(-.6, .6), ylim=(-.6, .6), xticks=[], yticks=[], title=t); a.plot([-.53, -.03], [-.53, -.53], color="k", lw=1.2); a.text(-.28, -.51, "0.5″", ha="center", va="bottom", fontsize=7, bbox=dict(fc="white", ec="none", pad=.6, alpha=.85))
    for z in ([[-.28, -.1], [0, 0]], [[.1, .28], [0, 0]], [[0, 0], [.1, .28]], [[0, 0], [-.28, -.1]]): a.plot(*z, color=O, lw=1)
a = ax[2]; a.spines[["top", "right"]].set_visible(False); a.hist(np.clip(fc, -60, 239), bins, color="#c9ced6", edgecolor="white", lw=.5); a.axvline(at[0], color=O, lw=1.5); a.text(at[0] + 5, hc.max() * .95, "the source", color="#9c3c12", fontsize=7.5); a.set(xlabel="Brightness at a fixed place (nJy)", ylabel="Control places (of 1,000)", title="c  The same measurement elsewhere")
fig.savefig(f"{A.out}/figure.png", dpi=220); plt.close(fig)
