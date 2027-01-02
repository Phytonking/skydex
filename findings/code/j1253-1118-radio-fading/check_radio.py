#!/usr/bin/env python3
"""Compare the radio source J1253-1118 and its neighbours in two public 1.4 GHz maps.

Reads NVSS (1993-1996) and RACS-mid (2020-2022) as FITS HiPS tiles from the CDS server,
blurs RACS-mid to the 45 arcsec NVSS beam, finds the separate NVSS sources above 15 mJy
within 1.5 degrees, and prints each RACS-mid to NVSS ratio divided by the median.
Writes neighbours.csv and map_values.csv. Needs numpy, scipy, astropy, astropy-healpix.
"""
import csv, io, os, urllib.request
import numpy as np
import astropy.units as u
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy_healpix import HEALPix
from scipy.ndimage import gaussian_filter, label, maximum_position

RA, DEC = 193.450693, -11.307996
HALF, STEP, LIMIT = 5400, 6.0, 15.0        # arcsec, arcsec per pixel, mJy/beam
BASE = "https://alasky.cds.unistra.fr/"
MAPS = {"NVSS 1.4 GHz (1993-1996)": ("NVSS/intensity", 5),
        "RACS-low 0.8875 GHz (2019-2020)": ("CASDA/CSIRO_P_RACS_low_I", 7),
        "RACS-mid 1.3675 GHz (2020-2022)": ("CASDA/CSIRO_P_RACS_mid_I", 7)}
HERE = os.path.dirname(os.path.abspath(__file__))

def bits(p, shift):
    return sum(((p >> (2 * b + shift)) & 1) << b for b in range(9))

def cutout(name, half, step):
    """Map values (mJy/beam) on a square grid centred on the source."""
    path, order = MAPS[name]
    n = int(half // step)
    off = np.arange(-n, n + 1) * step
    x, y = np.meshgrid(-off, off)
    sky = SkyCoord(RA * u.deg, DEC * u.deg).spherical_offsets_by(x * u.arcsec, y * u.arcsec)
    pix = HEALPix(2**order * 512, order="nested").lonlat_to_healpix(sky.ra, sky.dec)
    tile, sub = pix >> 18, pix & (4**9 - 1)
    out = np.full(pix.shape, np.nan)
    for t in np.unique(tile):
        url = f"{BASE}{path}/Norder{order}/Dir{t // 10000 * 10000}/Npix{t}.fits"
        with urllib.request.urlopen(url, timeout=90) as r:
            d = fits.open(io.BytesIO(r.read()), ignore_missing_end=True)[0].data.astype(float)
        m = tile == t
        out[m] = d[511 - bits(sub[m], 0), bits(sub[m], 1)] * 1e3
    return out

rows = []
for name in MAPS:
    d = cutout(name, 120, 2.0)
    c = len(d) // 2
    noise = 1.4826 * np.nanmedian(np.abs(d - np.nanmedian(d)))
    rows.append([name, round(np.nanmax(d[c-4:c+5, c-4:c+5]), 2), round(noise, 2)])
    print("%-34s peak %6.2f mJy/beam   local noise %5.2f" % tuple(rows[-1]))
with open(os.path.join(HERE, "map_values.csv"), "w", newline="") as f:
    csv.writer(f).writerows([["survey", "peak_mJy_beam", "local_noise_mJy_beam"], *rows])

old, new = (cutout(k, HALF, STEP) for k in (list(MAPS)[0], list(MAPS)[2]))
ok = np.isfinite(new)
s = np.sqrt(45**2 - 11**2) / 2.3548 / STEP
new = gaussian_filter(np.nan_to_num(new), s) / np.maximum(gaussian_filter(ok.astype(float), s), 0.5)
c = len(old) // 2
yy, xx = np.indices(old.shape)
dist = np.hypot(xx - c, yy - c) * STEP
lab, k = label(np.nan_to_num(old) > LIMIT / 2)
found = []
for y, x in maximum_position(np.nan_to_num(old), lab, range(1, k + 1)):
    box = np.s_[max(0, y-3):y+4, max(0, x-3):x+4]
    if old[y, x] >= LIMIT and 60 <= dist[y, x] <= HALF and ok[box].all():
        p = SkyCoord(RA * u.deg, DEC * u.deg).spherical_offsets_by((c - x) * STEP * u.arcsec, (y - c) * STEP * u.arcsec)
        found.append((p.ra.deg, p.dec.deg, old[y, x], new[box].max() / old[y, x]))
ratio = np.array([f[3] for f in found])
med = np.median(ratio)
box = np.s_[c-3:c+4, c-3:c+4]
mine = new[box].max() / np.nanmax(old[box]) / med
ratio = ratio / med
with open(os.path.join(HERE, "neighbours.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ra_deg", "dec_deg", "nvss_peak_mJy_beam", "ratio_over_median"])
    w.writerow([RA, DEC, round(float(np.nanmax(old[box])), 2), round(float(mine), 3)])
    w.writerows([round(a, 4), round(d, 4), round(float(b), 2), round(float(q), 3)] for (a, d, b, _), q in zip(found, ratio))
print(f"{len(ratio)} other sources: scatter {1.4826*np.median(abs(ratio-1)):.3f}, min {ratio.min():.2f}, max {ratio.max():.2f}")
print(f"J1253-1118: {mine:.3f}")
