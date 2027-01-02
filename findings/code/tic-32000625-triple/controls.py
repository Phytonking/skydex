"""Fit the linear clock, weigh the light-travel-time-only model, and scan the outer period in each data set alone. About two minutes."""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
from scipy.optimize import minimize
import audit as a
from audit import R, f, IX


def best_map():
    return a.vector(json.loads((R / 'diagnostics.json').read_text())['modes']['0']['MAP'])


def scan(periods):
    f.setup(R)
    return a.period_scan(periods, best_map())


def weigh(rows):
    """Timing ln L with light travel time only, minus the same with the full three-body integration."""
    f.setup(R)
    out = []
    for p in rows:
        j = [p[IX[k]] for k in a.JITTERS]
        out.append(.5 * (f.timing_cost(f.orbit(p)[1], *j)[0] - f.timing_cost(a.light_time_only(p, f.cycles), *j)[0]))
    return out


def main():
    f.setup(R)
    p = best_map()
    sky, straight = f.orbit(p)[0], a.count(f.cycles) * f.P

    def cost(x):
        q = p.copy()
        q[[IX[k] for k in a.JITTERS]] = x
        prior = f.log_prior(q)
        return -a.split(q, sky, straight)['lnP'] if np.isfinite(prior) else 1e9
    fits = [minimize(cost, x0, method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-9, maxiter=4000)) for x0 in ([1., 1., 1.], [.1, 3., .3], [3., .5, .5])]
    o = min(fits, key=lambda x: x.fun)
    periods = np.exp(np.linspace(np.log(300), np.log(3000), 240))
    draws = [a.vector(d) for i in range(2) for _, d in a.sample(i, 300).iterrows()]
    with ProcessPoolExecutor(6) as pool:
        table = pd.concat(pool.map(scan, np.array_split(periods, 24)), ignore_index=True)
        d = np.concatenate(list(pool.map(weigh, [draws[i::24] for i in range(24)])))
    table.to_csv(R / 'period_scan.csv', index=False, lineterminator='\n')
    # The mean likelihood ratio over posterior draws is the ratio of the two evidences under identical priors.
    lnB = float(np.logaddexp.reduce(d) - np.log(len(d)))
    w = np.exp(d - d.max())
    data = dict(linear_clock=dict(zip(a.JITTERS, map(float, o.x))), ln_evidence_light_time_only_minus_triple=lnB, draws_weighed=len(d),
                effective_draws=float(w.sum()**2 / (w * w).sum()), ln_ratio_range=[float(d.min()), float(d.max())])
    (R / 'controls.json').write_text(json.dumps(data, indent=2) + '\n', newline='\n')
    print(data, [(k, round(table.P_out[table[k].idxmin()], 1), round(table[k].min(), 1), round(table[k].max(), 1)) for k in table if k != 'P_out'])


if __name__ == '__main__':
    sys.dont_write_bytecode = True
    main()
