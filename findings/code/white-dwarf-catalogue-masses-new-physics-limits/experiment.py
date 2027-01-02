"""Artificial white dwarfs with altered true radii, passed through catalogue-style mass assignment.

Relation used by each catalogue: interpolated from its own published (Teff, mass, radius) rows.
Rows are split in two halves: A assigns masses, B is the standard curve used for the comparison.
Offline; numpy and scipy only. Writes results.json when run directly.
"""
import csv, json, os
import numpy as np
from scipy.interpolate import LinearNDInterpolator

HERE = os.path.dirname(os.path.abspath(__file__))
G, MSUN, RSUN, SIGMA, PC = 6.6743e-8, 1.98841e33, 6.957e10, 5.670374e-5, 3.0857e18
SEED, NDRAW = 2237, 5000
CASES = ['unplanted', 'up2', 'up5', 'up10', 'lower_limit_mass']
NAMES = {'je18': 'JE18', 'gf21': 'GF21', 'je23': 'JE23'}


def nauenberg(m, mch=1.44):
    """Zero-temperature mass-radius shape (Nauenberg 1972 form), in Rsun."""
    m = np.asarray(m, float)
    with np.errstate(invalid='ignore'):
        return 0.0112 * np.sqrt((mch / m) ** (2 / 3) - (m / mch) ** (2 / 3))


def load_rows():
    rows = {}
    with open(os.path.join(HERE, 'catalogue_rows.csv'), encoding='utf8') as f:
        for r in csv.DictReader(f):
            rows.setdefault(r['catalogue'], []).append((float(r['Teff']), float(r['M']), float(r['R_Rsun'])))
    return {k: np.array(v) for k, v in rows.items()}


class Relation:
    """R(Teff, M), M(Teff, R) and M(Teff, L) by linear interpolation of catalogue rows."""

    def __init__(self, a):
        T, M, R = a.T
        x = np.log10(T) / 0.1
        L = 4 * np.pi * (R * RSUN) ** 2 * SIGMA * T ** 4
        self._r = LinearNDInterpolator(np.c_[x, M / 0.1], np.log(R))
        self._mr = LinearNDInterpolator(np.c_[x, np.log(R) / 0.1], M)
        self._ml = LinearNDInterpolator(np.c_[x, np.log10(L) / 0.2], M)

    def radius(self, T, M):
        return np.exp(self._r(np.log10(T) / 0.1, M / 0.1))

    def mass_from_radius(self, T, R):
        return self._mr(np.log10(T) / 0.1, np.log(R) / 0.1)

    def mass_from_lum(self, T, L):
        return self._ml(np.log10(T) / 0.1, np.log10(L) / 0.2)


def assign(kind, rel, T, F, d):
    """Catalogue-style mass and radius from temperature, bolometric flux and distance."""
    R_obs = d * np.sqrt(F / (SIGMA * T ** 4)) / RSUN
    if kind == 'je18':    # radius kept as measured, mass looked up from radius and Teff
        return rel.mass_from_radius(T, R_obs), R_obs
    if kind == 'gf21':    # fit log g: find the model mass whose radius gives the observed flux
        grid = np.linspace(0.2, 1.4, 241)
        model = rel.radius(T[:, None], grid[None, :])
        M = np.full(len(T), np.nan)
        for i in range(len(T)):
            ok = np.isfinite(model[i])
            if ok.sum() < 2:
                continue
            rr, mm = model[i][ok][::-1], grid[ok][::-1]      # radius rising
            rr = np.maximum.accumulate(rr)
            if rr[0] <= R_obs[i] <= rr[-1]:
                M[i] = np.interp(R_obs[i], rr, mm)
        g = G * M * MSUN / (rel.radius(T, M) * RSUN) ** 2    # catalogue log g
    else:                 # je23: mass and log g looked up from luminosity and colour temperature
        L = 4 * np.pi * d ** 2 * F
        M = rel.mass_from_lum(T, L)
        g = G * M * MSUN / (rel.radius(T, M) * RSUN) ** 2
    return M, np.sqrt(G * M * MSUN / g) / RSUN               # radius as the papers compute it


def run_one(kind, rows, noisy):
    rng = np.random.default_rng(SEED)
    idx = rng.permutation(len(rows))
    A, B = Relation(rows[idx[::2]]), Relation(rows[idx[1::2]])
    M = rng.uniform(0.45, 1.15, NDRAW)
    T = 10 ** rng.uniform(np.log10(6000), np.log10(30000), NDRAW)
    dist = rng.uniform(20 ** 3, 100 ** 3, NDRAW) ** (1 / 3) * PC
    z = rng.standard_normal((4, NDRAW))
    s = 1.0 if noisy else 0.0
    R_std = A.radius(T, M)
    factors = {'unplanted': np.ones(NDRAW), 'up2': np.full(NDRAW, 1.02), 'up5': np.full(NDRAW, 1.05),
               'up10': np.full(NDRAW, 1.10), 'lower_limit_mass': nauenberg(M, 1.357) / nauenberg(M)}
    sim = {}
    for name in CASES:
        R_true = R_std * factors[name]
        F = SIGMA * T ** 4 * (R_true * RSUN / dist) ** 2 * (1 + s * 0.01 * z[0])
        d_obs = dist * (1 + s * 0.01 * z[1])
        T_obs = T * (1 + s * 0.02 * z[2])
        M_cat, R_cat = assign(kind, A, T_obs, F, d_obs)
        M_ind = M * (1 + 0.02 * z[3])
        sim[name] = dict(M=M_cat, R=R_cat,
                         pair=R_cat / B.radius(T_obs, M_cat) - 1,
                         ind=R_cat / B.radius(T_obs, M_ind) - 1,
                         zero_t=R_cat / nauenberg(M_cat) - 1)
    base, out = sim['unplanted'], {}
    for name in CASES[1:]:
        c = sim[name]
        k = np.ones(NDRAW, bool)
        for key in ('pair', 'ind', 'zero_t'):
            k &= np.isfinite(c[key]) & np.isfinite(base[key])
        planted = float(np.median(factors[name][k] - 1))

        def f(key):
            return float((np.median(c[key][k]) - np.median(base[key][k])) / planted)

        out[name] = dict(
            n=int(k.sum()), planted_pct=100 * planted,
            pair_baseline_pct=float(100 * np.median(base['pair'][k])),
            pair_planted_pct=float(100 * np.median(c['pair'][k])),
            f_pair=f('pair'), f_independent_mass=f('ind'), f_zero_t_curve=f('zero_t'),
            f_radius_alone=float(np.median(c['R'][k] / base['R'][k] - 1) / planted),
            mass_shift_msun=float(np.median(c['M'][k] - base['M'][k])),
            # added after the first run: star by star instead of median minus median
            f_pair_per_star=float(np.median((c['pair'][k] - base['pair'][k]) / (factors[name][k] - 1))),
            f_independent_mass_per_star=float(np.median((c['ind'][k] - base['ind'][k]) / (factors[name][k] - 1))))
    return out


def eclipsing():
    with open(os.path.join(HERE, 'parsons2017.csv'), encoding='utf8') as f:
        rows = list(csv.DictReader(f))
    use = [r for r in rows if float(r['M']) > 0.5 and float(r['Teff']) < 40000]
    x = np.array([float(r['R_over_CO']) for r in use])
    e = np.array([float(r['e_R_over_CO']) for r in use])
    out = {'rows_in_table': len(rows)}
    for label, k in (('all', np.ones(len(x), bool)), ('without_high_one', x < 1.2)):
        w = 1 / e[k] ** 2
        mean = float((w * x[k]).sum() / w.sum())
        red = float((w * (x[k] - mean) ** 2).sum() / (k.sum() - 1))
        err = float(w.sum() ** -0.5 * max(1.0, red) ** 0.5)
        out[label] = dict(n=int(k.sum()), mean=mean, err=err, reduced_chi2=red)
    return out


def main():
    rows = load_rows()
    res = {'seed': SEED, 'draws': NDRAW, 'rows': {NAMES[k]: len(v) for k, v in rows.items()}}
    for noisy, label in ((False, 'noiseless'), (True, 'noisy')):
        res[label] = {NAMES[k]: run_one(k, rows[k], noisy) for k in ('je18', 'gf21', 'je23')}
    res['eclipsing'] = eclipsing()
    return res


if __name__ == '__main__':
    r = main()
    json.dump(r, open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
    for label in ('noiseless', 'noisy'):
        for cat, cases in r[label].items():
            for case, v in cases.items():
                print(label, cat, case, ' '.join('%s=%.4g' % kv for kv in v.items()))
    print(json.dumps(r['eclipsing']))
