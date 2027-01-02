"""Independent check of the Hubble source at the place of SN 2023rve.
Usage: python3 rve_audit.py --cache DIR --out DIR   (numpy, scipy, astropy, photutils, matplotlib; downloads 2.9 GB of public Hubble
images the first time, then about 1 minute)"""
import argparse, csv, json, os, urllib.request, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from snlib import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ap = argparse.ArgumentParser(); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); A = ap.parse_args(); os.makedirs(A.cache, exist_ok=True); os.makedirs(A.out, exist_ok=True)
F = {"2024": "if8c/hst_17506_35/hst_17506_35_wfc3_uvis_f555w_if8c35_drc", "2019": "jdxk/hst_15645_38/hst_15645_38_acs_wfc_f814w_jdxk38_drc", "2004": "j8mx/hst_9788_03/hst_9788_03_acs_wfc_f814w_j8mx03_drc", "2020": "idxr/hst_15654_58/hst_15654_58_wfc3_uvis_f555w_idxr58_drc"}
F |= {f"2019{x}": f"jdxk/hst_15645_38/hst_15645_38_acs_wfc_f814w_jdxk38{x}_drc" for x in ("f5", "f8", "fc", "fh")} | {f"2024{x}": f"if8c/hst_17506_35/hst_17506_35_wfc3_uvis_f555w_if8c35{x}_drc" for x in ("in", "ir")}
def need(k):
    o = f"{A.cache}/{os.path.basename(F[k])}.fits"
    if not os.path.exists(o): urllib.request.urlretrieve("https://stpubdata.s3.amazonaws.com/hst/public/" + F[k] + ".fits", o)
with ThreadPoolExecutor(4) as p: list(p.map(need, F))
H = {k: image(f"{A.cache}/{os.path.basename(v)}.fits") for k, v in F.items()}; PIX = {k: 50. if "acs" in v else 39.6 for k, v in F.items()}; R = {}
D24, W24 = H["2024"][:2]; x, y = map(float, W24.all_world2pix(41.575575, -30.2395, 0)); sn = np.array(gauss(D24, *peak(D24, x, y, 2), 2.4)[:2]); s24 = stars(D24, *sn, 1500, 2.4, 8)
# is the supernova's own place stable between its two single exposures?
for k in ("2024in", "2024ir"):
    d, w = H[k][:2]; near = s24[(np.hypot(*(s24[:, :2] - sn).T) < 900) & (s24[:, 2] > .5)]; q = np.array(w.all_world2pix(*W24.all_pix2world(near[:, 0], near[:, 1], 0), 0)).T; o = np.array([(g[0] - a, g[1] - b) if (g := gauss(d, a, b, 2.3)) is not None else (np.nan, np.nan) for a, b in q]); m = np.nanmedian(o, 0); a = np.array(w.all_world2pix(*W24.all_pix2world(*sn, 0), 0), float); g = gauss(d, *a, 2.3); R.setdefault("supernova_place_in_single_exposures_mas", {})[k[4:]] = np.round((np.array(g[:2]) - a - m) * 39.6, 1).tolist()
S, REG, PSF = {}, {}, {}
for k in ("2019", "2004", "2020"):
    d, w = H[k][:2]; a = [float(v) for v in w.all_world2pix(*W24.all_pix2world(*sn, 0), 0)]; S[k] = stars(d, *a, 1300, 2.3, 6); REG[k] = {(r, t): register(s24, W24, S[k], w, *sn, r, terms=t) for r in (300, 600, 1000) for t in (3, 6)}
cross = lambda a, b: np.array(H[b][1].all_world2pix(*H[a][1].all_pix2world(S[a][:, 0], S[a][:, 1], 0), 0)).T
for k, (lo, hi, pmin, ref) in {"2019": (.62, .85, 1., None), "2004": (.5, .9, 1., cross("2019", "2004")), "2020": (.55, .95, .6, None)}.items():
    c = single(H[k][0], S[k], lo, hi, pmin, ref); PSF[k], _, u = epsf(H[k][0], c, over=3 if len(c) > 60 else 2); R.setdefault("psf_stars", {})[k] = int(u.sum())
EE = {"2019": .88, "2004": .88, "2020": .87}                 # share of light inside 0.3 arcsec (ACS) and 0.24 arcsec (WFC3), from the instrument tables
ab = lambda k, f: float(H[k][2] - 2.5 * np.log10(f / EE[k[:4]])); ROWS = []
def model(k, xy, start, rad, deg, psf=None, nsig=4):
    d, _, _, t, n = H[k]; i, j = int(round(xy[0])) - 14, int(round(xy[1])) - 14; c = d[j:j + 29, i:i + 29]; e = np.sqrt(np.clip(c, .01, None) / t + 16. * n / t ** 2)
    r = deblend(c, psf or PSF[k], np.array([start]) - [i, j], rad, xy - np.array([i, j]), deg=deg, noise=e, nsig=nsig); r["p"] += [i, j]; r["q"] = int(np.hypot(*(r["p"] - start).T).argmin()); r["cut"], r["org"] = c, (i, j); return r
for k in ("2019", "2004"):
    xy = REG[k][600, 3]["xy"]; src = np.array(gauss(H[k][0], *xy, 2.3)[:2]); v = []
    for rad in (5, 7):
        for deg in (0, 1, 2): r = model(k, xy, src, rad, deg); q = r["q"]; v.append([*((r["p"][q] - xy) * 50), ab(k, r["f"][q]), r["f"][q] / r["ef"][q]]); near = np.sort(np.hypot(*(r["p"] - r["p"][q]).T))[1] * .05
    v = np.array(v); reg = np.array([m["xy"] for m in REG[k].values() if m["n"] >= 30]); m600 = REG[k][600, 3]
    R[k] = dict(stars_used=m600["n"], star_scatter_mas=np.round(m600["rms"] * 50, 1).tolist(), tie_error_mas=np.round(m600["err"] * 50, 1).tolist(), tie_spread_mas=np.round(reg.std(0) * 50, 1).tolist(), source_minus_supernova_mas=np.round(v[:, :2].mean(0), 1).tolist(), range_mas=[np.round(v[:, :2].min(0), 1).tolist(), np.round(v[:, :2].max(0), 1).tolist()], ab_mag=[round(float(v[:, 2].mean()), 2), round(float(v[:, 2].min()), 2), round(float(v[:, 2].max()), 2)], nearest_neighbour_arcsec=round(float(near), 2))
# single 2019 exposures, tied to the stack by stars
xy = REG["2019"][600, 3]["xy"]; src = np.array(gauss(H["2019"][0], *xy, 2.3)[:2]); w19 = H["2019"][1]; b = S["2019"][(np.hypot(*(S["2019"][:, :2] - xy).T) < 700) & (S["2019"][:, 2] > 1) & (S["2019"][:, 3] < .95)]; one = []
def light(k, pts, psf):
    o = []
    for a, c in pts: i, j = int(round(a)) - 7, int(round(c)) - 7; f = psf.fit(H[k][0][j:j + 15, i:i + 15], a - i, c - j, 2.5); o.append((f["x"] + i, f["y"] + j, H[k][2] - 2.5 * np.log10(max(f["f"], 1e-9) / .88)))
    return np.array(o)
m0 = light("2019", b[:, :2], PSF["2019"])
for x in ("f5", "f8", "fc", "fh"):
    k = "2019" + x; w = H[k][1]; q = np.array(w.all_world2pix(*w19.all_pix2world(b[:, 0], b[:, 1], 0), 0)).T; m = light(k, q, PSF["2019"]); o = m[:, :2] - q; g = np.hypot(*o.T) < 1; of = np.median(o[g], 0); to = lambda v: np.array(w.all_world2pix(*w19.all_pix2world(*v, 0), 0), float) + of
    r = model(k, to(src), to(src), 5, 1, PSF["2019"], 5); one.append([*((r["p"][r["q"]] - to(xy)) * 50), ab("2019", r["f"][r["q"]] * 10 ** (-.4 * (H[k][2] - H["2019"][2]))) - np.median((m - m0)[g, 2])])
one = np.array(one); R["2019_single_exposures"] = dict(source_minus_supernova_mas=np.round(one[:, :2], 1).tolist(), mean_mas=np.round(one[:, :2].mean(0), 1).tolist(), error_of_mean_mas=np.round(one[:, :2].std(0, ddof=1) / 2, 1).tolist(), ab_mag=np.round(one[:, 2], 2).tolist())
# 2004 against 2019 for ordinary stars
m19 = light("2019", S["2019"][:, :2], PSF["2019"]); q = np.array(H["2004"][1].all_world2pix(*w19.all_pix2world(m19[:, 0], m19[:, 1], 0), 0)).T + REG["2004"][600, 3]["xy"] - np.array(H["2004"][1].all_world2pix(*w19.all_pix2world(*xy, 0), 0)); m04 = light("2004", q, PSF["2004"]); g = (np.hypot(*(m04[:, :2] - q).T) < 1) & (S["2019"][:, 3] < 1) & (m19[:, 2] > 23.6) & (m19[:, 2] < 24.5); dm = (m04 - m19)[g, 2]; d0 = R["2004"]["ab_mag"][0] - R["2019"]["ab_mag"][0]
R["brightness_2004_minus_2019"] = dict(source=round(d0, 2), stars=int(g.sum()), stars_median=round(float(np.median(dm)), 2), stars_scatter=round(float(1.4826 * np.median(abs(dm - np.median(dm)))), 2), share_of_stars_that_change_as_much=round(float((abs(dm - np.median(dm)) >= abs(d0 - np.median(dm))).mean()), 2))
# the 2020 F555W image, place free within one pixel
xy20 = REG["2020"][600, 3]["xy"]; v = []
for rad, deg in ((5, 1), (7, 1), (7, 2)): r = model("2020", xy20, xy20 + np.array(R["2019"]["source_minus_supernova_mas"]) / 39.6, rad, deg); v.append([ab("2020", r["f"][r["q"]]), r["f"][r["q"]] / r["ef"][r["q"]]])
v = np.array(v); R["F555W_2020"] = dict(ab_mag=np.round(v[:, 0], 2).tolist(), formal_sigma=np.round(v[:, 1], 1).tolist())
# chance: sources as bright as 24.5 mag near the site, a loose list that also takes blends, plus the close neighbours found by the model
r7 = model("2019", xy, src, 7, 1); nb = [(float(np.hypot(*(a - r7["p"][r7["q"]])) * .05), ab("2019", f)) for n, (a, f) in enumerate(zip(r7["p"], r7["f"])) if n != r7["q"] and f > 0]; R["neighbours_arcsec_mag"] = [[round(a, 2), round(m, 2)] for a, m in sorted(nb)]
L = light("2019", loose(H["2019"][0], xy, 420, 1.9, 2), PSF["2019"]); L = L[L[:, 2] < 24.5]; rr = np.hypot(*(L[:, :2] - xy).T) * .05; C = {}
for r0 in (2, 5, 20): n = int(((rr < r0) & (rr > .05)).sum()) + sum(a < r0 and m < 24.5 for a, m in nb if a > rr[rr > .05].min() * 0 and not ((abs(rr - a) < .05).any())); C[f"{r0} arcsec"] = dict(sources=n, chance_within_10_mas_percent=round(100 * n * (.01 / r0) ** 2, 3), chance_within_34_mas_percent=round(100 * n * (.034 / r0) ** 2, 3))
n = sum(m < 24.6 and a < .35 for a, m in nb); C["0.35 arcsec, the clump itself, to 24.6 mag"] = dict(sources=n, chance_within_10_mas_percent=round(100 * n * (.01 / .35) ** 2, 2), chance_within_34_mas_percent=round(100 * n * (.034 / .35) ** 2, 2)); R["chance"] = C
json.dump(R, open(f"{A.out}/results.json", "w"), indent=1); print(json.dumps(R, indent=1))
with open(f"{A.out}/chart.csv", "w") as o:
    q = csv.writer(o, lineterminator="\n"); q.writerow(["east_mas", "stack_2019", "single_2019", "stack_2004"]); q.writerow([-R["2019"]["source_minus_supernova_mas"][0], R["2019"]["source_minus_supernova_mas"][1], "", ""]); q.writerow([-R["2004"]["source_minus_supernova_mas"][0], "", "", R["2004"]["source_minus_supernova_mas"][1]])
    for a, b_, _ in one: q.writerow([round(-a, 1), "", round(b_, 1), ""])
plt.rcParams.update({"font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "axes.titlelocation": "left", "legend.frameon": False, "legend.fontsize": 7.5})
B, O, G = "#1f5fa8", "#c8501e", "#6b6b6b"; fig, ax = plt.subplots(1, 4, figsize=(7.2, 2.45), layout="constrained", width_ratios=[1, 1, 1, 1.35])
for a, (k, p_, t) in zip(ax, (("2004", REG["2004"][600, 3]["xy"], "a  June 2004, F814W"), ("2019", xy, "b  May 2019, F814W"), ("2024", sn, "c  June 2024, F555W"))):
    s = PIX[k] / 1e3; n = int(.75 / s) + 1; i, j = int(round(p_[0])), int(round(p_[1])); c = H[k][0][j - n:j + n + 1, i - n:i + n + 1]; e = [(i - n - .5 - p_[0]) * s, (i + n + .5 - p_[0]) * s, (j - n - .5 - p_[1]) * s, (j + n + .5 - p_[1]) * s]; a.imshow(c, origin="lower", extent=e, cmap="gray_r", vmin=np.percentile(c, 3), vmax=np.percentile(c, 99 if k != "2024" else 98.5)); a.set(xlim=(-.7, .7), ylim=(-.7, .7), title=t, xticks=[], yticks=[])
    for z in ([[-.32, -.1], [0, 0]], [[.1, .32], [0, 0]], [[0, 0], [.1, .32]], [[0, 0], [-.32, -.1]]): a.plot(*z, color=O, lw=1)
    a.plot([-.6, -.1], [-.6, -.6], color="k", lw=1.2); a.text(-.35, -.58, "0.5″", ha="center", va="bottom", fontsize=7, bbox=dict(fc="white", ec="none", pad=.6, alpha=.85))
a = ax[3]; t_ = np.linspace(0, 2 * np.pi, 100); a.plot(14 * np.cos(t_), 14 * np.sin(t_), color=G, lw=.8, ls="--"); a.text(0, 15, "finding's scale, 14 mas", ha="center", fontsize=7, color=G)
a.plot(-one[:, 0], one[:, 1], "o", ms=4, mfc="none", color=B, label="2019, single exposures"); a.plot(-R["2019"]["source_minus_supernova_mas"][0], R["2019"]["source_minus_supernova_mas"][1], "o", ms=6, color=B, label="2019, all four"); a.plot(-R["2004"]["source_minus_supernova_mas"][0], R["2004"]["source_minus_supernova_mas"][1], "s", ms=5, color=O, label="2004"); a.plot(0, 0, "+", ms=12, color="k", mew=1.2, label="Supernova, 2024"); a.set(xlim=(22, -22), ylim=(-20, 22), aspect="equal", xlabel="East (mas)", ylabel="North (mas)", title="d  Source's place"); fig.legend(loc="outside lower center", ncols=4, handletextpad=.3)
fig.savefig(f"{A.out}/figure.png", dpi=220); plt.close(fig)
