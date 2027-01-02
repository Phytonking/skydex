"""Second run, separate code. Rules: second_run_rules.md. Writes second_run.json."""
import csv, json, os
import numpy as np
from scipy.interpolate import LinearNDInterpolator

HERE = os.path.dirname(os.path.abspath(__file__))
GM, RS, SB, PC = 6.6743e-8 * 1.98841e33, 6.957e10, 5.670374e-5, 3.0857e18
N, SEEDS = 20000, (91117, 40423, 58831)


def rows():
    out = {}
    with open(os.path.join(HERE, 'catalogue_rows.csv'), encoding='utf8') as f:
        for r in csv.DictReader(f):
            out.setdefault(r['catalogue'], []).append((float(r['Teff']), float(r['M']), float(r['R_Rsun'])))
    return {k: np.array(v) for k, v in out.items()}


class Rel:
    def __init__(s, a):
        T, M, R = a.T
        t = np.log10(T) * 10
        L = 4 * np.pi * (R * RS) ** 2 * SB * T ** 4
        s.r = LinearNDInterpolator(np.c_[t, M * 10], np.log(R))
        s.mr = LinearNDInterpolator(np.c_[t, np.log(R) * 10], M)
        s.ml = LinearNDInterpolator(np.c_[t, np.log10(L) * 5], M)

    def R(s, T, M):
        return np.exp(s.r(np.log10(T) * 10, M * 10))


def catalogue(kind, A, T, F, d):
    R = d * np.sqrt(F / (SB * T ** 4)) / RS
    t = np.log10(T) * 10
    if kind == 'je18':
        return A.mr(t, np.log(R) * 10), R
    if kind == 'gf21':
        grid = np.linspace(0.2, 1.4, 481)
        M = np.full(len(T), np.nan)
        for s in range(0, len(T), 2000):
            m = A.R(T[s:s + 2000, None], grid[None, :])          # radius falls with mass
            fin = np.isfinite(m)
            # bracket: last grid mass whose radius is still above the observed one
            hi = fin & (m >= R[s:s + 2000, None])
            j = np.where(hi.any(1), hi.shape[1] - 1 - np.argmax(hi[:, ::-1], 1), -1)
            ok = (j >= 0) & (j < len(grid) - 1)
            i = np.arange(len(j))[ok]
            k = j[ok]
            r0, r1 = m[i, k], m[i, k + 1]
            good = np.isfinite(r1) & (r0 > r1)
            out = M[s:s + 2000]
            out[i[good]] = grid[k[good]] + (r0[good] - R[s:s + 2000][i[good]]) / (r0[good] - r1[good]) * (grid[1] - grid[0])
    else:
        M = A.ml(t, np.log10(4 * np.pi * d ** 2 * F) * 5)
    g = GM * M / (A.R(T, M) * RS) ** 2
    return M, np.sqrt(GM * M / g) / RS


def zero_t(m, mch=1.44):
    with np.errstate(invalid='ignore'):
        return 0.0112 * np.sqrt((mch / m) ** (2 / 3) - (m / mch) ** (2 / 3))


def main():
    data = rows()
    runs, null = [], []
    for seed in SEEDS:
        for kind, a in data.items():
            rng = np.random.default_rng(seed)
            p = rng.permutation(len(a))
            h = len(a) // 2
            A, B = Rel(a[p[:h]]), Rel(a[p[h:]])
            M = rng.uniform(0.45, 1.15, N)
            T = 10 ** rng.uniform(np.log10(6000), np.log10(30000), N)
            d = 100 * rng.uniform(0.008, 1, N) ** (1 / 3) * PC
            z, z2 = rng.standard_normal((4, N)), rng.standard_normal((4, N))
            base_R = A.R(T, M)
            cases = {'up2': 1.02 + 0 * M, 'up5': 1.05 + 0 * M, 'up10': 1.10 + 0 * M,
                     'lower_limit_mass': zero_t(M, 1.357) / zero_t(M),
                     'down3': 0.97 + 0 * M, 'mass_ramp': 1.01 + 0.08 * (M - 0.45) / 0.7,
                     'teff_ramp': 1.02 + 0.04 * np.log(T / 6000) / np.log(5)}
            for noisy in (0, 1):
                def sim(fac, zz):
                    F = SB * T ** 4 * (base_R * fac * RS / d) ** 2 * (1 + noisy * 0.01 * zz[0])
                    To = T * (1 + noisy * 0.02 * zz[2])
                    Mc, Rc = catalogue(kind, A, To, F, d * (1 + noisy * 0.01 * zz[1]))
                    return dict(M=Mc, pair=Rc / B.R(To, Mc) - 1,
                                ind=Rc / B.R(To, M * (1 + 0.02 * zz[3])) - 1,
                                zt=Rc / zero_t(Mc) - 1)
                u = sim(1.0 + 0 * M, z)
                for name, fac in cases.items():
                    c = sim(fac, z)
                    k = np.ones(N, bool)
                    for key in ('pair', 'ind', 'zt'):
                        k &= np.isfinite(c[key]) & np.isfinite(u[key])
                    pl = (fac - 1)[k]
                    v = dict(seed=seed, cat=kind, noisy=noisy, case=name, n=int(k.sum()))
                    for key in ('pair', 'ind', 'zt'):
                        fi = (c[key][k] - u[key][k]) / pl
                        v[key] = float(np.median(fi))
                        v[key + '_absmed'] = float(np.median(np.abs(fi)))
                        v[key + '_abs90'] = float(np.percentile(np.abs(fi), 90))
                        v[key + '_mm'] = float((np.median(c[key][k]) - np.median(u[key][k])) / np.median(pl))
                    v['mean_over_median'] = float(pl.mean() / np.median(pl))
                    v['mass_shift'] = float(np.median(c['M'][k] - u['M'][k]))
                    runs.append(v)
                if noisy:
                    c = sim(1.0 + 0 * M, z2)
                    n = dict(seed=seed, cat=kind)
                    for key in ('pair', 'ind'):
                        diff = c[key] - u[key]
                        n[key + '_pts'] = float(100 * np.median(diff[np.isfinite(diff)]))
                    null.append(n)
            print(seed, kind, flush=True)
    top = {k: [float((v[:, 1] > 1.15).mean()), float((v[:, 1] > 1.24).mean()), float(v[:, 1].max())] for k, v in data.items()}
    json.dump(dict(runs=runs, null=null, rows_above=top), open(os.path.join(HERE, 'second_run.json'), 'w'), indent=1)
    print('runs', len(runs))
    for key in ('pair', 'ind', 'zt', 'pair_mm', 'ind_mm', 'pair_absmed', 'pair_abs90', 'zt_mm'):
        x = [r[key] for r in runs]
        print(key, min(x), max(x))
    print('P1', all(0.95 <= r['ind'] <= 1.05 for r in runs), 'P2', all(abs(r['pair']) < 0.01 for r in runs),
          'P3', all(abs(n['ind_pts']) < 0.35 and abs(n['pair_pts']) < 0.05 for n in null))
    print('null max', max(abs(n['ind_pts']) for n in null), max(abs(n['pair_pts']) for n in null))
    for r in runs:
        if r['seed'] == SEEDS[0] and r['case'] == 'lower_limit_mass':
            print(r['cat'], r['noisy'], 'ind', r['ind'], 'ind_mm', r['ind_mm'], 'mean/med', r['mean_over_median'])
    print('n', min(r['n'] for r in runs), 'rows above', top)
    for c in ('down3', 'up5', 'lower_limit_mass', 'mass_ramp'):
        x = [r['mass_shift'] for r in runs if r['case'] == c]
        print(c, min(x), max(x))


main()
