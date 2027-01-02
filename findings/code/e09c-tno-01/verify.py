"""Numerical checks on derived measurements, without any network or raw data.

Run python verify.py with Python 3.10+ and NumPy. See stacks.py for an
independent check on the raw science pixels. No orbit search is performed.
"""
from pathlib import Path
from collections import Counter
import csv

import numpy as np

ROOT = Path(__file__).resolve().parent
ARCSEC = 648000 / np.pi
SPEED = 299792.458 * 86400 / 149597870.7  # au/day


def load(name):
    with (ROOT / name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def vals(rows, key):
    return np.array([float(row[key] or 'nan') for row in rows])


def unit(ra, dec):
    a, b = np.radians(ra), np.radians(dec)
    return np.column_stack([np.cos(a)*np.cos(b), np.sin(a)*np.cos(b), np.sin(b)])


def tangent(q):
    # Reference direction merely specifies the tangent-plane chart.
    pole = unit([201.200714], [-17.188892])[0]
    east = np.cross([0, 0, 1], pole)
    east /= np.linalg.norm(east)
    north = np.cross(pole, east)
    return ARCSEC * np.column_stack((q @ east, q @ north)) / (q @ pole)[:, None]


def project(orb, t, obs):
    # Independent Kepler solution from mean ecliptic J2000 elements.
    # obs = station at reception minus Sun at emission (ICRS axes, au).
    # Sun evaluated at the first example's emission epoch for each exposure.
    # Reusing this small solar displacement for the second changes the
    # projected result by less than 0.001 arcsec over this arc.
    a, e = orb['a'], orb['e']
    i, node, peri = np.radians([orb['i'], orb['node'], orb['peri']])
    p = np.array([np.cos(node), np.sin(node), 0.])
    q = np.array([-np.sin(node)*np.cos(i), np.cos(node)*np.cos(i), np.sin(i)])
    u = p*np.cos(peri) + q*np.sin(peri)
    v = q*np.cos(peri) - p*np.sin(peri)
    eps = np.radians(23.439291111)
    equator = np.array([[1, 0, 0], [0, np.cos(eps), np.sin(eps)],
                        [0, -np.sin(eps), np.cos(eps)]])
    delay = np.zeros_like(t)
    for _ in range(5):
        m = np.radians(orb['M0'] + orb['n'] * (t - orb['epoch'] - delay))
        E = m.copy()
        for _ in range(12):
            E -= (E-e*np.sin(E)-m)/(1-e*np.cos(E))
        xyz = a * (np.outer(np.cos(E)-e, u) +
                   np.outer(np.sqrt(1-e**2)*np.sin(E), v))
        rel = xyz @ equator - obs
        delay = np.linalg.norm(rel, axis=1)/SPEED
    return tangent(rel)


def photometry(sample):
    f = vals(sample, 'flux25')
    err = vals(sample, 'sky_scale')
    mu = np.median(f)
    for _ in range(30):
        w = 1/(err**2 * np.maximum(1., abs((f-mu)/err)/2.5))
        mu = (w @ f)/w.sum()
    return mu


def rank(c, v, expected):
    assert abs(c[0] - v) < 2.e-6
    n = int(np.isfinite(c[1:]).sum())
    k = int((c[1:] >= c[0]).sum())
    assert (k, n) == expected
    print('  at least as high:', k, '/', n, 'local rank', (k+1)/(n+1))


def check():
    exp = load('exposures.csv')
    days = load('positions.csv')
    control = load('background.csv')
    p = load('examples.csv')
    assert len({r['dp_id'] for r in exp}) == len(exp) == 120
    assert Counter(r['sample'] for r in exp) == dict(reference=31, test=88, extra=1)
    assert Counter(r['band'] for r in exp) == dict(g=60, r=60)
    assert len(days) == 7 and len(p) == 2 and len(control) == 16385
    assert np.array_equal(vals(control, 'offset'), np.arange(len(control)))
    usable = [r for r in exp if r['use'] == '1']
    test = [r for r in usable if r['sample'] == 'test']
    assert len(usable) == 105 and len(test) == 74
    print('Span of archive midpoints (d):', round(np.ptp(vals(exp, 'mjd_utc')), 8))
    assert sum(float(r['test_score']) > 0 for r in test) == 73
    mjd = vals(exp, 'mjd_utc')
    z = tangent(unit(vals(days, 'ra_deg'), vals(days, 'dec_deg')))
    w = np.zeros((len(days), len(exp)))
    means = []
    for j, d in enumerate(days):
        on_day = [r for r in test if r['dp_id'][6:16] == d['utc_date']]
        scores = vals(on_day, 'test_score')
        assert len(scores) == int(d['test_n'])
        assert (scores > 0).sum() == int(d['test_positive'])
        means.append(np.clip(scores, -6., 6.).mean())
        if d['utc_date'] == '2025-04-28':
            print('April 28 test')
            rank(vals(control, 'apr28'), means[-1], (42, 16384))
        w[j] = [float(r['weight']) if r['dp_id'][6:16] == d['utc_date']
                else 0. for r in exp]
        assert abs(w[j].sum()-1.) < 1e-9
        assert (w[j] > 0).sum() == int(d['n_used'])
        assert abs(w[j] @ mjd - float(d['mjd_utc'])) < 2.e-9
    assert min(means) > 0
    print('Seven dates, equally weighted')
    rank(vals(control, 'seven_dates'), np.mean(means), (0, 12644))
    for b in ('g', 'r'):
        a = [r for r in usable if r['band'] == b]
        f = photometry(a)
        dates = sorted({r['dp_id'][6:16] for r in a})
        loo = [photometry([r for r in a if r['dp_id'][6:16] != d]) for d in dates]
        spread = np.std(loo)*np.sqrt(len(dates)-1)
        print(b, 'approx mag %.3f, date jackknife %.3f' %
              (25-2.5*np.log10(f), 2.5/np.log(10)*spread/f))
    xyz = np.column_stack([vals(exp, k) for k in ('obs_x', 'obs_y', 'obs_z')])
    for record in p:
        el = {k: float(v) for k, v in record.items()}
        assert abs(el['a']*(1-el['e']) - el['q_au']) < 1e-8
        residual = w @ project(el, vals(exp, 'jd_tdb'), xyz) - z
        rms = np.sqrt(np.mean(np.sum(residual**2, axis=1)))
        assert abs(el['rms_arcsec'] - rms) < .001
        print('radial rate %+.2f au/yr, q %.2f au, RMS %.4f arcsec' %
              (el['radial_au_year'], el['q_au'], rms))
    print('Closest nominal SkyBoT match (arcsec):', min(vals(days, 'separation_arcsec')))


if __name__ == '__main__':
    check()
