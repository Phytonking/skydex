"""Recompute every headline number from the measurements, saved draws and saved control fits. No sampling."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.time import Time
import fit_triple as f

R = Path(__file__).resolve().parent
KMS = 149597870.7 / 86400
LIGHT = 499.004784 / 86400   # days per AU
LAST = 5955                  # last primary cycle looked at, just after the end of 2029
N_DRAWS = 64                 # posterior draws per ensemble in the spreads
IX = f.IX
JITTERS = ('jitter_min', 'sector_min', 'split_min')


def vector(d):
    """Sampled parameters from a saved draw. Angles go back into the prior's ranges, because the run stored them unwrapped."""
    p = np.array([d[k] for k in f.names], float)
    for k, low in (('Omega_fold', 198.), ('lambda_mid', 5.), ('dnode', -180.)):
        p[IX[k]] = low + (p[IX[k]] - low) % 360
    return p


def count(h):
    """Cycle number. Even half-cycles are primaries, odd ones secondaries."""
    h = np.asarray(h)
    return h // 2 + (h % 2) * f.PHASE


def predict(p, halfcycles, accurate=False):
    """The fit's own eclipse integration for any half-cycles: times in days from T, without clock terms."""
    keep = {k: getattr(f, k) for k in ('tg', 'u', 'v', 'cycles', 'sec', 'obs')}
    h = np.asarray(halfcycles)
    try:
        f.tg, f.u, f.v = np.array([]), np.array([]), np.array([])
        f.cycles, f.sec, f.obs = h, h % 2, np.zeros(len(h))
        return f.orbit(p, accurate)[1]
    finally:
        for k, x in keep.items():
            setattr(f, k, x)


def plain_fit(y):
    """Least squares for epoch, period and secondary offset with the formal errors only. Minutes in."""
    w = 1 / f.errt
    b = np.linalg.lstsq(f.norm_t * w[:, None], y * w, rcond=None)[0]
    r = y - f.norm_t @ b
    return dict(chi2=float(np.sum((r * w)**2)), rms_s=float(60 * np.mean(r * r)**.5), coefficients=b.tolist()), r


def outer(p, t):
    """Kepler outer orbit at days from T: receding position (AU) and velocity (km/s) of star C relative to the pair's centre."""
    po, e, w, _, M0 = f.elements(p)
    w = np.radians(w)
    a = (p[:3].sum() * (po / 365.2568983)**2)**(1 / 3)
    M = M0 + 2 * np.pi * (np.asarray(t) + f.T - f.TMID) / po
    E = M + e * np.sin(M)
    for _ in range(30):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    s = np.sin(np.radians(p[IX['i_out']]))
    z = a * (1 - e * np.cos(E)) * np.sin(nu + w) * s
    return z, 2 * np.pi * a * s / po / np.sqrt(1 - e * e) * (np.cos(nu + w) + e * np.cos(w)) * KMS


def light_time_only(p, h):
    """Eclipse times with fixed orbits: the third star only moves the pair nearer and farther."""
    t = count(h) * f.P
    return t - p[2] / p[:3].sum() * outer(p, t)[0] * LIGHT


def velocities(p, btjd):
    """Predicted receding velocities of star C and of the pair's centre, km/s."""
    v = outer(p, np.asarray(btjd) - f.T)[1]
    m = p[:3].sum()
    return v * (p[0] + p[1]) / m, -v * p[2] / m


def split(p, sky, mids):
    """ln L of times and sky, and ln prior. The sum, with the small Jacobian term, is the quantity the sampler used."""
    ct, chi, _, _ = f.timing_cost(mids, *[p[IX[k]] for k in JITTERS])
    ca, chi_a, _, _, res = f.astro_cost(sky, p)
    prior = f.log_prior(p) + f.log_jacobian(p)
    plain = plain_fit((f.obs - f.T - mids) * 1440)[0]
    return dict(lnL_timing=-.5 * ct, lnL_sky=-.5 * ca, lnL=-.5 * (ct + ca), ln_prior=prior, lnP=-.5 * (ct + ca) + prior,
                timing_rms_s=plain['rms_s'], timing_chi2_formal=plain['chi2'], timing_chi2_noise_model=chi, sky_chi2=chi_a, sky_rms_mas=res.std(),
                **{k: p[IX[k]] for k in JITTERS})


def rv_score(y, e, v, scale):
    """Gaussian chi-square and ln L of velocities after one free offset, and a free scale of the prediction if asked."""
    w = 1 / e**2
    X = np.c_[np.ones(len(y)), v] if scale else np.ones((len(y), 1))
    z = y if scale else y - v
    cov = np.linalg.inv((X.T * w) @ X)
    b = cov @ (X.T @ (z * w))
    r = z - X @ b
    chi = float(np.sum(w * r * r))
    out = dict(chi2=chi, lnL=float(-.5 * (chi + np.log(2 * np.pi * e * e).sum())), dof=len(y) - X.shape[1], rms_km_s=float(np.std(r)), offset_km_s=float(b[0]))
    if scale:
        out.update(scale=float(b[1]), scale_error=float(cov[1, 1]**.5))
    return out, r


def sample(i, n=N_DRAWS):
    c = pd.read_csv(R / f'draws{i}.csv')
    return c.iloc[np.linspace(0, len(c) - 1, n, dtype=int)]


def rv_audit(maps):
    g = pd.read_csv(R / 'rvs_check.csv')
    lit = pd.read_csv(R / 'literature_rv.csv')
    assert len(g) == 29 and (g.valid == 1).all()
    y, e, t = g.radial_velocity.values, g.radial_velocity_error.values, g.btjd_tdb.values
    out = dict(epochs=29, constant=rv_score(y, e, 0 * y, False)[0], observed_range_km_s=float(np.ptp(y)))
    for i, p in enumerate(maps):
        C, pair = velocities(p, t)
        out[f'map_{i}'] = dict(predicted_range_km_s=float(np.ptp(C)))
        for name, v in (('star_C', C), ('opposite_sign', -C), ('pair_centre', pair)):
            fixed, r = rv_score(y, e, v, False)
            out[f'map_{i}'][name] = dict(no_free_amplitude=fixed, free_scale=rv_score(y, e, v, True)[0])
            if i == 0 and name == 'star_C':
                g['map_star_C'], g['map_residual'] = v + fixed['offset_km_s'], r
        for k, x in zip(lit.source, velocities(p, lit.btjd_utc)[0]):
            out[f'map_{i}'][k] = float(x + out[f'map_{i}']['star_C']['no_free_amplitude']['offset_km_s'])
    g['map_pair_centre'] = velocities(maps[0], t)[1] + out['map_0']['star_C']['no_free_amplitude']['offset_km_s']
    rows, curves = [], []
    grid = np.arange(-1250., 1921., 10.)
    for i in range(2):
        for _, d in sample(i).iterrows():
            q = vector(d)
            a, b = [rv_score(y, e, velocities(q, t)[0], s)[0] for s in (False, True)]
            rows.append([a['chi2'], b['chi2'], b['scale'], *(velocities(q, lit.btjd_utc)[0] + a['offset_km_s'])])
            curves.append(velocities(q, grid)[0] + a['offset_km_s'])
    q = np.percentile(rows, [16, 50, 84], axis=0).T.tolist()
    out['draws'] = dict(zip(['chi2_no_free_amplitude', 'chi2_free_scale', 'scale', 'RAVE', 'APOGEE DR17'], q))
    out['literature'] = {k: [float(a), float(b)] for k, a, b in zip(lit.source, lit.radial_velocity, lit.radial_velocity_error)}
    c = pd.DataFrame(dict(btjd=grid, map_star_C=velocities(maps[0], grid)[0] + out['map_0']['star_C']['no_free_amplitude']['offset_km_s']))
    for k, x in zip((16, 84), np.percentile(curves, [16, 84], axis=0)):
        c[f'draws{k}'] = x
    return out, g, c


def scan_one(y, w, base, t, po, e_grid=np.arange(0, .86, .05), phases=48):
    """Best chi-square at outer period po for a Kepler curve. base: columns always fitted; lists of factors multiply cos E - e and sin E."""
    X0, factors = base
    Q = np.linalg.qr(X0 * w[:, None])[0]
    z = y * w
    z = z - Q @ (Q.T @ z)
    best = np.inf
    for e in e_grid:
        M = 2 * np.pi * ((t - f.TMID) / po - np.arange(phases)[:, None] / phases)
        E = M + e * np.sin(M)
        for _ in range(12):
            E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        if factors == 'velocity':
            d = 1 - e * np.cos(E)
            col = np.stack([-np.sin(E) / d, np.cos(E) / d], -1)
        else:
            c, s = np.cos(E) - e, np.sin(E)
            col = np.stack([k * x for k in factors for x in (c, s)], -1)
        col = col * w[:, None]
        col = col - np.einsum('ij,pjk->pik', Q @ Q.T, col)
        N = np.einsum('pik,pil->pkl', col, col)
        b = np.einsum('pik,i->pk', col, z)
        gain = np.einsum('pk,pk->p', b, np.linalg.solve(N, b[..., None])[..., 0])
        best = min(best, float(z @ z - gain.max()))
    return best


def period_scan(periods, p):
    """Each data set alone, with its own free amplitude, direction, eccentricity and phase. Noise terms come from p."""
    g = pd.read_csv(R / 'rvs_check.csv')
    var = f.err**2 + p[IX['AL_jitter_mas']]**2 + (p[IX['AL_blend_mas']] * f.close)**2
    vt = f.errt**2 + p[IX['jitter_min']]**2 + p[IX['sector_min']]**2 + p[IX['split_min']]**2 / 4
    sets = dict(eclipses=((f.obs - f.T - count(f.cycles) * f.P) * 1440, vt**-.5, (f.norm_t, [np.ones(len(f.obs))]), f.obs),
                astrometry=(f.y, var**-.5, (np.c_[f.D, f.pf], [f.u, f.v]), f.tg),
                velocities=(g.radial_velocity.values, 1 / g.radial_velocity_error.values, (np.ones((29, 1)), 'velocity'), g.btjd_tdb.values))
    return pd.DataFrame([dict(P_out=po, **{k: scan_one(*s, po) for k, s in sets.items()}) for po in periods])


def compute():
    f.setup(R)
    diag = json.loads((R / 'diagnostics.json').read_text())
    saved = json.loads((R / 'controls.json').read_text())
    maps = [vector(diag['modes'][i]['MAP']) for i in '01']
    for i, p in enumerate(maps):
        assert abs(f.posterior(p)[0] - diag['modes'][str(i)]['MAP_logp']) < 2e-4   # angle round-off moves integration steps
    p = maps[0]
    sky, mids, _ = f.orbit(p)
    S = dict(triple_map_0=split(p, sky, mids), triple_map_1=split(maps[1], *f.orbit(maps[1])[:2]))
    S['light_time_only_same_orbit'] = split(p, sky, light_time_only(p, f.cycles))
    q = p.copy()
    q[[IX[k] for k in JITTERS]] = [saved['linear_clock'][k] for k in JITTERS]
    S['linear_clock'] = split(q, sky, count(f.cycles) * f.P)
    line, lin_r = plain_fit((f.obs - f.T - count(f.cycles) * f.P) * 1440)
    lt = light_time_only(p, f.cycles)
    parts = dict(light_travel=plain_fit((lt - count(f.cycles) * f.P) * 1440)[1], dynamical=plain_fit((mids - lt) * 1440)[1])
    size = {k: dict(peak_to_peak_s=60 * np.ptp(x), rms_s=60 * x.std()) for k, x in parts.items()}

    events = pd.read_csv(R / 'eclipses.csv').sort_values('halfcycle').reset_index(drop=True)
    events['err_min'] = f.errt
    events['linear_oc_min'] = lin_r
    events['triple_residual_min'] = plain_fit((f.obs - f.T - mids) * 1440)[1]
    for k, x in parts.items():
        events[k + '_min'] = x
    res = f.astro_cost(sky, p)[4]
    X = np.c_[f.D, f.pf]
    w = (f.err**2 + p[IX['AL_jitter_mas']]**2 + (p[IX['AL_blend_mas']] * f.close)**2)**-.5
    none = f.y - X @ np.linalg.lstsq(X * w[:, None], f.y * w, rcond=None)[0]
    sky_t = pd.DataFrame(dict(transit_id=pd.read_csv(R / 'gaia_transits.csv').transit_id, btjd=f.tg, err=f.err, model_err=1 / w, no_orbit_residual_mas=none, triple_residual_mas=res))

    # Calendar: the best clock of the best draw, and each other draw with its own stored clock terms
    terms = lambda h: np.c_[np.ones(len(h)), count(h) - f.shape, h % 2]
    b = f.timing_cost(mids, *[p[IX[k]] for k in JITTERS])[2]
    linear = lambda h: f.T + count(h) * f.P + terms(h) @ line['coefficients'] / 1440
    triple = lambda h: f.T + predict(p, h) + terms(h) @ b / 1440
    h = np.arange(0, 2 * LAST + 1, 2)
    best, lin = triple(h), linear(h)
    date = Time(best + 2457000, format='jd', scale='tdb').iso
    keep = np.isin([x[:4] for x in date], ['2027', '2028', '2029'])
    hp = h[keep]
    draws = [d.T0_btjd + predict(vector(d), hp) + count(hp) * (d.P_in - f.P) for i in range(2) for _, d in sample(i).iterrows()]
    forecast = pd.DataFrame(dict(cycle=hp // 2, date_tdb=[x[:16] for x in date[keep]], linear_btjd=lin[keep], map_btjd=best[keep], map_minus_linear_min=(best - lin)[keep] * 1440))
    for k, x in zip((16, 50, 84), np.percentile((np.array(draws) - lin[keep]) * 1440, [16, 50, 84], axis=0)):
        forecast[f'draws{k}_minus_linear_min'] = x
    forecast[['linear_btjd', 'map_btjd']] = forecast[['linear_btjd', 'map_btjd']].round(6)
    forecast = forecast.round({k: 4 for k in forecast if k.endswith('_min')})
    curve = pd.DataFrame(dict(cycle=h // 2, linear_btjd=lin, triple_btjd=best, triple_minus_linear_min=(best - lin) * 1440)).iloc[::10].reset_index(drop=True)
    seen = curve[curve.triple_btjd < events.t_mid_btjd.max() + 20]
    chart = pd.concat([
        pd.DataFrame(dict(btjd=events.t_mid_btjd, primary_oc_min=events.linear_oc_min.where(events.secondary == 0), secondary_oc_min=events.linear_oc_min.where(events.secondary == 1), err_min=events.err_min)),
        pd.DataFrame(dict(btjd=seen.triple_btjd, triple_min=seen.triple_minus_linear_min))], ignore_index=True).round(6)

    rvs, vel, rv_curve = rv_audit(maps)
    scan = pd.read_csv(R / 'period_scan.csv')
    peaks = {k: dict(P_out=float(scan.P_out[scan[k].idxmin()]), chi2=float(scan[k].min()), chi2_worst=float(scan[k].max())) for k in ('eclipses', 'astrometry', 'velocities')}
    for k, d in peaks.items():
        assert np.isclose(period_scan([d['P_out']], p)[k][0], d['chi2'], rtol=1e-6)
    stats = dict(scores=S, linear_clock=dict(line, period_d=f.P + line['coefficients'][1] / 1440), effect_size=size, rvs=rvs, period_scan=peaks,
                 ln_evidence_light_time_only_minus_triple=saved['ln_evidence_light_time_only_minus_triple'],
                 whfast_vs_ias15_s=float(86400 * abs(f.orbit(p, True)[1] - mids).max()), sky_rms_no_orbit_mas=float(none.std()), beta_soft_limit=f.BETA_TOP,
                 primary_forecast_rows=len(forecast))
    return stats, dict(events=events, sky=sky_t, velocities=vel, velocity_curve=rv_curve, forecast=forecast, curve=curve, chart=chart)


def plain(x):
    if isinstance(x, dict):
        return {k: plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [plain(v) for v in x]
    return x.item() if isinstance(x, np.generic) else x


if __name__ == '__main__':
    stats, tables = compute()
    (R / 'results.json').write_text(json.dumps(plain(stats), indent=2, allow_nan=False) + '\n', newline='\n')
    for k, t in tables.items():
        t.to_csv(R / (k + '.csv'), index=False, lineterminator='\n')
