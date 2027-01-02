"""Rebuild the display stacks at a fixed prediction from the 74 usable test images.

Use public raw, unbinned VST/OmegaCAM exposures in a directory of your
choice as DP_ID.fits or DP_ID.fits.fz (':' may be replaced with '_').
Example: python stacks.py eso_raw --out my-stacks
Needs Python 3.10+, astropy, numpy, scipy, Pillow. No network calls.
These direct images are a separate diagnostic from the difference scores.
The linear maps in exposures.csv are local derivatives at each frozen
topocentric prediction. Pixel indices are zero based, before overscan removal.
"""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.ndimage import map_coordinates
from PIL import Image

ROOT = Path(__file__).resolve().parent


def load_frame(directory, row):
    from astropy.io import fits
    dp = row['dp_id']
    path = next((directory / (name + suffix)
                 for name in (dp, dp.replace(':', '_'))
                 for suffix in ('.fits', '.fits.fz', '.fits.gz')
                 if (directory / (name + suffix)).is_file()), None)
    if not path:
        raise FileNotFoundError('Missing exposure ' + dp)
    with fits.open(path, memmap=False, uint=True) as f:
        data = f['ESO_CCD_#' + row['ccd']].data
        if data.shape != (4200, 2144):
            raise ValueError('Requires the untrimmed OmegaCAM extension')
        return data.copy()


def stamp(frame, r):
    # Sky grid at 0.1 arcsec per sample. Top is north. Left is east.
    n, e = np.mgrid[60:-61:-1, 60:-61:-1] / 10.
    x, y, xe, xn, ye, yn = [float(r[k]) for k in
                            ('x0', 'y0', 'dx_de', 'dx_dn', 'dy_de', 'dy_dn')]
    px, py = x + e*xe + n*xn, y + e*ye + n*yn
    patch = map_coordinates(frame, [py, px], order=1, output=np.float64,
                            mode='constant', cval=np.nan)
    good = ((px > 78) & (px < 2065) & (py > 68) & (py < 4130)
            & (patch > 0) & (patch < 54000))
    sky = patch[good & (np.hypot(e, n) >= 3.)]
    assert len(sky) > 500
    background = np.median(sky)
    noise = 1.482602 * np.median(abs(sky - background))
    assert noise > 0
    return np.where(good, np.clip((patch-background)/noise, -5., 5.), np.nan)


def combine(images):
    n = np.sum(np.isfinite(images), axis=0)
    return np.nansum(images, axis=0)/np.maximum(1, n)


def render(z, output):
    n, e = np.mgrid[-60:61, -60:61] / 10.
    back = z[np.hypot(n, e) >= 3.]
    m = np.median(back)
    s = 1.482602*np.median(abs(back - m))
    # Same display transfer in sky-noise units for each panel.
    v = np.arcsinh(np.maximum((z-m)/s + 2.25, 0.) / 3.) / np.arcsinh(14./3.)
    pix = np.uint8(np.rint(255.*np.clip(v, 0, 1)))
    Image.fromarray(pix).resize((512, 512), Image.Resampling.BILINEAR).save(
        output, quality=89, method=6)


def run(table, reader, out):
    out.mkdir(exist_ok=True, parents=True)
    selected = [r for r in table if r['sample'] == 'test' and r['use'] == '1']
    assert len(selected) == 74
    ims = np.stack([stamp(reader(r), r) for r in selected])
    band = np.array([r['band'] for r in selected])
    date = np.array([r['dp_id'][6:16] for r in selected])
    for name, subset in [('seven-dates', np.ones(len(date), bool)),
                         ('g', band == 'g'), ('r', band == 'r'),
                         ('apr28', date == '2025-04-28')]:
        z = combine(ims[subset])
        print(name, int(subset.sum()), 'frames')
        render(z, out / (name + '.webp'))


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('directory', type=Path)
    cli.add_argument('--out', type=Path, default=Path('rebuilt'))
    args = cli.parse_args()
    with (ROOT / 'exposures.csv').open(encoding='utf-8', newline='') as f:
        run(list(csv.DictReader(f)), lambda r: load_frame(args.directory, r), args.out)
