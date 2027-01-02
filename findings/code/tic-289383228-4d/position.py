"""Where on the sky the light is missing during the dips, measured in the raw TESS images, and how far a single image can be wrong.
usage: python3 position.py <folder made by get_images.py>        reads fit.json and neighbours.csv, writes position.json, position_sectors.csv and position_stars.csv; takes a few minutes
Picture of the missing light: for every pixel within 4.2 pixels of the star, the light inside a dip against a parabola through the light on both sides. It is compared with the picture of one star, moved to places within 54 arcseconds (steps of 3) and to every Gaia star nearby.
The picture of one star is the median image of the sector with the neighbours taken out (their brightness and place from Gaia). One depth is used for all dips.
Noise: the same measurement at about 400 moments without a dip in the same sector, with the way in which the pixels vary together ("weighted"). "simple" = every pixel by itself, as in a usual difference image.
"free": as weighted, but a neighbour with more than 5 per cent of the star's light may change its own brightness during every dip; such a change is then not mistaken for a shift of the missing light.
Control: dips of the same depth are planted on the star, and on each neighbour, at moments without a dip."""
import sys, json, numpy as np, pandas as pd
from scipy.ndimage import map_coordinates, spline_filter
from images import load, moved, STAR
rng = np.random.default_rng(2); F = json.load(open("fit.json")); P, T0, H = F["period_d"][0], F["mid_time_bjd_tdb"][0] - 2457000, F["length_h"][0] / 24; N = pd.read_csv("neighbours.csv", dtype={"neighbour": str})
c = N.bp_rp.fillna(1.); N["tess_mag"] = (N.g_mag - .00522555 * c**3 + .0891337 * c**2 - .633923 * c + .0324473).round(2); N["light"] = 10**(-.4 * (N.tess_mag - STAR["tess_mag"])); N = N[N.distance_arcsec < 130].reset_index(drop=True); K = np.flatnonzero((N.distance_arcsec < 60) & (N.light > .0012)); g = np.arange(-54, 54.1, 3.); G = np.array([(e, n) for n in g for e in g]); home = int(np.flatnonzero((G == 0).all(1))[0])
def dip(b, t, m):
    j = np.searchsorted(t, [m - 2.7 * H, m + 2.7 * H]); x = t[j[0]:j[1]] - m; i = np.abs(x) < .46 * H; o = (np.abs(x) > .6 * H) & (np.abs(x) < 2.6 * H)
    if i.sum() < 3 or (o & (x < 0)).sum() < 4 or (o & (x > 0)).sum() < 4: return None
    k = i | o; A = np.stack([np.ones(k.sum()), x[k], x[k]**2, i[k]], 1); C = np.linalg.pinv(A.T @ A); Y = b[:, j[0]:j[1]][:, k]; q = Y @ (C @ A.T).T; r = Y - q @ A.T; return -q[:, 3], float(np.median(np.sqrt((r**2).sum(1) / max(k.sum() - 4, 1))) * C[3, 3]**.5)
S = []
for s in STAR["sectors"]:
    a, t, x0, y0, year, sky = load(sys.argv[1], s, True); Y, X = np.mgrid[:a.shape[0], :a.shape[1]]; r = np.hypot(X - x0, Y - y0); m = np.median(a, 2); far = r > 3.2; back = far & (m <= np.percentile(m[far], 40)); b = a - np.median(a[back], 0); M = np.median(b, 2); near = r < 4.2
    o = np.array(sky(STAR["ra"], STAR["dec"])); E = (np.array(sky(STAR["ra"] + 10 / 3600 / np.cos(np.radians(STAR["dec"])), STAR["dec"])) - o) / 10; U = (np.array(sky(STAR["ra"], STAR["dec"] + 10 / 3600)) - o) / 10; at = np.array(sky(*moved(N.ra.values, N.dec.values, N.pmra.fillna(0).values, N.pmdec.fillna(0).values, year))).T - [x0, y0]
    one = np.clip(M, 0, None); put = lambda im, v: map_coordinates(im, [Y - v[1], X - v[0]], order=3, prefilter=False, mode="constant")
    for _ in range(12): f = spline_filter(one * (r < 5), order=3); one = np.clip(.5 * one + .5 * (M - sum(N.light[k] * put(f, at[k]) for k in range(len(N)) if N.light[k] > .002)), 0, None)
    one = one * (r < 5); F0 = one[r < 2.1].sum(); f = spline_filter(one, order=3) / F0; B = b[near] / F0; pat = lambda v: put(f, v)[near]; off = lambda x: abs((x - T0 + P / 2) % P - P / 2) > 1.2 * H
    R = [v for v in (dip(B, t, T0 + n * P) for n in range(int(np.floor((t[0] - T0) / P)), int(np.ceil((t[-1] - T0) / P)) + 1)) if v]; Q = [v for v in (dip(B, t, x) for x in rng.uniform(t[0], t[-1], 400) if off(x)) if v]
    V = np.array([q[0] / q[1] for q in Q]); md = np.median(np.abs(V).max(1)); V = V[np.abs(V).max(1) < 5 * md]; C = np.cov(V.T); D = np.diag(np.diag(C)); flat = 25. * np.median(np.diag(C)) * np.ones_like(C); PG = np.array([pat(E * e + U * n) for e, n in G]); PN = np.array([pat(at[k]) for k in K]); big = sum((400. * np.median(np.diag(C)) * np.outer(v, v) / v.max()**2 for v in (pat(at[k]) for k in range(len(N)) if N.light[k] > .05)), np.zeros_like(C)); q = dict(sector=s, R=R, Q=Q, G=PG, N=PN)
    for name, W in (("free", .85 * C + .15 * D + flat + big), ("weighted", .85 * C + .15 * D + flat), ("simple", D + flat)): I = np.linalg.inv(W); q[name] = dict(gI=PG @ I, nI=PN @ I, gg=np.einsum("ij,jk,ik->i", PG, I, PG), nn=np.einsum("ij,jk,ik->i", PN, I, PN))
    S.append(q); print("sector", s, len(R), "dips,", len(Q), "moments without, light of neighbours inside 2.1 pixels %.0f%%" % (100 * (M[r < 2.1].sum() / F0 - 1)), flush=True)
def fit(sets, way, plant=None):
    a = b = an = bn = 0.
    for q, ev in sets:
        for D, e in ev:
            if plant is not None: D = D + plant[0] * (q["G"][home] if plant[1] < 0 else q["N"][plant[1]])
            w = q[way]; a = a + w["gg"] / e**2; b = b + w["gI"] @ D / e**2; an = an + w["nn"] / e**2; bn = bn + w["nI"] @ D / e**2
    A, B_ = b / a, bn / an; return A, np.where(A > 0, b * A, 0), B_, np.where(B_ > 0, bn * B_, 0), a**-.5
def place(z): k = int(z[1].argmax()); w = np.exp((z[1] - z[1].max()) / 2); w /= w.sum(); m = w @ G; return G[k], m, np.sqrt(w @ (G - m)**2)
def sets(L): return [(q, [q["Q"][j] for j in rng.choice(len(q["Q"]), len(q["R"]), replace=False)]) for q in L]
real = [(q, q["R"]) for q in S]; Z = [sets(S) for _ in range(300)]; R = []; out = dict(dips=sum(len(q["R"]) for q in S))
for way in ("free", "weighted"):
    z = fit(real, way); depth, best = z[0][home], place(z); a0 = np.array([fit(x, way)[0][home] for x in Z]); PL = [fit(x, way, (depth, -1)) for x in Z]; far = np.array([np.hypot(*place(x)[0]) for x in PL]); bad = np.array([x[1].max() - x[1][home] for x in PL]); away = np.hypot(*best[0]); worse = float(z[1].max() - z[1][home])
    out[way] = dict(loss_on_the_star_ppm=[round(1e6 * depth), round(1.4826e6 * float(np.median(np.abs(a0 - np.median(a0)))))], empty_sets_as_deep="%d of %d" % ((a0 >= depth).sum(), len(a0)), best_place_east_north_arcsec=[float(v) for v in best[0]], missing_light_east_arcsec=[round(float(best[1][0]), 1), round(float(best[2][0]), 1)], missing_light_north_arcsec=[round(float(best[1][1]), 1), round(float(best[2][1]), 1)], star_chi2_worse_than_best_place=round(worse, 1),
           planted_on_the_star=dict(distance_arcsec_median=float(np.median(far)), distance_arcsec_90_percent=round(float(np.percentile(far, 90)), 1), as_far_as_real_percent=round(100 * float((far >= away).mean())), chi2_as_bad_as_real_percent=round(100 * float((bad >= worse).mean()))))
for i, k in enumerate(K):
    row = dict(neighbour=N.neighbour[k], distance_arcsec=N.distance_arcsec[k], east_arcsec=N.east_arcsec[k], north_arcsec=N.north_arcsec[k], tess_mag=N.tess_mag[k])
    for way in ("free", "weighted"):
        if way == "free" and N.light[k] > .05: continue                       # its own changes are allowed there, so this star can only be tested in the other way
        z = fit(real, way); depth = z[0][home]; d = float(z[1][home] - z[3][i]); on = np.array([(lambda x: x[1][home] - x[3][i])(fit(x, way, (depth, -1))) for x in Z[:150]]); nb = np.array([(lambda x: x[1][home] - x[3][i])(fit(x, way, (z[2][i], i))) for x in Z[:150]])
        row.update({way + "_must_lose_percent": round(float(100 * z[2][i] / N.light[k]), 1), way + "_chi2_worse_than_star": round(d, 1), way + "_planted_on_the_star_this_low_percent": round(100 * float((on <= d).mean()), 1), way + "_planted_on_this_star_this_high_percent": round(100 * float((nb >= d).mean()), 1)})
    R.append(row)
pd.DataFrame(R).sort_values("weighted_chi2_worse_than_star").to_csv("position_stars.csv", index=False); T = []
for q in S:                                                              # every sector by itself: where does the light seem to be missing, and how far off would a dip on the star appear?
    row = dict(sector=q["sector"], dips=len(q["R"]))
    for way in ("free", "weighted", "simple"):
        x = fit([(q, q["R"])], way); p = place(x)[0]; y = [fit(sets([q]), way, (depth, -1)) for _ in range(400)]; d = np.array([np.hypot(*place(v)[0]) for v in y]); w = np.array([v[1].max() - v[1][home] for v in y]); k = float(x[1].max() - x[1][home]); row.update({way + "_loss_ppm": round(1e6 * x[0][home]), way + "_east": float(p[0]), way + "_north": float(p[1]), way + "_distance": round(float(np.hypot(*p)), 1), way + "_planted_as_far_percent": round(100 * float((d >= np.hypot(*p)).mean())), way + "_planted_chi2_as_bad_percent": round(100 * float((w >= k).mean())), way + "_planted_beyond_15_arcsec_percent": round(100 * float((d > 15).mean()))})
    T.append(row)
pd.DataFrame(T).to_csv("position_sectors.csv", index=False); out["sectors"] = T
from scipy.stats import f as fisher                                      # do the places of the single sectors scatter around the star, or around a neighbour? (F test with 2 and 2(n-1) degrees of freedom, scatter at least 1 arcsecond)
def around(way, e, n): v = np.array([[t[way + "_east"], t[way + "_north"]] for t in T]); m = v.mean(0); r = max(((v - m)**2).sum(), 2. * (len(v) - 1)); return float(fisher.sf(len(v) * ((m - [e, n])**2).sum() / 2 / (r / (2 * (len(v) - 1))), 2, 2 * (len(v) - 1)))
out["chance_of_the_sector_places_if_the_light_is_missing_at"] = {way: {"the star": round(around(way, 0, 0), 3), **{"%.1f arcsec, T %.1f" % (x["distance_arcsec"], x["tess_mag"]): float("%.2g" % around(way, x["east_arcsec"], x["north_arcsec"])) for x in sorted(R, key=lambda x: x["distance_arcsec"])[:3]}} for way in ("free", "weighted", "simple")}; json.dump(out, open("position.json", "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "sectors"}, indent=1)); print(pd.DataFrame(T).T.to_string()); print(pd.DataFrame(R).sort_values("weighted_chi2_worse_than_star").to_string(index=False))
