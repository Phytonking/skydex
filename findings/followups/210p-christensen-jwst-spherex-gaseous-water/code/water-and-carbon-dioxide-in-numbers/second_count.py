"""A second agent's own count from Webb's public cubes: 210P, 238P and 22P. Shares no code with the other two programs.
1. Carbon dioxide for 100 molecules of water, with 18 ways to draw the smooth light under the band, and with planted carbon dioxide -> second-count.csv
2. The light of the water at 210P with this Skydex page's own recipe (printed only)
Needs numpy, astropy and six files in one folder, from https://stpubdata.s3.amazonaws.com/jwst/public/jwPPPPP/L3/t/oNNN/ (names in COMETS). run: python second_count.py FOLDER"""
import csv, glob, os, sys, warnings
import numpy as np
from astropy.io import fits

warnings.filterwarnings("ignore")
LIGHT, PLANCK, AU = 299792458.0, 6.62607e-34, 1.495978707e11
COMETS = {  # pointing at the comet, empty pointing, distance from the Sun and from Webb (au)
    "210P": ("jw12499-o002", "jw12499-o001", 1.608, 1.247),
    "238P": ("jw01252-o006", "jw01252-o007", 2.428, 2.091),
    "22P": ("jw01252-o001", "jw01252-o002", 2.183, 1.421)}


def load(folder, name):
    with fits.open(glob.glob("%s/*%s*prism*s3d.fits" % (folder, name))[0]) as f:
        cube, head = f["SCI"].data.astype(float), f["SCI"].header
        cube[(f["DQ"].data & 1) > 0] = np.nan
        cube[f["WMAP"].data == 0] = np.nan
        return cube, head["CRVAL3"] + head["CDELT3"] * (np.arange(len(cube)) + 1 - head["CRPIX3"]), head["PIXAR_SR"]


def light_in_circles(folder, on, off, circles):
    """jansky in circles around the middle of the dust's light; pixels are 0.1 arcseconds wide"""
    cube, color, area = load(folder, on)
    empty = np.nanmedian(load(folder, off)[0].reshape(len(cube), -1), 1)
    dust = np.nan_to_num(np.nanmedian(cube[(color > 3.0) & (color < 3.6) | (color > 2.3) & (color < 2.5)], 0))
    ny, nx = dust.shape
    y, x = np.mgrid[:ny, :nx]
    j, i = divmod(int(np.where(np.hypot(y - ny / 2, x - nx / 2) < 17, dust, 0).argmax()), nx)
    near = np.hypot(y - j, x - i) < 3
    weight = (dust - dust[near].min()) * near
    cy, cx = (weight * y).sum() / weight.sum(), (weight * x).sum() / weight.sum()
    clean, out = cube - empty[:, None, None], []
    for r in circles:
        share = sum((np.hypot(y + a - cy, x + b - cx) * 0.1 <= r) for a in np.linspace(-.4, .4, 5) for b in np.linspace(-.4, .4, 5)) / 25.0
        seen = (np.isfinite(clean) * share).sum((1, 2))
        out.append(np.nansum(clean * share, (1, 2)) * share.sum() / np.where(seen > 0, seen, np.nan) * area * 1e6)
    return color, out


def molecules(circle, d, r, life):
    """molecules in the circle when one a second leaves the nucleus, straight flight at 0.8 km/s over the root of r"""
    v = 800 / r ** .5
    reach, radius = v * life * r * r, circle / 206264.8 * d * AU
    z = np.concatenate([-np.logspace(0, 10.5, 3000)[::-1], np.logspace(0, 10.5, 3000)])
    total = 0
    for q in (np.arange(3000) + .5)[::10] / 3000 * radius:
        away = np.hypot(q, z)
        total += np.trapezoid(np.exp(-away / reach) / (4 * np.pi * away ** 2 * v), z) * 2 * np.pi * q * radius / 300
    return total


def band(color, s, low, high, left, right, degree):
    """W/m2 between two colors, above a curve through the light on both sides"""
    m = ((color > left[0]) & (color < left[1]) | (color > right[0]) & (color < right[1])) & np.isfinite(s)
    middle, w = (low + high) / 2, (color >= low) & (color <= high)
    rest = s[w] - np.polyval(np.polyfit(color[m] - middle, s[m], degree), color[w] - middle)
    return np.nansum(rest * 1e-26 * LIGHT / (color[w] * 1e-6) ** 2 * np.median(np.diff(color)) * 1e-6)


def to_rate(watt, d, r, cloud, glow, color):
    return watt * 4 * np.pi * (d * AU) ** 2 / (cloud * glow / r ** 2 * PLANCK * LIGHT / (color * 1e-6))


if __name__ == "__main__":
    folder = sys.argv[1]
    here = os.path.dirname(os.path.abspath(__file__))
    out = csv.writer(open(os.path.join(here, "second-count.csv"), "w", newline=""))
    out.writerow(["comet", "circle_arcsec", "planted_per_100", "band_from", "band_to", "side_width", "curve_degree", "carbon_dioxide_per_100_water", "error"])
    shifts = np.r_[-.7:-.18:.03, .13:.3:.03]            # the same sum at other colors gives the error
    for comet, (on, off, r, d) in COMETS.items():
        color, light = light_in_circles(folder, on, off, (.3, 1.0))
        step = np.median(np.diff(color))
        for circle, s in zip((.3, 1.0), light):
            k1, k2 = molecules(circle, d, r, 83000.), molecules(circle, d, r, 5e5)
            water = to_rate(band(color, s, 2.60, 2.76, (2.45, 2.57), (2.80, 2.92), 1), d, r, k1, 3.2e-4, 2.68)
            shape = np.exp(-.5 * ((color - 4.243) / .016) ** 2) + np.exp(-.5 * ((color - 4.277) / .016) ** 2)
            one = to_rate((shape * 1e-26 * LIGHT / (color * 1e-6) ** 2 * step * 1e-6).sum(), d, r, k2, 2.6e-3, 4.26)
            for plant in (0, .25, .5, 1, 2) if comet == "210P" else (0,):
                t = s + shape * plant / 100 * water / one
                for low, high in ((4.22, 4.30), (4.21, 4.31), (4.20, 4.32)):
                    for side in (.10, .15, .22):
                        for degree in (1, 2) if plant == 0 else (2,):
                            f = lambda q: band(color, t, low + q, high + q, (low - side + q - .005, low + q - .005), (high + q + .005, high + side + q + .005), degree)
                            v, e = (100 * to_rate(z, d, r, k2, 2.6e-3, 4.26) / water for z in (f(0), np.std([f(q) for q in shifts])))
                            out.writerow([comet, circle, plant, low, high, side, degree, "%.4f" % v, "%.4f" % e])
            print("%s, circle %.1f: water %.2f kg/s" % (comet, circle, water * 18.015 * 1.66054e-27))
    # the page's recipe (its REPORT.md): brightest pixel, 29 pixels, sky from a ring of 0.7 to 1.1 arcseconds, curve of second degree from 2.485 to 2.88
    cube, color, area = load(folder, "jw12499-o002")
    empty = np.nanmedian(load(folder, "jw12499-o001")[0].reshape(len(cube), -1), 1)
    y, x = np.mgrid[:cube.shape[1], :cube.shape[2]]
    dust = np.nan_to_num(np.nanmedian(cube[(color > 1.5) & (color < 2.45)], 0))
    j, i = divmod(int(np.where(np.hypot(y - 26, x - 26) < 15, dust, 0).argmax()), dust.shape[1])
    away = np.hypot(y - j, x - i)
    for name, sky in (("sky from the ring", np.nanmedian(cube[:, (away >= 7) & (away <= 11)], 1)), ("sky from the empty pointing", empty)):
        s = np.nansum((cube - sky[:, None, None]) * (away <= 3), (1, 2)) * area * 1e6
        for words, left, right, degree in (("second degree, 2.485 to 2.88", (2.48, 2.58), (2.78, 2.882), 2), ("second degree, 2.45 to 2.92", (2.45, 2.58), (2.78, 2.92), 2), ("straight line, 2.45 to 2.92", (2.45, 2.57), (2.80, 2.92), 1)):
            print("210P, %d pixels, %s, %s: %.3e W/m2 from 2.60 to 2.76 micrometers" % ((away <= 3).sum(), name, words, band(color, s, 2.60, 2.76, left, right, degree)))
