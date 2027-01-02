#!/usr/bin/env python3
"""Roman J175038.35-301638.4: microlensing candidate toward the Galactic bulge.

Recomputes every quoted number from the CSV files next to this script. No network access.

    python3 -I analyze.py            writes measurements.json and chart_data.csv
    python3 -I analyze.py --verify   writes nothing; compares with those two files, the embedded chart
                                     arrays, and the numbers in the entry, exit code 0 if all agree

Needs Python 3.9+, numpy and scipy. Runs in about a minute.

Conventions: brightenings are in magnitudes, positive = brighter. "ref" is the state of 2026-10-07/08 (MJD 61320.8-61321.0).
Apertures are 2.0, 2.5 and 4.0 detector pixels (0.22, 0.275, 0.44 arcsec); the 2.5-pixel one is the main one.
"""
import csv
import json
import re
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, minimize

HERE = Path(__file__).resolve().parent
FID = "roman-bulge-j175038-301638-microlensing"
VID = "13657061001926"
REF = 61321.0
LAM = dict(F062=0.620, F087=0.869, F106=1.060, F129=1.293, F146=1.464, F158=1.577, F184=1.842, F213=2.125)
FLOOR = 0.010                      # mag, added to every direct epoch difference (flat field, PSF)
OUT = {}


def table(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out = {}
    for k in rows[0]:
        v = [r[k] for r in rows]
        try:
            out[k] = np.array([float(x) if x else np.nan for x in v]) if k != "sourceid" else np.array(v)
        except ValueError:
            out[k] = np.array(v)
    return out


def mad(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return float(1.4826 * np.median(abs(x - np.median(x))))


# ------------------------------------------------- 1. brightening measured directly against comparison stars
def direct():
    comp = table("comparison_stars.csv")
    res, points = {}, {}
    for level, name in (("L2", "roman_l2_photometry.csv"), ("L3", "roman_l3_photometry.csv")):
        ph = table(name)
        for f in LAM:
            m = np.where(ph["filter"] == f)[0]
            if not len(m):
                continue
            frames = list(ph["frame"][m])
            stars = sorted(set(comp["star"][comp["filter"] == f]))
            for ap in ("20", "25", "40"):
                c = np.full((len(frames), len(stars)), np.nan)
                sel = (comp["filter"] == f) & (comp["level"] == level)
                for fr, st, v in zip(comp["frame"][sel], comp["star"][sel], comp[f"f{ap}_njy"][sel]):
                    c[frames.index(fr), stars.index(st)] = -2.5 * np.log10(v) if v > 0 else np.nan
                zp = np.zeros(len(frames))
                for _ in range(50):
                    star = np.nanmedian(c - zp[:, None], 0)
                    zp = np.nanmedian(c - star, 1)
                r = c - zp[:, None] - star
                t = -2.5 * np.log10(ph[f"f{ap}_njy"][m]) - zp
                e = 1.0857 * ph[f"e{ap}_njy"][m] / ph[f"f{ap}_njy"][m]
                mjd = ph["mjd_mid"][m]
                ep = {lab: np.where((mjd > a) & (mjd < b))[0] for lab, a, b in
                      (("sep", 61312, 61314), ("ref", 61320, 61322), ("oct12", 61324, 61326), ("oct19", 61332, 61334))}
                ep = {k: v for k, v in ep.items() if len(v)}
                d = dict(n_stars=len(stars), frames={k: len(v) for k, v in ep.items()},
                         frame_rms={k: float(np.std(t[v], ddof=1)) for k, v in ep.items() if len(v) > 1},
                         frame_range={k: float(np.ptp(t[v])) for k, v in ep.items() if len(v) > 1})
                for k in ("sep", "oct19"):
                    if k in ep and "ref" in ep:
                        s = np.nanmean(r[ep["ref"]], 0) - np.nanmean(r[ep[k]], 0)
                        ph_e = np.hypot(*(np.sqrt((e[ep[q]]**2).sum()) / len(ep[q]) for q in ("ref", k)))
                        d[k] = dict(brightening=float(t[ep["ref"]].mean() - t[ep[k]].mean()), star_scatter=mad(s), photon=float(ph_e),
                                    error=float(np.sqrt(mad(s)**2 + ph_e**2 + FLOOR**2)))
                        if ap == "25" and level == "L2":
                            points[f, k] = (float(mjd[ep[k]].mean()), float(mjd[ep["ref"]].mean()), d[k]["brightening"], d[k]["error"])
                res.setdefault(level, {}).setdefault(f, {})[f"ap{ap}"] = d
    OUT["direct"] = res
    ph = table("roman_l2_photometry.csv")
    OUT["quality_flags_l2"] = dict(
        frames=len(ph["frame"]), frames_with_flag_in_2p5px=int((ph["n_dq_2p5px"] > 0).sum()),
        do_not_use=[a for a, q in zip(ph["frame"], ph["dq_or_2p5px"]) if int(q) & 1],
        jump=[a for a, q in zip(ph["frame"], ph["dq_or_2p5px"]) if int(q) & 4],
        warm=[a for a, q in zip(ph["frame"], ph["dq_or_2p5px"]) if int(q) & 4096],
        frames_f062_f184=int(np.isin(ph["filter"], ("F062", "F184")).sum()),
        flagged_f062_f184=int((np.isin(ph["filter"], ("F062", "F184")) & (ph["n_dq_2p5px"] > 0)).sum()))
    return points


# ------------------------------------------------- 2. single-epoch bands placed through the colours of neighbouring stars
LOC = [("F087_0930", "sep"), ("F146_0929", "sep"), ("F213_0930", "sep"), ("F106_1012", "oct12"), ("F129_1012", "oct12"), ("F158_1012", "oct12")]


def locus():
    s = table("locus_stars.csv")
    res, keep = {}, {}
    for refname, tags in (("ref", ("F213_1008", "F184_1007", "F062_1007")), ("oct19", ("F213_1019", "F184_1020", "F062_1019"))):
        for ap in ("20", "25", "40"):
            k, h, o = (s[f"m{ap}_{t}"] for t in tags)
            c1, c2 = o - h, h - k
            x = np.c_[np.ones(len(k)), c1 - c1[0], c2 - c2[0], h - h[0]]
            for tag, ep in LOC:
                y = s[f"m{ap}_{tag}"] - h
                use = np.isfinite(y) & np.isfinite(x).all(1) & (abs(c1 - c1[0]) < 0.6) & (abs(h - h[0]) < 1.5)
                use[0] = False
                w = use.copy()
                for _ in range(25):
                    p = np.linalg.lstsq(x[w], y[w], rcond=None)[0]
                    r = y - x @ p
                    w = use & (abs(r) < 3 * 1.4826 * np.median(abs(r[w])))
                res.setdefault(refname, {}).setdefault(f"ap{ap}", {})[tag] = dict(
                    brightening_vs_state=float(p[0] - y[0]), star_scatter=float(r[w].std()), n_stars=int(w.sum()))
                if refname == "ref" and ap == "25":
                    keep[tag] = np.where(w, r, np.nan)
    OUT["locus"] = res
    return keep


# ------------------------------------------------- 3. VIRAC2 (2010-2018) to Roman
XC = {"F213": ("Ks", "J", "Ks"), "F184": ("Ks", "J", "Ks"), "F158": ("H", "J", "Ks"), "F129": ("J", "J", "Ks"), "F106": ("Y", "Y", "J"), "F087": ("Z", "Z", "Y")}


def xcal():
    v = table("virac2_roman_xcal.csv")
    assert v["sourceid"][0] == VID
    res, rr = {}, {}
    for col in [c for c in v if c.startswith("m25_")]:
        f = col[4:8]
        b, c1, c2 = XC[f]
        y, x = v[col] - v[b], v[c1] - v[c2]
        x = x - x[0]
        g = np.isfinite(x) & np.isfinite(y) & (abs(v["Ks"] - v["Ks"][0]) < 0.5) & (abs(x) < 0.35)
        g[0] = False
        w = g.copy()
        for _ in range(25):
            p = np.polyfit(x[w], y[w], 1)
            r = y - np.polyval(p, x)
            w = g & (abs(r) < 3.5 * 1.4826 * np.median(abs(r[w])))
        res[col[4:]] = dict(virac_band=b, colour=f"{c1}-{c2}", constant_at_target_colour=float(p[1]), slope=float(p[0]), n_stars=int(w.sum()),
                            star_scatter=float(r[w].std()), constant_error=float(r[w].std() / np.sqrt(w.sum())),
                            predicted_2010_2018_ab=float(p[1] + v[b][0]), observed_ab=float(v[col][0]), above_baseline=float(p[1] + v[b][0] - v[col][0]))
        rr[col[4:]] = np.where(w, r, np.nan)
    loc = OUT["locus"]["ref"]["ap25"]
    up = {"F213_0930": OUT["direct"]["L2"]["F213"]["ap25"]["sep"]["brightening"], "F213_1008": 0.0, "F184_1007": 0.0,
          "F213_1019": OUT["direct"]["L2"]["F213"]["ap25"]["oct19"]["brightening"], "F184_1020": OUT["direct"]["L2"]["F184"]["ap25"]["oct19"]["brightening"]}
    up.update({t: loc[t]["brightening_vs_state"] for t in ("F087_0930", "F106_1012", "F129_1012", "F158_1012")})
    per = {t: res[t]["above_baseline"] - up[t] for t in res}
    band = {}
    for t, q in per.items():
        band.setdefault(t[:4], []).append(q)
    band = {f: float(np.mean(q)) for f, q in band.items()}
    five = [band[f] for f in ("F087", "F106", "F129", "F158", "F213")]
    # Direct F213 tie across the three direct F213 epochs avoids reusing any locus-derived offset inside chi2
    f213_direct = float(band["F213"])
    sig = float(res["F213_1008"]["star_scatter"])
    ref_flux = float(10**(0.4 * f213_direct))
    OUT["virac2_to_roman"] = dict(
        bands=res, ref_state_above_baseline_by_band=band,
        ref_state_above_baseline=f213_direct,
        ref_state_above_baseline_f213_ref_only=float(res["F213_1008"]["above_baseline"]),
        ref_state_above_baseline_five_band_check=float(np.mean(five)),
        band_to_band_sd=float(np.std(five, ddof=1)), adopted_error=sig,
        ref_flux_ratio=ref_flux, shared_baseline_flux_error=float(ref_flux * sig / 1.0857),
        note="Primary historical tie uses only the three direct F213 epochs vs VIRAC2 Ks so no locus-derived offset is reused in chi2; the five-band mean is retained as a consistency check. Error = star-to-star scatter in F213.")
    # rise from ref to 12 October from this calibration alone; the scatter shared by a star cancels in the difference
    ex = {}
    for t in ("F106_1012", "F129_1012", "F158_1012"):
        d = rr[t] - rr["F213_1008"]
        ex[t] = dict(brightening=res[t]["above_baseline"] - res["F213_1008"]["above_baseline"], star_scatter=float(np.nanstd(d)), n_stars=int(np.isfinite(d).sum()))
    a = np.array([rr[t] - rr["F213_1008"] for t in ex])
    full = np.isfinite(a).all(0)
    OUT["virac2_to_roman"]["ref_to_oct12"] = dict(bands=ex, mean=float(np.mean([q["brightening"] for q in ex.values()])),
                                                  error=float(a[:, full].mean(0).std()), n_stars=int(full.sum()))


# ------------------------------------------------- 4. light-curve models
def mag_pspl(u):
    return (u * u + 2) / (u * np.sqrt(u * u + 4))


LN = np.log
SH = {  # flux / baseline flux - 1
    "lens": lambda p, t: (mag_pspl(np.hypot(np.exp(p[1]), (t - REF - p[0]) / np.exp(p[2]))) - 1) * p[3],
    "exponential_rise": lambda p, t: np.exp(np.minimum(p[0] + (t - REF) / np.exp(p[1]), 50)),
    "gaussian_flare": lambda p, t: np.exp(p[1] - ((t - REF - p[0]) / np.exp(p[2]))**2 / 2)}


class Data:
    """Brightness changes relative to the ref state, with full empirical covariances, plus the direct F213 tie to 2010-2018."""

    def __init__(self, direct_points, resid, use_locus=True, use_base=True, collapse_oct12=False, oct12_shared_sys=0.0):
        t, tr, d, lab, parts = [], [], [], [], []
        for (f, k), q in direct_points.items():
            t.append(q[0]), tr.append(q[1]), d.append(q[2]), lab.append(f"{f} {k}")
        c = np.diag([q[3]**2 for q in direct_points.values()])
        i, j = lab.index("F213 sep"), lab.index("F213 oct19")
        c[i, j] = c[j, i] = min(c[i, i], c[j, j]) / 2          # both use the same F213 ref frames
        parts.append(c)
        if use_locus:
            l3 = table("roman_l3_photometry.csv")
            all_tags = [a for a, _ in LOC if not a.startswith("F213")]
            r_all = np.array([resid[a] for a in all_tags])
            ok = np.isfinite(r_all).all(0)
            # Full 5x5 empirical covariance across both dates (captures cross-date correlations up to ~0.57)
            cov5 = np.cov(r_all[:, ok]) + np.eye(len(all_tags)) * FLOOR**2
            oct_idx = [idx for idx, a in enumerate(all_tags) if a.endswith("_1012")]
            if oct12_shared_sys > 0:
                for p in oct_idx:
                    for q in oct_idx:
                        cov5[p, q] += oct12_shared_sys**2
            if not collapse_oct12:
                for a in all_tags:
                    m = (l3["filter"] == a[:4])
                    t.append(float(l3["mjd_mid"][m][0])), tr.append(61320.95)
                    d.append(OUT["locus"]["ref"]["ap25"][a]["brightening_vs_state"]), lab.append(a)
                parts.append(cov5)
            else:
                # Collapse the three MJD 61325 bands into a single combined October 12 datum while retaining full 3x3 covariance
                sep_tags = [a for a in all_tags if not a.endswith("_1012")]
                oct_tags = [a for a in all_tags if a.endswith("_1012")]
                for a in sep_tags:
                    m = (l3["filter"] == a[:4])
                    t.append(float(l3["mjd_mid"][m][0])), tr.append(61320.95)
                    d.append(OUT["locus"]["ref"]["ap25"][a]["brightening_vs_state"]), lab.append(a)
                oct_mjds = [float(l3["mjd_mid"][l3["filter"] == a[:4]][0]) for a in oct_tags]
                oct_vals = [OUT["locus"]["ref"]["ap25"][a]["brightening_vs_state"] for a in oct_tags]
                t.append(float(np.mean(oct_mjds))), tr.append(61320.95)
                d.append(float(np.mean(oct_vals))), lab.append("OCT12_COMBINED")
                # Linear projection matrix A (3 x 5) mapping [F087, F146, F106, F129, F158] -> [F087, F146, mean(Oct12)]
                A = np.zeros((3, len(all_tags)))
                A[0, 0] = 1.0
                A[1, 1] = 1.0
                for idx in oct_idx:
                    A[2, idx] = 1.0 / len(oct_idx)
                parts.append(A @ cov5 @ A.T)
        self.t, self.tr, self.d, self.lab = np.array(t), np.array(tr), np.array(d), lab
        self.base = (OUT["virac2_to_roman"]["ref_state_above_baseline"], OUT["virac2_to_roman"]["adopted_error"]) if use_base else None
        cov = np.zeros((len(t), len(t)))
        k = 0
        for c in parts:
            cov[k:k + len(c), k:k + len(c)] = c
            k += len(c)
        self.cov, self.w = cov, np.linalg.inv(np.linalg.cholesky(cov))
        self.n = len(t) + (1 if use_base else 0)
        self.sigma = np.sqrt(np.diag(cov))

    def model(self, name, p):
        f = 1 + SH[name](p, np.r_[self.t, self.tr, REF])
        if not np.all(np.isfinite(f)) or (f <= 0).any():
            return None
        k = len(self.t)
        return 2.5 * np.log10(f[:k] / f[k:2 * k]), 2.5 * np.log10(f[-1])

    def chi2(self, name, p):
        m = self.model(name, p)
        if m is None:
            return 1e9
        x = ((self.w @ (self.d - m[0]))**2).sum()
        return float(x + (((self.base[0] - m[1]) / self.base[1])**2 if self.base else 0))


def nm(f, starts):
    opt = dict(xatol=1e-2, fatol=1e-2, maxiter=1500)
    c = sorted((minimize(f, s, method="Nelder-Mead", options=opt) for s in starts), key=lambda r: r.fun)[:2]
    fine = dict(xatol=1e-7, fatol=1e-8, maxiter=6000, maxfev=6000)
    r = min((minimize(f, q.x, method="Nelder-Mead", options=fine) for q in c), key=lambda r: r.fun)
    return minimize(f, r.x, method="Nelder-Mead", options=fine)


SIG = lambda q: 1 / (1 + np.exp(-q))
TE_MAX = 1000.0


def lens_fit(d, te=None, t0=None, blend=True, starts=None):
    """Free: t0, ln u0, ln tE and the source share fs of the baseline light (0-1). Returns chi2 and the full parameters."""
    def full(p):
        p = list(p)
        a = t0 - REF if t0 is not None else p.pop(0)
        u = p.pop(0)
        x = LN(te) if te is not None else p.pop(0)
        return a, u, x, SIG(p.pop(0)) if blend else 1.0

    def f(p):
        q = full(p)
        if q[1] < -14 or q[1] > 1.5 or q[2] < LN(1) or q[2] > LN(TE_MAX) + 1e-9 or abs(q[0]) > 400:
            return 1e8 + abs(q[1]) + abs(q[2])
        return d.chi2("lens", q)
    st = []
    for a in ((8.5, 11, 16, 30) if t0 is None else (None,)):
        for u in (-3.0, -1.0):
            for x in ((2.5, 4.0) if te is None else (None,)):
                for b in ((-2.0, 1.5) if blend else (None,)):
                    st.append([v for v in (a, u, x, b) if v is not None])
    r = nm(f, (starts or []) + st)
    return r.fun, full(r.x)


def describe(c, p):
    u0 = float(np.exp(p[1]))
    return dict(chi2=c, t0_mjd=REF + p[0], u0=u0, tE_d=float(np.exp(p[2])), A_max=float(mag_pspl(u0)), source_share=float(p[3]))


def crossing(x, y, level):
    """Values of x where y (a profile) crosses level, by linear interpolation between grid points."""
    out = []
    for a, b, p, q in zip(x[:-1], x[1:], y[:-1], y[1:]):
        if (p - level) * (q - level) < 0:
            out.append(float(a + (b - a) * (level - p) / (q - p)))
    return out


TE_GRID = (6, 7, 8, 9, 10, 11, 12, 13, 15, 20, 30, 50, 100, 300, 1000)
T0_GRID = tuple(np.r_[np.arange(61327, 61334.01, 0.5), 61335, 61337, 61340, 61345, 61350, 61360])


def models(points, resid):
    sets = {
        "all_bands": Data(points, resid),
        "collapsed_oct12": Data(points, resid, collapse_oct12=True),
        "oct12_plus_0p03_sys": Data(points, resid, oct12_shared_sys=0.03),
        "without_virac2_level": Data(points, resid, use_base=False),
        "direct_bands_only": Data(points, resid, use_locus=False),
    }
    # Record max cross-date locus correlation for audit transparency
    all_tags = [a for a, _ in LOC if not a.startswith("F213")]
    r_all = np.array([resid[a] for a in all_tags])
    ok_all = np.isfinite(r_all).all(0)
    corr5 = np.corrcoef(r_all[:, ok_all])
    cross_corr = corr5[:2, 2:]
    res = {"locus_5band_n_stars": int(ok_all.sum()), "max_cross_date_locus_corr": float(np.abs(cross_corr).max())}

    for name, d in sets.items():
        r = dict(n_data=d.n)
        cb, pb = lens_fit(d)
        cu, pu = lens_fit(d, blend=False)
        r["lens_blended"], r["lens_unblended"] = describe(cb, pb), describe(cu, pu)
        ex = nm(lambda p: d.chi2("exponential_rise", p), [(a, b) for a in (-2, 0) for b in (1, 2, 3)])
        r["exponential_rise"] = dict(chi2=ex.fun, e_folding_d=float(np.exp(ex.x[1])), excess_at_ref=float(np.exp(ex.x[0])),
                                     ref_flux_ratio=float(1 + SH["exponential_rise"](ex.x, np.array([REF]))[0]))
        ga = nm(lambda p: d.chi2("gaussian_flare", p) + (1e6 if p[0] > 300 or p[2] > 6 else 0), [(a, b, c) for a in (8, 12, 20) for b in (0, 1) for c in (1.5, 2.5)])
        r["gaussian_flare"] = dict(chi2=ga.fun, peak_mjd=REF + ga.x[0], sigma_d=float(np.exp(ga.x[2])))
        last_mjd = float(d.t.max())
        r["last_observation_mjd"] = last_mjd

        # Only run full tE / t0 grid profiles on the primary + baseline/direct sets (for speed, run exact late-peak & t0 on all!)
        do_full_profile = name in ("all_bands", "without_virac2_level", "direct_bands_only")
        if do_full_profile:
            te = np.array(TE_GRID, float)
            pt = [lens_fit(d, te=x) for x in te]
            t0 = np.array(T0_GRID, float)
            pz = [lens_fit(d, t0=x) for x in t0]
            best = min([cb] + [q[0] for q in pt] + [q[0] for q in pz])
            r["chi2_reference"] = best
            r["profile_tE"] = [dict(describe(*q), delta_chi2=q[0] - best) for q in pt]
            y = np.array([q[0] - best for q in pt])
            for s, lev in (("2sigma", 4.0), ("3sigma", 9.0)):
                lo = crossing(LN(te), y, lev)
                r[f"tE_lower_{s}_d"] = None
                if lo and y[0] > lev:
                    i = int(np.searchsorted(LN(te), lo[0]))
                    r[f"tE_lower_{s}_d"] = float(np.exp(brentq(lambda q: lens_fit(d, te=np.exp(q))[0] - best - lev, LN(te[i - 1]), LN(te[i]), xtol=2e-3)))
            r["tE_upper_2sigma_open"] = bool(y[-1] < 4)
            z = np.array([q[0] - best for q in pz])
            r["profile_t0"] = [dict(describe(*q), delta_chi2=q[0] - best) for q in pz]
            # Exact root solving with brentq on both sides of the Delta-chi2 = 4 t0 profile!
            ins = z < 4
            r["t0_2sigma_mjd"] = [None, None]
            if ins.any():
                a, b = np.where(ins)[0][[0, -1]]
                if a > 0:
                    r["t0_2sigma_mjd"][0] = float(brentq(lambda q: lens_fit(d, t0=q)[0] - best - 4.0, float(t0[a - 1]), float(t0[a]), xtol=1e-4))
                if b < len(t0) - 1:
                    r["t0_2sigma_mjd"][1] = float(brentq(lambda q: lens_fit(d, t0=q)[0] - best - 4.0, float(t0[b]), float(t0[b + 1]), xtol=1e-4))
            c_last, _ = lens_fit(d, t0=last_mjd)
            r["peak_after_last_image_delta_chi2"] = float(min([c_last - best] + [q for x, q in zip(t0, z) if x >= last_mjd]))
            r["A_max_2sigma_lower_on_grid"] = float(min(q["A_max"] for q in r["profile_tE"] + r["profile_t0"] if q["delta_chi2"] < 4))
        else:
            best = cb
            r["chi2_reference"] = best
            c_last, _ = lens_fit(d, t0=last_mjd)
            r["peak_after_last_image_delta_chi2"] = float(c_last - best)

        r["exponential_minus_lens_chi2"] = ex.fun - best
        r["gaussian_minus_lens_chi2"] = ga.fun - best
        res[name] = r
        if name == "all_bands":
            m = d.model("lens", pb)
            r["points"] = [dict(label=a, mjd=float(t), brightening=float(x), error=float(s), lens=float(q)) for a, t, x, s, q in zip(d.lab, d.t, d.d, d.sigma, m[0])]
            long = [q for q in pt if abs(np.exp(q[1][2]) - 100) < 1][0]
            curves = dict(unblended=pu, blended_100d=long[1], exponential=tuple(ex.x))
            r["curve_ref_flux_ratios"] = {
                "lens_short": float(1 + SH["lens"](pu, np.array([REF]))[0]),
                "lens_long": float(1 + SH["lens"](long[1], np.array([REF]))[0]),
                "exponential": float(1 + SH["exponential_rise"](ex.x, np.array([REF]))[0]),
            }

    # how far is 12 October above what an exponential through the directly measured dates predicts?
    d = sets["direct_bands_only"]
    p = nm(lambda q: d.chi2("exponential_rise", q), [(a, b) for a in (-2, 0) for b in (1, 2, 3)]).x
    f = 1 + SH["exponential_rise"](p, np.array([61325.155, 61320.95]))
    a = np.array([resid[q] for q in ("F106_1012", "F129_1012", "F158_1012")])
    ok = np.isfinite(a).all(0)
    obs = float(np.mean([OUT["locus"]["ref"]["ap25"][q]["brightening_vs_state"] for q in ("F106_1012", "F129_1012", "F158_1012")]))
    x = OUT["virac2_to_roman"]["ref_to_oct12"]
    pred = float(2.5 * np.log10(f[0] / f[1]))
    res["oct12_test"] = dict(exponential_prediction=pred, by_star_colours=obs, by_star_colours_error=float(np.hypot(a[:, ok].mean(0).std(), FLOOR)),
                             by_virac2=x["mean"], by_virac2_error=x["error"])
    res["oct12_test"]["sigma_by_star_colours"] = (obs - pred) / res["oct12_test"]["by_star_colours_error"]
    res["oct12_test"]["sigma_by_virac2"] = (x["mean"] - pred) / x["error"]
    res["note"] = "All chi2 values and 2-sigma intervals are conditional on the adopted star-to-star scatter and full 5x5 locus covariance error model. tE is searched up to 1000 d and the source share from 0 to 1."
    OUT["models"] = res
    return sets["all_bands"], curves


# ------------------------------------------------- 5. one colour or many?
def ccm(lam, rv=3.1):
    """Cardelli, Clayton & Mathis (1989), A(lambda)/A(V)."""
    x = 1 / lam
    if x < 1.1:
        return 0.574 * x**1.61 - 0.527 * x**1.61 / rv
    y = x - 1.82
    a = np.polyval([0.32999, -0.77530, 0.01979, 0.72085, -0.02427, -0.50447, 0.17699, 1.0], y)
    b = np.polyval([-2.09002, 5.30260, -0.62251, -5.38434, 1.07233, 2.28305, 1.41338, 0.0], y)
    return a + b / rv


def planck(lam, t):
    return 1 / np.expm1(14387.77 / (lam * t))


def colours(points):
    f = ("F062", "F184", "F213")
    lam = np.array([LAM[q] for q in f])
    d, e = (np.array([points[q, "oct19"][i] for q in f]) for i in (2, 3))
    w = e**-2
    mean = (w * d).sum() / w.sum()
    x = np.log10(lam)
    xm = (w * x).sum() / w.sum()
    sxx = (w * (x - xm)**2).sum()
    slope = (w * (x - xm) * d).sum() / sxx
    c0 = float((w * (d - mean)**2).sum())
    res = dict(bands={a: dict(brightening=float(b), error=float(c)) for a, b, c in zip(f, d, e)}, mean=float(mean), mean_error=float(w.sum()**-0.5),
               chi2_equal=c0, dof=2, slope_mag_per_dex=float(slope), slope_error=float(sxx**-0.5), wavelength_ratio=float(lam[2] / lam[0]),
               f062_minus_f213=float(d[0] - d[2]), f062_minus_f213_error=float(np.hypot(e[0], e[2])),
               approximation="Monochromatic effective wavelengths (0.620, 1.842, 2.125 um) with Cardelli, Clayton & Mathis (1989) extinction law.")
    for lab, rv in (("dust_rv3.1", 3.1), ("dust_rv2.5", 2.5)):
        k = np.array([ccm(q, rv) for q in lam])
        a = (w * k * d).sum() / (w * k * k).sum()
        c = float((w * (d - a * k)**2).sum())
        res[lab] = dict(extinction_ratio_f062_f213=float(k[0] / k[2]), chi2=c, delta_chi2_vs_equal=c - c0)
    # Fixed-radius blackbody heating: physically motivated stellar range (T0 <= 12,000 K) AND unrestricted hot-photosphere check (T0 <= 50,000 K)
    def fit_bb(t0_max, t1_max, starts):
        def hot(p):
            if not 2500 < p[0] < t0_max or not 2500 < p[1] < t1_max:
                return 1e6
            return float((w * (d - 2.5 * np.log10(planck(lam, p[1]) / planck(lam, p[0])))**2).sum())
        r = nm(hot, starts)
        return dict(chi2=float(r.fun), delta_chi2_vs_equal=float(r.fun - c0), best_t0_K=float(r.x[0]), best_t1_K=float(r.x[1]),
                    t0_bounds_K=[2500, t0_max], t1_bounds_K=[2500, t1_max])
    res["temperature_change_only"] = fit_bb(12000, 60000, [(a, b) for a in (3500, 5000, 8000, 11000) for b in (7000, 15000, 25000)])
    res["temperature_change_only_hot_50k"] = fit_bb(50000, 100000, [(a, b) for a in (8000, 25000, 45000) for b in (20000, 55000, 85000)])
    # 2-sigma temperature drift allowed if the radius may change too, starting from 5000 K
    def drift(t1):
        k = 2.5 * np.log10(planck(lam, t1) / planck(lam, 5000.0))
        q = d - k
        return float((w * (q - (w * q).sum() / w.sum())**2).sum())
    g = np.arange(4500, 5600, 2.0)
    y = np.array([drift(q) for q in g])
    res["temperature_drift_2sigma_K"] = [float(q - 5000) for q in (g[y < y.min() + 4][0], g[y < y.min() + 4][-1])]
    res["same_in_level3"] = {q: OUT["direct"]["L3"][q]["ap25"]["oct19"]["brightening"] for q in f}
    OUT["achromaticity"] = res


# ------------------------------------------------- 6. nine years of VIRAC2
def power(t, y, w, freq):
    """Lomb-Scargle with a floating mean (Zechmeister & Kurster 2009), 0 to 1."""
    w = w / w.sum()
    y = y - (w * y).sum()
    a = 2 * np.pi * freq[:, None] * t[None]
    c, s = np.cos(a), np.sin(a)
    mc, ms = c @ w, s @ w
    yc, ys = c @ (w * y), s @ (w * y)
    cc, ss, cs = (c * c) @ w - mc**2, (s * s) @ w - ms**2, (c * s) @ w - mc * ms
    return (ss * yc**2 + cc * ys**2 - 2 * cs * yc * ys) / ((cc * ss - cs**2) * (w * y * y).sum())


def baseline():
    v = table("virac2_lc.csv")
    k = (v["filter"] == "Ks") & (v["phot_flag"] == 0)
    t, m, e = v["mjd"][k], v["mag_vega"][k], v["mag_err"][k]
    w = e**-2
    wm = (w * m).sum() / w.sum()
    year = np.floor((t - 55197) / 365.25 + 2010).astype(int)
    rng = np.random.default_rng(1)
    T = np.ptp(t)
    freq = np.arange(1 / 1500, 1 / 5.0, 1 / (4 * T))
    p = power(t, m, w, freq)
    null = np.sort([power(t, m[i], w[i], freq).max() for i in (rng.permutation(len(t)) for _ in range(200))])
    thr = null[int(0.99 * len(null))]
    # smallest sinusoid semi-amplitude recovered above the 1% false-alarm level in >=95% of 200 shuffled-data trials across 5.5-1000 d
    n_trials = 200
    amp, rec_frac = None, None
    for a in np.arange(0.04, 0.30, 0.01):
        hit = 0
        for _ in range(n_trials):
            f0 = np.exp(rng.uniform(LN(1 / 1000), LN(1 / 5.5)))
            i = rng.permutation(len(t))
            q = m[i] + a * np.sin(2 * np.pi * (f0 * t + rng.random()))
            near = np.linspace(f0 - 1 / T, f0 + 1 / T, 9)
            hit += power(t, q, w[i], near[near > 0]).max() > thr
        if hit >= int(0.95 * n_trials):
            amp = float(a)
            rec_frac = float(hit / n_trials)
            break
    c = table("virac2_controls.csv")
    diff = c["median_2017_2018"] - c["median_2010_2015"]
    mine = float(np.median(m[year >= 2017]) - np.median(m[year <= 2015]))
    OUT["virac2_baseline"] = dict(
        epochs_all_bands=len(v["mjd"]), ks_clean=int(k.sum()), first_mjd=float(t.min()), last_mjd=float(t.max()), ks_mean=float(m.mean()), ks_std=float(m.std(ddof=1)),
        ks_median_error=float(np.median(e)), chi2_constant=float((w * (m - wm)**2).sum()), dof=int(k.sum()) - 1,
        by_year={str(y): dict(n=int((year == y).sum()), median=float(np.median(m[year == y]))) for y in sorted(set(year))},
        periodogram=dict(periods_d=[5.0, 1500.0], best_period_d=float(1 / freq[p.argmax()]), best_power=float(p.max()),
                         false_alarm_probability=float((null >= p.max()).mean()),
                         injection_periods_d=[5.5, 1000.0], injection_trials=n_trials,
                         detection_fap_threshold=0.01, semi_amplitude_limit_95_mag=amp,
                         recovery_fraction_at_limit=rec_frac),
        fade_2017_2018=dict(target_mag=mine, control_median=float(np.median(diff)), control_sd=float(diff.std(ddof=1)), controls=len(diff),
                            controls_fading_at_least_as_much=int((diff >= mine).sum()), sigma=float((mine - np.median(diff)) / diff.std(ddof=1))))
    n = table("f146_night.csv")
    OUT["f146_night"] = dict(visits=len(n["mjd_mid"]), hours=float(np.ptp(n["mjd_mid"]) * 24), target_rms=float(n["target_minus_median_mag"].std(ddof=1)),
                             median_star_scatter=float(np.median(n["star_scatter_mag"])))


# ------------------------------------------------- 7. position and image shape
def position():
    c = table("centroids.csv")
    s = table("locus_stars.csv")
    tags = [k[3:] for k in c if k.startswith("dE_")]
    res, resid = {}, {}
    x = np.c_[np.ones(len(c["star"])), c["east_arcsec"], c["north_arcsec"]]
    for t in tags:
        d = np.c_[c[f"dE_{t}"], c[f"dN_{t}"]]
        m25, m40 = s[f"m25_{t}"], s[f"m40_{t}"]
        use = np.isfinite(d).all(1) & np.isfinite(m25) & (abs(m25 - m25[0]) < 1.2)
        use[0] = False
        w = use.copy()
        for _ in range(15):
            p = np.linalg.lstsq(x[w], d[w], rcond=None)[0]
            r = d - x @ p
            w = use & (abs(r) < 4 * 1.4826 * np.median(abs(r[w]), 0)).all(1)
        con = m25 - m40
        res[t] = dict(east_mas=float(r[0, 0]), north_mas=float(r[0, 1]), star_rms_mas=[float(q) for q in r[w].std(0)], n_stars=int(w.sum()),
                      concentration_minus_stars=float(con[0] - np.median(con[w])), concentration_star_scatter=mad(con[w]))
        resid[t] = np.where(w[:, None], r, np.nan)
        resid[t][0] = r[0]
    e, n = (np.array([res[t][k] for t in tags]) for k in ("east_mas", "north_mas"))
    shift = {}
    for a, b in (("F062_1007", "F062_1019"), ("F184_1007", "F184_1020"), ("F213_1008", "F213_1019")):
        d = resid[b] - resid[a]
        shift[a[:4]] = dict(east_mas=float(d[0, 0]), north_mas=float(d[0, 1]), star_scatter_mas=[float(q) for q in np.nanstd(d[1:], 0)])
    OUT["position"] = dict(frames="offsets from RA 267.659780, Dec -30.277320 on the F129 star grid", coadds=res, mean_east_mas=float(e.mean()), mean_north_mas=float(n.mean()),
                           largest_departure_from_mean_mas=float(np.hypot(e - e.mean(), n - n.mean()).max()), range_east_mas=float(np.ptp(e)), range_north_mas=float(np.ptp(n)),
                           shift_ref_to_oct19=shift)


# ------------------------------------------------- 8. what kind of star
def star():
    v = table("virac2_roman_xcal.csv")
    j, h, k = (float(v[q][0]) for q in ("J", "H", "Ks"))
    c = table("virac2_bright_cmd.csv")
    jk, ks = c["J"] - c["Ks"], c["Ks"]
    box = (ks > 12.5) & (ks < 13.9)
    c0, k0 = np.median(jk[box]), 13.2
    for _ in range(30):
        m = (abs(jk - c0) < 0.15) & (abs(ks - k0) < 0.35)
        c0, k0 = np.median(jk[m]), np.median(ks[m])
    ejk = c0 - 0.68
    ak = 0.528 * ejk
    l2 = OUT["virac2_to_roman"]
    l3 = table("locus_stars.csv")
    OUT["star"] = dict(
        virac2_vega={b: float(v[b][0]) for b in ("Z", "Y", "J", "H", "Ks")}, red_clump=dict(j_minus_ks=float(c0), ks=float(k0), n_stars=int(m.sum())),
        e_j_ks=float(ejk), a_ks=float(ak), a_v_ccm=float(ak / ccm(2.15)), intrinsic_j_minus_ks=float(j - k - ejk), ks0=float(k - ak),
        abs_ks_at_8kpc=float(k - ak - 14.515), magnitudes_below_red_clump=float(k - k0),
        assumptions="red clump intrinsic J-Ks = 0.68 and A(Ks)/E(J-Ks) = 0.528 (Nishiyama et al. 2009); distance 8 kpc",
        roman_ab_2p5px={q[4:]: float(l3[q][0]) for q in l3 if q.startswith("m25_")},
        above_2010_2018_on_oct19=l2["ref_state_above_baseline"] + OUT["achromaticity"]["mean"],
        flux_ratio_oct19=float(10**(0.4 * (l2["ref_state_above_baseline"] + OUT["achromaticity"]["mean"]))),
        rise_sep_to_oct19_f213=OUT["direct"]["L2"]["F213"]["ap25"]["oct19"]["brightening"] - OUT["direct"]["L2"]["F213"]["ap25"]["sep"]["brightening"])


# ------------------------------------------------- chart
def chart(d, curves, points):
    """Build chart_data.csv with exact fitted 1 + SH model curves, error bars on all 9 fitted points,
    and a single clearly identified reference normalization marker at MJD 61320.95."""
    b = float(OUT["virac2_to_roman"]["ref_flux_ratio"])
    rows = []
    # 9 fitted points (4 direct + 5 color-placed), all carrying their exact diagonal error bars
    obs = []
    for q in OUT["models"]["all_bands"]["points"]:
        method = "direct" if " " in q["label"] else "by_colour"
        filt = q["label"].split()[0][:4]
        y = b * 10**(0.4 * q["brightening"])
        err = y * q["error"] / 1.0857
        obs.append((q["mjd"], filt, method, f"{y:.4f}", f"{err:.4f}", ""))
    # Single normalization marker at the 2026-10-07/08 reference state (shared +/-0.231 baseline scale uncertainty)
    obs.append((61320.950, "REF", "reference", "", "", f"{b:.4f}"))
    for mjd, filt, method, fit_y, err_y, ref_y in sorted(obs, key=lambda q: q[0]):
        rows.append([f"{mjd:.3f}", filt, method, fit_y, err_y, ref_y, "", "", ""])

    # Actual fitted physical flux ratios 1 + SH(p, t) relative to the 2010-2018 baseline (= 1), with NO post-fit renormalization
    sh = {"unblended": "lens", "blended_100d": "lens", "exponential": "exponential_rise"}
    grid = np.unique(np.r_[np.arange(61305, 61360.01, 0.5), np.arange(61328, 61332.5, 0.1)])
    y = {k: 1 + SH[sh[k]](curves[k], grid) for k in curves}
    for i, t in enumerate(grid):
        ex = f"{y['exponential'][i]:.4f}" if t <= 61335 else ""
        rows.append([f"{t:.3f}", "", "model", "", "", "", f"{y['unblended'][i]:.4f}", f"{y['blended_100d'][i]:.4f}", ex])
    return [["mjd", "filter", "method", "fitted", "error", "reference", "lens_short", "lens_long", "exponential"]] + rows


def clean(x):
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple, np.ndarray)):
        return [clean(v) for v in x]
    if isinstance(x, (float, np.floating)):
        return float(f"{float(x):.6g}") if abs(x) < 1e4 else round(float(x), 4)
    return int(x) if isinstance(x, np.integer) else x


def differ(a, b, where=""):
    if isinstance(a, dict) and isinstance(b, dict):
        if set(a) != set(b):
            return [f"{where}: keys differ"]
        return [q for k in a for q in differ(a[k], b[k], f"{where}/{k}")]
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return [f"{where}: lengths differ"]
        return [q for i, (p, r) in enumerate(zip(a, b)) for q in differ(p, r, f"{where}[{i}]")]
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        if not (np.isfinite(a) and np.isfinite(b)):
            return [f"{where}: non-finite {a!r} vs {b!r}"]
        last = where.split("/")[-1].split("[")[0]
        if "/models/" in where:
            flat = any(k in where for k in ("/lens_blended/", "/profile_", "/gaussian_flare/", "/direct_bands_only/", "/A_max_")) and "chi2" not in last and "_2sigma" not in last and "_lower" not in last
            return [] if flat or abs(a - b) <= max(0.05, 2e-3 * min(abs(b), 1e3)) else [f"{where}: {a} vs {b}"]
        tol = 3.0 if "drift" in where else max(1e-4 * min(abs(b), 1e3), 2e-5)
        return [] if abs(a - b) <= tol else [f"{where}: {a} vs {b}"]
    return [] if a == b else [f"{where}: {a!r} vs {b!r}"]


def parse_embedded_series(text):
    """Parse viewer_data.plot.series points arrays directly from the entry YAML front matter."""
    m = re.match(r"---\n(.*?\n)---\n", text, re.S)
    if not m:
        return []
    head = m.group(1)
    vd = re.search(r"^viewer_data:\n(.*?)(?=^\S|\Z)", head, re.M | re.S)
    if not vd:
        return []
    block = vd.group(1)
    series = []
    cur_label, cur_style, pts_buf, in_pts = None, None, [], False
    for line in block.splitlines():
        ml = re.match(r"^\s+-\s+label:\s+\"(.*)\"\s*$", line)
        ms = re.match(r"^\s+style:\s+(\S+)\s*$", line)
        mp = re.match(r"^\s+points:\s*$", line)
        if ml:
            if cur_label is not None:
                series.append((cur_label, cur_style, json.loads("".join(pts_buf))))
            cur_label, cur_style, pts_buf, in_pts = ml.group(1), None, [], False
        elif ms:
            cur_style = ms.group(1)
        elif mp:
            in_pts = True
        elif in_pts:
            s = line.strip()
            if s.startswith("["):
                pts_buf.append(s)
            else:
                in_pts = False
    if cur_label is not None and pts_buf:
        series.append((cur_label, cur_style, json.loads("".join(pts_buf))))
    return series


def verify_embedded_plot(text, rows):
    """Check every embedded observation and sampled curve point in the entry against chart_data.csv."""
    bad = []
    series = parse_embedded_series(text)
    if len(series) != 5:
        return [f"embedded plot: expected 5 series, found {len(series)}"]
    hdr = rows[0]
    idx = {k: i for i, k in enumerate(hdr)}
    data_rows = rows[1:]
    # 0: fitted points (with error), 1: reference point, 2: lens_short, 3: lens_long, 4: exponential
    expected_pts = []
    for r in data_rows:
        if r[idx["fitted"]]:
            expected_pts.append((float(r[idx["mjd"]]), float(r[idx["fitted"]]), float(r[idx["error"]])))
    ref_pts = [(float(r[idx["mjd"]]), float(r[idx["reference"]])) for r in data_rows if r[idx["reference"]]]
    # Verify observation series 0 (fitted) and 1 (reference)
    s0 = series[0][2]
    if len(s0) != len(expected_pts):
        bad.append(f"embedded fitted series length {len(s0)} != {len(expected_pts)}")
    else:
        for i, (ep, cp) in enumerate(zip(s0, expected_pts)):
            if len(ep) != 3 or not all(np.isfinite(ep)) or abs(ep[0] - cp[0]) > 0.011 or abs(ep[1] - cp[1]) > 0.0021 or abs(ep[2] - cp[2]) > 0.0021:
                bad.append(f"embedded fitted[{i}]: {ep} vs {cp}")
    s1 = series[1][2]
    if len(s1) != len(ref_pts):
        bad.append(f"embedded reference series length {len(s1)} != {len(ref_pts)}")
    else:
        for i, (ep, cp) in enumerate(zip(s1, ref_pts)):
            if len(ep) != 2 or not all(np.isfinite(ep)) or abs(ep[0] - cp[0]) > 0.011 or abs(ep[1] - cp[1]) > 0.0021:
                bad.append(f"embedded reference[{i}]: {ep} vs {cp}")
    # Verify every sampled curve point lies on the corresponding CSV curve within rounding
    for si, col in ((2, "lens_short"), (3, "lens_long"), (4, "exponential")):
        csv_x = np.array([float(r[idx["mjd"]]) for r in data_rows if r[idx[col]]])
        csv_y = np.array([float(r[idx[col]]) for r in data_rows if r[idx[col]]])
        spts = series[si][2]
        if len(spts) < 10:
            bad.append(f"embedded {col}: too few points ({len(spts)})")
            continue
        for k, p in enumerate(spts):
            if len(p) < 2 or not all(np.isfinite(p)):
                bad.append(f"embedded {col}[{k}]: non-finite {p}")
                continue
            j = int(np.argmin(np.abs(csv_x - p[0])))
            if abs(csv_x[j] - p[0]) > 0.011 or abs(csv_y[j] - p[1]) > 0.003:
                bad.append(f"embedded {col}[{k}]: {p} vs ({csv_x[j]}, {csv_y[j]})")
    return bad


def claims():
    """Text that must appear in the entry, built from the results."""
    o = OUT
    a, m, x, s, v, p = o["achromaticity"], o["models"], o["virac2_to_roman"], o["star"], o["virac2_baseline"], o["position"]
    al, co, di, loc = m["all_bands"], m["collapsed_oct12"], m["direct_bands_only"], o["locus"]["ref"]["ap25"]
    b = a["bands"]
    sg = lambda q, n=2: f"{q:.{n}f}".replace("-", "−")
    day = lambda q: f"{q:.1f}"
    out = [f"{b[f]['brightening']:.3f} ± {b[f]['error']:.3f}" for f in b]
    out += [f"{sg(a['slope_mag_per_dex'], 3)} ± {a['slope_error']:.3f} mag/dex", f"{s['rise_sep_to_oct19_f213']:.2f} mag", f"{s['flux_ratio_oct19']:.1f} times"]
    out += [f"{sg(loc[t]['brightening_vs_state'])} ± {np.hypot(loc[t]['star_scatter'], FLOOR):.2f}" for t, _ in LOC if not t.startswith("F213")]
    out += [f"{sg(o['direct']['L2']['F213']['ap25']['sep']['brightening'])} ± {o['direct']['L2']['F213']['ap25']['sep']['error']:.2f}"]
    out += [f"{x['ref_state_above_baseline']:.2f} ± {x['adopted_error']:.2f} mag", f"±{x['shared_baseline_flux_error']:.2f}",
            f"> {al['tE_lower_2sigma_d']:.0f} d", f"{al['lens_unblended']['tE_d']:.0f} d",
            f"Δχ² = {al['exponential_minus_lens_chi2']:.0f}", f"Δχ² = {co['exponential_minus_lens_chi2']:.1f}",
            f"Δχ² = {a['dust_rv3.1']['delta_chi2_vs_equal']:.0f}", f"Δχ² = {a['temperature_change_only']['delta_chi2_vs_equal']:.0f}",
            f"Δχ² = {a['temperature_change_only_hot_50k']['delta_chi2_vs_equal']:.1f}",
            f"Δχ² = {al['gaussian_minus_lens_chi2']:.1f}", f"{a['temperature_drift_2sigma_K'][1]:.0f} K",
            f"{day(al['t0_2sigma_mjd'][0])} to {day(al['t0_2sigma_mjd'][1])}",
            f"{m['oct12_test']['by_star_colours']:.2f} ± {m['oct12_test']['by_star_colours_error']:.2f}",
            f"{m['oct12_test']['by_virac2']:.2f} ± {m['oct12_test']['by_virac2_error']:.2f}", f"{m['oct12_test']['exponential_prediction']:.2f} mag",
            f"{v['ks_clean']} clean", f"{v['periodogram']['semi_amplitude_limit_95_mag']:.2f} mag", f"{v['fade_2017_2018']['target_mag']:.2f} mag fainter",
            f"{v['fade_2017_2018']['controls_fading_at_least_as_much']} of {v['fade_2017_2018']['controls']}",
            f"{p['largest_departure_from_mean_mas']:.1f} mas",
            f"{s['e_j_ks']:.2f}", f"{al['gaussian_flare']['chi2']:.1f}", f"{al['lens_blended']['chi2']:.1f}", f"{al['lens_unblended']['chi2']:.1f}",
            f"Δχ² = {al['peak_after_last_image_delta_chi2']:.1f}", f"{sg(di['exponential_minus_lens_chi2'], 1)}"]
    return out


def main():
    points = direct()
    resid = locus()
    xcal()
    d, curves = models(points, resid)
    colours(points)
    baseline()
    position()
    star()
    rows = chart(d, curves, points)
    res = clean(OUT)
    if "--verify" not in sys.argv:
        (HERE / "measurements.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
        with open(HERE / "chart_data.csv", "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows(rows)
        print("wrote measurements.json and chart_data.csv")
        return 0
    bad = differ(res, json.loads((HERE / "measurements.json").read_text(encoding="utf-8")))
    with open(HERE / "chart_data.csv", newline="", encoding="utf-8") as f:
        have = list(csv.reader(f))
    col_tols = {"mjd": 1e-3, "fitted": 2e-3, "error": 2e-3, "reference": 2e-3, "lens_short": 2e-3, "lens_long": 2e-3, "exponential": 2e-3}
    if len(have) != len(rows) or have[0] != rows[0]:
        bad.append("chart_data.csv: different shape or header")
    else:
        hdr = rows[0]
        for i, (a, b) in enumerate(zip(rows[1:], have[1:]), start=1):
            if len(a) != len(b):
                bad.append(f"chart_data.csv row {i}: width {len(a)} != {len(b)}")
                continue
            for col, p, q in zip(hdr, a, b):
                if col in col_tols:
                    if (p == "") != (q == ""):
                        bad.append(f"chart_data.csv row {i} col {col}: {p!r} vs {q!r}")
                    elif p != "":
                        try:
                            vp, vq = float(p), float(q)
                            if not (np.isfinite(vp) and np.isfinite(vq)) or abs(vp - vq) > col_tols[col]:
                                bad.append(f"chart_data.csv row {i} col {col}: {p} vs {q}")
                        except ValueError:
                            bad.append(f"chart_data.csv row {i} col {col}: non-numeric {p!r} vs {q!r}")
                elif p != q:
                    bad.append(f"chart_data.csv row {i} col {col}: {p!r} vs {q!r}")
    entry = next((q for q in (HERE.parent / f"{FID}.md", HERE.parent.parent / f"{FID}.md") if q.is_file()), None)
    if entry is None:
        bad.append("entry not found")
    else:
        text = entry.read_text(encoding="utf-8")
        want = claims()
        bad += [f"entry does not contain: {q}" for q in want if q not in text]
        bad += verify_embedded_plot(text, rows)
        print(f"checked {len(want)} quoted numbers and embedded chart arrays in {entry.name}")
    print("\n".join(bad) if bad else "all measurements, chart rows, embedded plot arrays and quoted numbers agree")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
