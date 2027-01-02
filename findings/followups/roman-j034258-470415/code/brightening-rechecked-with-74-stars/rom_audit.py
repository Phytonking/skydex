"""Independent check of the brightening of Roman J034258.44-470415.4 in the public Roman mosaics of program 1089.
Usage: python3 rom_audit.py --cache DIR --out DIR   (numpy, scipy, astropy, photutils, asdf, lz4, matplotlib; reads 27 files of 0.5 GB each
from the public bucket and keeps a cutout of each, about 5 minutes the first time, then 20 s)
Measures the candidate and 74 field stars in the same circles (radius 2, 3.5 and 6 pixels of 0.055 arcsec) in every mosaic."""
import argparse, csv, json, os, glob, re, urllib.request, urllib.parse, warnings, numpy as np
from concurrent.futures import ThreadPoolExecutor
from astropy.wcs import WCS
from astropy.stats import sigma_clipped_stats
from photutils.detection import DAOStarFinder
from photutils.aperture import CircularAperture, aperture_photometry
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
warnings.filterwarnings("ignore"); ap = argparse.ArgumentParser(); ap.add_argument("--cache", default="cache"); ap.add_argument("--out", default="out"); A = ap.parse_args(); os.makedirs(A.cache, exist_ok=True); os.makedirs(A.out, exist_ok=True)
RA, DEC, S3, CELL = 55.743494, -47.070943, "https://stpubdata.s3.amazonaws.com/", "056m46x55y32"
def fetch(key):
    import asdf
    o = f"{A.cache}/" + os.path.basename(key).replace("_coadd.asdf", ".npz")
    if os.path.exists(o): return
    fn = o + ".asdf"; urllib.request.urlretrieve(S3 + key, fn)
    with asdf.open(fn) as f:
        r = f["roman"]; m = r["meta"]; c, w = m["coadd_info"], m["wcsinfo"]; s = np.s_[0:2600, 0:2800]
        np.savez(o, data=np.array(r["data"][s]), err=np.array(r["err"][s]), weight=np.array(r["weight"][s]), ctx=np.array(r["context"])[(slice(None),) + s], meta=json.dumps(dict(t0=str(c["time_first"]), t1=str(c["time_last"]), exp=c["exposure_time"], ra_ref=w["ra_ref"], dec_ref=w["dec_ref"], x_ref=w["x_ref"], y_ref=w["y_ref"], ps=w["pixel_scale_ref"])))
    os.remove(fn)
if len(glob.glob(f"{A.cache}/r01089*{CELL}*.npz")) < 27:
    keys, tok = [], None
    while True:
        x = urllib.request.urlopen(S3 + "?list-type=2&prefix=roman/public/1089/L3/" + ("&continuation-token=" + urllib.parse.quote(tok) if tok else ""), timeout=60).read().decode(); keys += re.findall(r"<Key>([^<]+" + CELL + r"_f\d+_coadd\.asdf)</Key>", x); m = re.search(r"<NextContinuationToken>([^<]+)", x)
        if not m: break
        tok = m.group(1)
    with ThreadPoolExecutor(3) as p: list(p.map(fetch, keys))
def wcs(m): w = WCS(naxis=2); w.wcs.ctype = "RA---TAN", "DEC--TAN"; w.wcs.crval = m["ra_ref"], m["dec_ref"]; w.wcs.crpix = m["x_ref"] + 1, m["y_ref"] + 1; w.wcs.cdelt = -m["ps"], m["ps"]; return w
FILES = sorted(glob.glob(f"{A.cache}/r01089*{CELL}*.npz")); ref = [f for f in FILES if "v05033001001001" in f][0]; z = np.load(ref); d = np.nan_to_num(z["data"]).astype(float); w = wcs(json.loads(str(z["meta"]))); xt, yt = w.all_world2pix(RA, DEC, 0)
_, med, sd = sigma_clipped_stats(d[d != 0][::37], sigma=3); tb = DAOStarFinder(threshold=25 * sd, fwhm=3.2, sharplo=.2, sharphi=1, roundlo=-.5, roundhi=.5)(d - med); c = "x_centroid" if "x_centroid" in tb.colnames else "xcentroid"; x, y = np.array(tb[c]), np.array(tb[c.replace("x", "y", 1)]); k = np.hypot(x - xt, y - yt) > 10
SKY = np.vstack([[RA, DEC], np.array(w.all_pix2world(x[k], y[k], 0)).T])
def measure(f):
    z = np.load(f); m = json.loads(str(z["meta"])); d = z["data"].astype(float); er = z["err"]; ctx = z["ctx"]; bad = ~np.isfinite(d) | (d == 0); d = np.where(bad, 0, d); nj = (m["ps"] * 3600 / 206265) ** 2 * 1e15; h = 26; yy, xx = np.mgrid[-h:h + 1, -h:h + 1]; out = []
    for a, b in zip(*wcs(m).all_world2pix(SKY[:, 0], SKY[:, 1], 0)):
        i, j = int(round(a)), int(round(b)); row = [np.nan] * 5; s = np.s_[j - h:j + h + 1, i - h:i + h + 1]
        if h <= i < d.shape[1] - h and h <= j < d.shape[0] - h:
            r = np.hypot(xx + i - a, yy + j - b); q = d[s][(r > 14) & (r < 24) & ~bad[s]]
            if not bad[s][r < 8].any() and len(q) > 300:
                bg = sigma_clipped_stats(q, sigma=2.5)[1]; row = [float(aperture_photometry(d[s] - bg, CircularAperture((a - i + h, b - j + h), R), method="subpixel", subpixels=10)["aperture_sum"][0]) * nj for R in (2, 3.5, 6)] + [float(np.sqrt((er[s][r <= 3.5] ** 2).sum())) * nj, sum(bin(int(v)).count("1") for v in ctx[:, j, i])]
        out.append(row)
    n = os.path.basename(f).split("_"); return (n[2][:6], n[4][:4]), dict(t0=m["t0"], exp=m["exp"], a=np.array(out, float))
M = dict(map(measure, FILES)); BANDS = ["f062", "f087", "f106", "f129", "f158", "f184", "f213"]; WL = [.620, .869, 1.060, 1.293, 1.577, 1.842, 2.125]; RAW = [-.274, -.540, -.390, -.356, -.470, -.295, -.260]; COR = [-.231, None, None, -.281, -.255, -.198, -.149]
mag = lambda r: -2.5 * np.log10(r); mad = lambda v: 1.4826 * np.median(abs(v - np.median(v))); R = dict(field_stars=len(SKY) - 1, bands={}, f158={})
def change(a, b, ap=1):
    """b relative to a, in magnitudes: candidate as measured, field stars, and candidate minus stars with its error."""
    g = np.isfinite(a[:, 1]) & np.isfinite(b[:, 1]) & (a[:, 1] > 150) & (b[:, 1] > 400); g[0] = False; r = mag(b[:, ap] / a[:, ap]); m = np.median(r[g]); f = g & (b[:, 1] < 4000); return r[0], m, r[0] - m, float(np.hypot(mad(r[f]), 1.0857 * np.hypot(a[0, 3] / a[0, 1], b[0, 3] / b[0, 1]))), int(g.sum())
chart = []
for b, wl, raw, cor in zip(BANDS, WL, RAW, COR):
    E = [M[v, b]["a"] for v in ("v03032", "v03033", "v05033")]; c13, c23, c12 = change(E[0], E[2]), change(E[1], E[2]), change(E[0], E[1]); w1, w2 = c13[3] ** -2, c23[3] ** -2; m = (c13[2] * w1 + c23[2] * w2) / (w1 + w2); late = 1.0857 * E[2][0, 3] / E[2][0, 1]; e = float(np.sqrt(1 / (w1 + w2) + late ** 2 / 2))
    R["bands"][b] = dict(as_measured=round(c13[0], 3), stars_first_visit=round(c13[1], 3), stars_second_visit=round(c23[1], 3), corrected_from_first=[round(c13[2], 3), round(c13[3], 3)], corrected_from_second=[round(c23[2], 3), round(c23[3], 3)], corrected=[round(float(m), 3), round(e, 3)], same_day=[round(c12[2], 3), round(c12[3], 3)], stars=c13[4], other_circles={"2 px": round(change(E[0], E[2], 0)[2], 3), "6 px": round(change(E[0], E[2], 2)[2], 3)}, finding_raw=raw, finding_corrected=cor)
    chart.append([wl, round(-raw, 3), round(-float(m), 3), round(-c12[2], 3)])
v = np.array([R["bands"][b]["corrected"] for b in BANDS]); W = v[:, 1] ** -2; R["all_bands"] = dict(mean=round(float((v[:, 0] * W).sum() / W.sum()), 3), error=round(float(W.sum() ** -.5), 3)); sd_ = np.array([R["bands"][b]["same_day"] for b in BANDS]); W = sd_[:, 1] ** -2; R["same_day_all_bands"] = dict(mean=round(float((sd_[:, 0] * W).sum() / W.sum()), 3), error=round(float(W.sum() ** -.5), 3))
last = M["v05033", "f158"]["a"]; L = []
for (v_, b), m in sorted(M.items(), key=lambda q: q[1]["t0"]):
    if b == "f158": g = [-change(m["a"], last, ap)[1] if v_ != "v05033" else 0. for ap in range(3)]; c = change(m["a"], last) if v_ != "v05033" else (0, 0, 0, 1.0857 * m["a"][0, 3] / m["a"][0, 1], 0); R["f158"][m["t0"][:16]] = dict(visit=v_, exposures=int(m["a"][0, 4]), stars_fainter_by={"2 px": round(g[0], 3), "3.5 px": round(g[1], 3), "6 px": round(g[2], 3)}, candidate_fainter_by_corrected=round(c[2] * -1, 3) + 0., error=round(float(np.hypot(1.0857 * m["a"][0, 3] / m["a"][0, 1], .025)), 3)); L.append((m["t0"], g, -c[2], R["f158"][m["t0"][:16]]["error"], -c[0]))
json.dump(R, open(f"{A.out}/results.json", "w"), indent=1, default=float); print(json.dumps(R, indent=1, default=float))
with open(f"{A.out}/chart.csv", "w") as o: q = csv.writer(o, lineterminator="\n"); q.writerow(["micron", "finding_raw", "checked", "same_day"]); q.writerows(chart)
plt.rcParams.update({"font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "legend.frameon": False, "legend.fontsize": 7.5})
BL, OR, GY = "#1f5fa8", "#c8501e", "#6b6b6b"; fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.3), layout="constrained"); leg = dict(loc="upper center", bbox_to_anchor=(.5, -.2), ncols=2, handletextpad=.4, columnspacing=1)
h = [int(l[0][8:10]) * 24 - 120 + int(l[0][11:13]) + int(l[0][14:16]) / 60 for l in L]; e = [i for i, l in enumerate(L) if l[0][5:10] == "11-05"]; n6 = len(e)
for ap, (nm, mk) in enumerate((("2 pixels", "^"), ("3.5 pixels", "o"), ("6 pixels", "s"))): ax[0].plot([h[i] for i in e], [L[i][1][ap] for i in e], mk + "-", ms=4, lw=.9, color=[GY, BL, OR][ap], label=f"Circle of {nm}")
ax[0].axhline(0, color="k", lw=.6); ax[0].set(ylim=(-.02, .24), xlabel="Hour of 5 November 2026 (UTC)", ylabel="Field stars fainter than on\n16 November, F158 (mag)", title="a  The first images of the day read low"); ax[0].legend(**{**leg, "ncols": 3, "columnspacing": .8})
ax[1].axhline(0, color="k", lw=.6); ax[1].plot(WL, [-r for r in RAW], "s", ms=4.5, mfc="none", color=OR, label="The finding, as measured"); ax[1].plot([a + .025 for a, c in zip(WL, COR) if c], [-c for c in COR if c], "x", ms=4.5, color=OR, label="The finding, corrected (5 filters)"); ax[1].errorbar(WL, -v[:, 0], v[:, 1], fmt="o", ms=4, lw=1, color=BL, label="This check, corrected by field stars"); ax[1].errorbar(np.array(WL) + .025, -sd_[:, 0], sd_[:, 1], fmt="^", ms=3.5, lw=.8, color=GY, label="Control: two visits on 5 November")
ax[1].set(ylim=(-.25, .62), xlabel="Wavelength (micrometres)", ylabel="Brightening (mag)", title="b  It brightened, by about 0.19 mag"); ax[1].legend(**{**leg, "ncols": 1, "labelspacing": .25}); fig.savefig(f"{A.out}/figure.png", dpi=220); plt.close(fig)
