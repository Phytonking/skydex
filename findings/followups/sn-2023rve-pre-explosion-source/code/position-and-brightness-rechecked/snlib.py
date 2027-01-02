"""Shared helpers: star lists, registration of two images, and effective-PSF fitting."""
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.stats import sigma_clipped_stats
from photutils.detection import DAOStarFinder
from scipy.optimize import least_squares
from scipy.ndimage import map_coordinates, median_filter, spline_filter
from scipy.spatial import cKDTree

def stars(d, x0, y0, half, fwhm, nsig=10, sat=np.inf):
    """Star positions in a box around (x0, y0), refined with an round Gaussian fit."""
    i0, j0 = max(int(x0) - half, 0), max(int(y0) - half, 0)
    c = d[j0:int(y0) + half, i0:int(x0) + half].astype(float); good = np.isfinite(c) & (c != 0)
    _, med, sd = sigma_clipped_stats(c[good], sigma=3); c = np.where(good, c, med)
    t = DAOStarFinder(threshold=nsig * sd, fwhm=fwhm, sharplo=.3, sharphi=1., roundlo=-.6, roundhi=.6)(c - med)
    xc = 'x_centroid' if 'x_centroid' in t.colnames else 'xcentroid'; out = []
    for x, y, p in zip(t[xc], t[xc.replace('x', 'y', 1)], t['peak']):
        if p > sat: continue
        g = gauss(c, x, y, fwhm)
        if g is not None: out.append((g[0] + i0, g[1] + j0, g[2], g[3]))
    return np.array(out)

def image(f):
    """Image, WCS, AB zero point, exposure time and number of exposures of a Hubble drizzled file."""
    h = fits.open(f); s, p = h["SCI"].header, h[0].header; g = lambda k: float(s.get(k, p.get(k))); t = float(p["EXPTIME"])
    return np.nan_to_num(h["SCI"].data).astype(float), WCS(s), -2.5 * np.log10(g("PHOTFLAM")) - 5 * np.log10(g("PHOTPLAM")) - 2.408, t, (4 if t > 1000 else 1)

def peak(d, x, y, r):
    """Brightest pixel within r pixels of (x, y)."""
    i, j = int(round(x)), int(round(y)); c = d[j - r:j + r + 1, i - r:i + r + 1]; b, a = np.unravel_index(c.argmax(), c.shape); return i - r + a, j - r + b

def single(d, S, lo, hi, pmin, ref=None, pmax=60, sep=7):
    """Stars for the PSF: no neighbour within sep pixels, star-like width; ref: also present in another image (drops cosmic rays)."""
    D = cKDTree(S[:, :2]).query(S[:, :2], k=2)[0][:, 1]; c = S[(D > sep) & (S[:, 2] > pmin) & (S[:, 2] < pmax) & (S[:, 3] > lo) & (S[:, 3] < hi)]
    if ref is not None: c = c[cKDTree(ref).query(c[:, :2])[0] < 1]
    return c[[bool((d[int(y) - 9:int(y) + 10, int(x) - 9:int(x) + 10] != 0).all()) for x, y in c[:, :2]]]

def loose(d, xy, half, fwhm, ns):
    """Peaks over a local median, with almost no shape cuts, so that blends count too."""
    i, j = int(xy[0]) - half, int(xy[1]) - half; c = d[j:j + 2 * half, i:i + 2 * half]; s = sigma_clipped_stats(c[c != 0], sigma=3)[2]
    t = DAOStarFinder(threshold=ns * s, fwhm=fwhm, sharplo=.05, sharphi=2, roundlo=-3, roundhi=3)(c - median_filter(c, 15)); k = "x_centroid" if "x_centroid" in t.colnames else "xcentroid"; return np.c_[np.array(t[k]) + i, np.array(t[k.replace("x", "y", 1)]) + j]

def gauss(c, x, y, fwhm, h=2):
    xi, yi = int(round(x)), int(round(y))
    if xi < 6 or yi < 6 or xi > c.shape[1] - 7 or yi > c.shape[0] - 7: return None
    s = np.s_[yi - h:yi + h + 1, xi - h:xi + h + 1]; yy, xx = np.mgrid[s]; v = c[s]
    def f(p): return (p[0] * np.exp(-((xx - p[1]) ** 2 + (yy - p[2]) ** 2) / (2 * p[3] ** 2)) + p[4] - v).ravel()
    r = least_squares(f, [v.max() - v.min(), x, y, fwhm / 2.355, v.min()], method='lm')
    A, px, py, s_, b = r.x; s_ = abs(s_)
    if A <= 0 or abs(px - xi) > 1.2 or abs(py - yi) > 1.2 or not .4 < s_ * 2.355 / fwhm < 1.7: return None
    return px, py, A, s_

def register(sa, wa, sb, wb, xa, ya, radius, tol=3., terms=3, clip=3):
    """Map image A to image B near (xa, ya): WCS first, then a fit (3 terms = affine, 6 = quadratic) to matched stars."""
    near = np.hypot(sa[:, 0] - xa, sa[:, 1] - ya) < radius; a = sa[near]
    p = np.array(wb.all_world2pix(*wa.all_pix2world(a[:, 0], a[:, 1], 0), 0)).T; T = cKDTree(sb[:, :2])
    off = np.zeros(2)
    D, I = T.query(p, distance_upper_bound=25, k=8)                       # coarse shift by voting
    q = np.vstack([sb[I[:, k][np.isfinite(D[:, k])], :2] - p[np.isfinite(D[:, k])] for k in range(8)])
    n = cKDTree(q).query_ball_point(q, .6, return_length=True); off = np.median(q[np.hypot(*(q - q[n.argmax()]).T) < .8], 0)
    D, i = T.query(p + off, distance_upper_bound=tol * .5); k = np.isfinite(D); a, p, b = a[k], p[k], sb[i[k]]
    u, v = (a[:, 0] - xa) / radius, (a[:, 1] - ya) / radius; M = np.array([np.ones(len(u)), u, v, u * u, u * v, v * v][:terms]).T
    d = b[:, :2] - p; ok = np.ones(len(u), bool)
    for _ in range(15):
        c = np.linalg.lstsq(M[ok], d[ok], rcond=None)[0]; r = d - M @ c; s = 1.4826 * np.median(abs(r[ok]), 0); ok = (abs(r) < clip * s + 1e-6).all(1)
    p0 = np.array(wb.all_world2pix(*wa.all_pix2world(xa, ya, 0), 0), float) + c[0]
    Cinv = np.linalg.inv(M[ok].T @ M[ok])[0, 0]; rms = r[ok].std(0)
    return dict(xy=p0, n=int(ok.sum()), rms=rms, err=rms * np.sqrt(Cinv), shift=off, a=a, b=b, ok=ok, res=r)

def epsf(d, S, over=4, h=7, it=6):
    """Effective PSF from stars S (x, y, ...) on a grid of 1/over pixel; flux normalised to 1 inside radius h-1 (per-star aperture)."""
    n = 2 * h * over + 1; g = np.arange(n) / over - h; P = None; yy, xx = np.mgrid[-h:h + 1, -h:h + 1]; S = S.copy(); F = np.ones(len(S)); B = np.zeros(len(S))
    st = [d[int(round(y)) - h:int(round(y)) + h + 1, int(round(x)) - h:int(round(x)) + h + 1].astype(float) for x, y in S[:, :2]]
    for k, c in enumerate(st):
        r = np.hypot(xx, yy); B[k] = np.median(c[r > h - 1.5]); F[k] = (c - B[k])[r <= 4].sum()
    use = np.ones(len(S), bool); R0 = np.round(S[:, :2]).astype(int)
    for _ in range(it):
        X, Y, V = [], [], []
        for k, c in enumerate(st):
            if use[k]: X.append((xx + R0[k, 0] - S[k, 0]).ravel()); Y.append((yy + R0[k, 1] - S[k, 1]).ravel()); V.append(((c - B[k]) / F[k]).ravel())
        X, Y, V = map(np.concatenate, (X, Y, V)); P = np.zeros((n, n)); T = cKDTree(np.c_[X, Y]); gy, gx = np.meshgrid(g, g, indexing='ij')
        for j, near in enumerate(T.query_ball_point(np.c_[gx.ravel(), gy.ravel()], .5 if over > 2 else .6)):
            if near:
                v = V[near]; w = np.exp(-((X[near] - gx.ravel()[j]) ** 2 + (Y[near] - gy.ravel()[j]) ** 2) / (2 * .2 ** 2)); m = np.median(v); s = 1.4826 * np.median(abs(v - m)) + 1e-9; q = abs(v - m) < 3 * s; P.ravel()[j] = (v[q] * w[q]).sum() / w[q].sum()
        rg = np.hypot(gx, gy); P -= np.median(P[(rg > h - 1.5) & (rg <= h)]); e = Epsf(P, over, h); chi = np.zeros(len(S))
        for k, c in enumerate(st):
            r = e.fit(c - B[k], h + S[k, 0] - R0[k, 0], h + S[k, 1] - R0[k, 1], 2.5, free=True, deg=-1); S[k, 0], S[k, 1] = R0[k, 0] + r['x'] - h, R0[k, 1] + r['y'] - h; F[k] = r['f']; chi[k] = r['q']
        use = chi < np.median(chi) * 3
    r = np.hypot(*np.meshgrid(np.arange(-h + 1, h), np.arange(-h + 1, h))); tot = e(np.arange(-h + 1, h)[None, :] * np.ones((2 * h - 1, 1)), np.arange(-h + 1, h)[:, None] * np.ones((1, 2 * h - 1))); scale = tot[r <= h - 1].sum()
    return Epsf(P / scale, over, h), S, use

class Epsf:
    def __init__(s, P, over, h): s.P, s.o, s.h = P, over, h; s.c = spline_filter(P, 3)
    def __call__(s, dx, dy): dx, dy = np.atleast_1d(dx), np.atleast_1d(dy); return map_coordinates(s.c, [(dy + s.h) * s.o, (dx + s.h) * s.o], order=3, prefilter=False, mode='constant')
    def fit(s, c, x, y, rad=2, free=True, others=(), deg=0, err=None):
        """Fit flux (+ background of degree deg, + neighbours at fixed or free places) in radius rad around (x, y)."""
        yy, xx = np.mgrid[0:c.shape[0], 0:c.shape[1]].astype(float); m = np.hypot(xx - x, yy - y) <= rad + .3; X, Y, V = xx[m], yy[m], c[m]; W = 1 / err[m] if err is not None else np.ones(m.sum())
        def solve(p):
            A = [s(X - p[0], Y - p[1])] + [s(X - a, Y - b) for a, b in np.reshape(p[2:], (-1, 2))] + [(X - x) ** i * (Y - y) ** j for i in range(deg + 1) for j in range(deg + 1 - i)]
            A = np.array(A).T; q = np.linalg.lstsq(A * W[:, None], V * W, rcond=None)[0]; return A, q, (V - A @ q) * W
        p = np.r_[x, y, np.ravel(others)].astype(float)
        if free: p = least_squares(lambda z: solve(z)[2], p, method='lm', diff_step=1e-3).x
        A, q, r = solve(p); dof = max(len(V) - A.shape[1] - (len(p) if free else 0), 1); C = np.linalg.pinv((A * W[:, None]).T @ (A * W[:, None])) * (1 if err is not None else (r ** 2).sum() / dof)
        return dict(x=p[0], y=p[1], f=q[0], e=C[0, 0] ** .5, b=q[1 + len(others)] if deg >= 0 else 0., chi=(r ** 2).sum() / dof, q=np.sqrt((r ** 2).mean()) / max(abs(q[0]), 1e-9), p=p, coef=q)

def deblend(c, e, start, rad, xy, nmax=8, deg=1, nsig=4, noise=None, minsep=1.0):
    """Model the stamp c inside radius rad of xy as stars (free places) + smooth background; add stars at residual peaks while they help."""
    yy, xx = np.mgrid[0:c.shape[0], 0:c.shape[1]].astype(float); m = np.hypot(xx - xy[0], yy - xy[1]) <= rad; X, Y, V = xx[m], yy[m], c[m]; W = 1 / noise[m]
    def solve(p):
        A = np.array([e(X - a, Y - b) for a, b in np.reshape(p, (-1, 2))] + [((X - xy[0]) / rad) ** i * ((Y - xy[1]) / rad) ** j for i in range(deg + 1) for j in range(deg + 1 - i)]).T
        q = np.linalg.lstsq(A * W[:, None], V * W, rcond=None)[0]; return A, q, (V - A @ q) * W
    p = np.ravel(start).astype(float); hist = []
    def go(p):
        r = least_squares(lambda z: solve(z)[2], p, diff_step=1e-3, x_scale=.1, bounds=(p - 1.2, p + 1.2)); return r.x, 2 * r.cost
    p, chi = go(p)
    while len(p) // 2 < nmax:
        A, q, r = solve(p); im = np.zeros(c.shape); im[m] = r / W; iw = np.zeros(c.shape); iw[m] = W ** 2
        best = (0, None)
        for i in np.where(np.hypot(X - xy[0], Y - xy[1]) < rad - .7)[0]:
            if np.min(np.hypot(*(np.reshape(p, (-1, 2)) - [X[i], Y[i]]).T)) < minsep: continue
            t = e(X - X[i], Y - Y[i]); s = (t * r * W).sum() / np.sqrt(((t * W) ** 2).sum())
            if s > best[0]: best = (s, (X[i], Y[i]))
        if best[0] < nsig: break
        p2, chi2 = go(np.r_[p, best[1]]); hist.append((best[0], chi - chi2)); p, chi = p2, chi2
    A, q, r = solve(p); C = np.linalg.inv((A * W[:, None]).T @ (A * W[:, None])); dof = len(V) - len(q) - len(p); mod = np.full(c.shape, np.nan); mod[m] = A @ q; n = len(p) // 2
    return dict(p=p.reshape(-1, 2), f=q[:n], ef=np.sqrt(np.diag(C))[:n], chi=chi, dof=dof, model=mod, bg=q[n:], m=m, hist=hist, Aq=(A, q))
