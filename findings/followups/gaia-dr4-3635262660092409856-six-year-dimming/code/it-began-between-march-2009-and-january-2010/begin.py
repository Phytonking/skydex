"""begin.py : when did the red dwarf Gaia DR4 3635262660092409856 begin to fade? Brightness in the public pictures of the asteroid survey Spacewatch, 2003 to 2015.
  python3 begin.py load    loads small cutouts (addresses from the CATCH service, file pictures.csv) into cut/, one at a time, 5 seconds apart
  python3 begin.py         measures them and prints one line per night (also nights_again.csv)
Needs numpy, scipy, astropy. neighbors.csv = Pan-STARRS DR1 stars around the red dwarf (r below 18).
Way: stars found by the picture's own sky coordinates, round opening of 1.5 star widths, sky from a ring of 10 to 16 pixels. Comparison stars: within 1.5 mag of the red dwarf, no listed star within 8 arcsec. Each is compared with its own middle over all pictures; the middle of these differences is the picture's zero point. At least three comparison stars."""
import sys, os, csv, time, datetime, itertools, urllib.request, warnings, numpy as np
from astropy.io import fits; from astropy.wcs import WCS; warnings.filterwarnings('ignore')
PIC = list(csv.DictReader(open('pictures.csv'))); RA, DE = 200.505023, -5.131077
if sys.argv[1:] == ['load']:
    os.makedirs('cut', exist_ok=True)
    for p in PIC:
        f = 'cut/%s.fits' % p['mjd']
        if os.path.exists(f): continue
        try: b = urllib.request.urlopen(urllib.request.Request(p['address'], headers={'User-Agent': 'catalog-check/1.0'}), timeout=60).read(); open(f, 'wb').write(b); print(p['mjd'], len(b))
        except Exception as e:
            print(p['mjd'], e)
            if getattr(e, 'code', 0) in (401, 403, 429): sys.exit('the server refuses: stop')
        time.sleep(5)
    sys.exit()
T = np.array([[float(r[k]) for k in ('ra', 'dec', 'r')] for r in csv.DictReader(open('neighbors.csv'))]); dist = lambda a, b: np.hypot((T[:, 0] - a) * np.cos(np.radians(DE)), T[:, 1] - b) * 3600
me = int(np.argmin(dist(RA, DE))); lone = np.array([np.sort(dist(*t[:2]))[1] > 8 for t in T]); use = np.where(lone & (np.abs(T[:, 2] - T[me, 2]) < 1.5))[0]
def measure(f):
    """-2.5 log light of every usable star in one picture (nan = not in it), or None"""
    h = fits.open(f)[0]; a = h.data.astype(float); ny, nx = a.shape; n = fits.Header()
    for c in h.header.cards:
        if c.keyword.startswith(('CTYPE', 'CRVAL', 'CRPIX', 'CD1_', 'CD2_', 'PV1_', 'PV2_')): n[c.keyword] = c.value
    x, y = WCS(n).all_world2pix(T[:, 0], T[:, 1], 0, quiet=True); yy, xx = np.mgrid[-17:18, -17:18]; g = np.arange(-4, 5); m = np.full(len(T), np.nan); S = {}
    for i in np.where(lone)[0]:
        u, v = x[i], y[i]
        if not (18 < u < nx - 19 and 18 < v < ny - 19): continue
        for _ in range(4):
            X, Y = int(round(u)), int(round(v))
            if not (18 <= X < nx - 18 and 18 <= Y < ny - 18): break
            b = a[Y - 17:Y + 18, X - 17:X + 18]; z = np.clip(b[13:22, 13:22] - np.median(b[np.hypot(xx, yy) > 10]), 0, None); z[z < .1 * z.max()] = 0; u, v = X + z.sum(0) @ g / z.sum(), Y + z.sum(1) @ g / z.sum()
        else:
            if np.hypot(u - x[i], v - y[i]) > 2.5: continue
            X, Y = int(round(u)), int(round(v))
            if not (18 <= X < nx - 18 and 18 <= Y < ny - 18): continue
            b = a[Y - 17:Y + 18, X - 17:X + 18]; r = np.hypot(xx - (u - X), yy - (v - Y)); q = b[(r > 10) & (r < 16)]; q = q[np.abs(q - np.median(q)) < 3 * 1.48 * np.median(np.abs(q - np.median(q)))]; S[i] = (b - q.mean(), r, b[r < 3].max())
    w = []
    for i, (b, r, top) in S.items():
        if T[i, 2] < 16.5: k = np.argsort(r.ravel()); c = np.cumsum(b.ravel()[k]); w.append(2 * r.ravel()[k][np.argmax(c > c[np.searchsorted(r.ravel()[k], 7)] / 2)])
    if len(w) < 3: return None
    ap = max(2.5, 1.5 * np.median(w)); full = .8 * h.header.get('SATURATE', 1e9)
    for i, (b, r, top) in S.items():
        L = (b * np.clip(ap - r + .5, 0, 1)).sum()
        if i in use and top < full and L > 0: m[i] = -2.5 * np.log10(L)
    return m
M, D = [], []
for p in PIC:
    f = 'cut/%s.fits' % p['mjd']; m = measure(f) if os.path.exists(f) else None
    if m is not None and np.isfinite(m[me]): M.append(m); D.append(float(p['mjd']))
M, D = np.array(M), np.array(D); C = [i for i in use if i != me and np.isfinite(M[:, i]).sum() >= 15]; core = [i for i in C if np.isfinite(M[:, i]).mean() > .5]; ref = np.nanmedian(M[:, core] - np.nanmedian(M[:, core], 1)[:, None], 0)
for _ in range(5): zero = np.nanmedian(M[:, core] - ref, 1); ref = np.nanmedian(M[:, core] - zero[:, None], 0)
R = np.nanmedian(M[:, C] - zero[:, None], 0); d = M[:, C] - R; n = np.isfinite(d).sum(1); z = np.nanmedian(d, 1); v = M[:, me] - z; ok = n >= 3; v -= np.median(v[ok & (D < 54910)]); three = [np.median(q) - np.median(r) for r in (d[k][np.isfinite(d[k])] for k in np.where(n >= 6)[0]) for q in itertools.combinations(r, 3)]
print('%d pictures of %d measured, %d comparison stars. Test: any three comparison stars instead of all change a value by less than %.3f mag in 68 and %.3f in 95 of 100 cases' % (ok.sum(), len(PIC), len(C), *np.percentile(np.abs(three), [68, 95])))
for j, i in enumerate(C):      # the same for every comparison star, without itself
    o = [k for k in range(len(C)) if k != j]; e = d[:, j] - np.nanmedian(d[:, o], 1); g = np.isfinite(e) & (np.isfinite(d[:, o]).sum(1) >= 3); q = [np.median(e[g & (D.astype(int) == t)]) for t in sorted(set(D[g].astype(int)))]; print('comparison star at %.5f %.5f, r %.2f: %d nights, 68 of 100 within %.3f, largest %.3f' % (*T[i], len(q), np.percentile(np.abs(q), 68), np.abs(q).max()))
out = ['night,mjd,pictures,comparison stars,mag fainter than the middle of 2003 to March 2009,largest minus smallest picture']
for t in sorted(set(D[ok].astype(int))): k = ok & (D.astype(int) == t); out.append('%s,%d,%d,%d,%.3f,%.3f' % (datetime.date(1858, 11, 17) + datetime.timedelta(days=int(t)), t, k.sum(), np.median(n[k]), np.median(v[k]), np.ptp(v[k])))
open('nights_again.csv', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
# the two nights of 2010 against one neighbor alone, each time minus the middle of this difference up to March 2009: is it color, air or filter? (the red dwarf and a neighbor of its own color go through them alike)
col = np.array([float(r['g']) - float(r['i']) for r in csv.DictReader(open('neighbors.csv'))]); print('the red dwarf has g-i %.2f. Against one neighbor alone:' % col[me])
for i in C:
    q = M[:, me] - M[:, i]; b = (D < 54910) & np.isfinite(q); k = (D > 55197) & (D < 55562) & np.isfinite(q)
    if k.any(): print('neighbor r %.2f, g-i %.2f: before, scatter %.3f in %d pictures;' % (T[i, 2], col[i], 1.48 * np.median(np.abs(q[b] - np.median(q[b]))), b.sum()), ', '.join('%.3f: %+.3f' % (D[j], q[j] - np.median(q[b])) for j in np.where(k)[0]))
