#!/usr/bin/env python3
"""Draws the cutout and the four-panel strip from cutouts_grid.csv. No network access. Needs numpy and Pillow.

    python3 -I make_figures.py [output folder]

Pixels are shown as measured, enlarged without smoothing; a pixel with no data stays black. North is up (to 0.6 degrees), east is left.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
FID = "roman-bulge-j175038-301638-microlensing"


def output_folder():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    for p in (HERE.parent / "assets", HERE.parent.parent / "assets" / FID):
        if p.is_dir():
            return p
    return HERE


def grids():
    with open(HERE / "cutouts_grid.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    n = max(int(r["x_px"]) for r in rows)
    out = {k: np.full((2 * n + 1, 2 * n + 1), np.nan) for k in rows[0] if k not in ("x_px", "y_px")}
    for r in rows:
        for k in out:
            if r[k]:
                out[k][int(r["y_px"]) + n, int(r["x_px"]) + n] = float(r[k])
    return out, n


def frame_scale(tag):
    """Flux scale of a Level-3 image relative to 2026-10-07/08, from the comparison stars."""
    with open(HERE / "comparison_stars.csv", newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["level"] == "L3" and r["filter"] == "F213" and r["f25_njy"]]
    with open(HERE / "roman_l3_photometry.csv", newline="", encoding="utf-8") as f:
        mjd = {r["frame"]: float(r["mjd_mid"]) for r in csv.DictReader(f)}
    want = {"F213_0930": 61313, "F213_1008": 61321, "F213_1019": 61332}
    get = lambda d: {r["star"]: float(r["f25_njy"]) for r in rows if int(mjd[r["frame"]]) == d}
    a, b = get(want[tag]), get(61321)
    return float(np.median([a[s] / b[s] for s in a if s in b]))


def stretch(a, lo, hi, soft=12.0):
    return np.clip(np.arcsinh(np.clip((a - lo) / (hi - lo), 0, None) * soft) / np.arcsinh(soft), 0, 1)


def image(x, size):
    a = np.where(np.isfinite(x), x, 0)[::-1]
    return Image.fromarray((a * 255).round().astype(np.uint8)).resize((a.shape[1] * size, a.shape[0] * size), Image.NEAREST)


def main():
    out = output_folder()
    g, n = grids()
    a = g["F213_1019"][n - 54:n + 55, n - 54:n + 55]                    # 109 pixels of 0.055 arcsec = 6.0 arcsec
    im = image(stretch(a, np.nanpercentile(a, 5), np.nanmax(a[50:59, 50:59])), 6)
    im.save(out / f"{FID}.webp", quality=88, method=6)
    p = {k: g[k][n - 27:n + 28, n - 27:n + 28] / frame_scale(k) for k in ("F213_0930", "F213_1008", "F213_1019")}   # 55 pixels = 3.0 arcsec
    p = {k: v - np.nanpercentile(v, 15) for k, v in p.items()}
    hi = np.nanmax(p["F213_1019"][23:32, 23:32])
    tiles = [stretch(v, 0, hi) for v in p.values()]
    d = p["F213_1019"] - p["F213_0930"]
    tiles.append(np.clip(0.5 + d / (1.2 * np.nanmax(d[23:32, 23:32])), 0, 1))
    ims = [image(t, 6) for t in tiles]
    w = ims[0].width
    strip = Image.new("L", (4 * w + 3 * 8, w), 255)
    for i, t in enumerate(ims):
        strip.paste(t, (i * (w + 8), 0))
    strip.save(out / f"{FID}-dates.webp", quality=85, method=6)
    for q in (f"{FID}.webp", f"{FID}-dates.webp"):
        print(q, (out / q).stat().st_size, "bytes")


if __name__ == "__main__":
    main()
