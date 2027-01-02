"""Extract compact samples from the full chain, recompute convergence, and compare the mutual inclination with its prior."""
import json
import numpy as np
import pandas as pd
from audit import R, f

STEP = 121
Q = [2.5, 16, 50, 84, 97.5]


def cross_rhat(c):
    """Each ensemble becomes one series, the mean over its 48 walkers at every saved step. Each series is cut in two, so four chains."""
    return f.rhat(c.mean(axis=2).transpose(1, 0, 2))


def extract(write=False):
    with np.load(R / 'chain.npz', allow_pickle=False) as a:
        c, l, names, thin = a['chain'], a['logp'], [str(x) for x in a['names']], int(a['thin'])
    diag = json.loads((R / 'diagnostics.json').read_text())
    nd = len(f.names)
    assert c.shape == (2, 2400, 48, 36) and names == f.labels and thin == 5 and diag['converged'] is False
    col = names.index
    mirror = c[..., col('node')] == 1
    early = dict(mirror_start_share_ensemble_1=float(mirror[1, 0].mean()), mirror_last_step_ensemble_1=int((np.flatnonzero(mirror[1].any(axis=1)).max() + 1) * thin),
                 mirror_best_lnP_any_step=float(l[mirror].max()), mirror_share_after_burn_in=float(mirror[:, 800:].mean()))
    c, l = c[:, 800:], l[:, 800:]
    own = [f.circ(x, names) for x in c]   # the run unwrapped angles per ensemble for the split R-hat
    c = f.circ(c, names)
    np.testing.assert_allclose(cross_rhat(c), [diag['cross_ensemble_rhat'][k] for k in names], rtol=1e-8)
    for i in range(2):
        d = diag['modes'][str(i)]
        np.testing.assert_allclose(f.rhat(own[i]), [d['split_walker_rhat'][k] for k in names], rtol=1e-8)
        assert abs(l[i].max() - d['MAP_logp']) < 1e-9
        x, y = c[i].reshape(-1, len(names)), l[i].ravel()
        ix = np.unique(np.r_[np.arange(0, len(y), STEP), y.argmax()])
        table = pd.DataFrame(x[ix], columns=names)
        table['logp'] = y[ix]
        if write:
            table.to_csv(R / f'draws{i}.csv', index=False, lineterminator='\n')
        else:
            np.testing.assert_allclose(table, pd.read_csv(R / f'draws{i}.csv'), rtol=1e-12, atol=1e-10)
    x, y = c.reshape(-1, len(names)), l.ravel()
    table = pd.DataFrame(dict(parameter=names, sampled=[k < nd for k in range(len(names))]))
    for i in range(2):
        table[f'map_{i}'] = [diag['modes'][str(i)]['MAP'][k] for k in names]
        table[f'median_{i}'] = np.median(c[i].reshape(-1, len(names)), axis=0)
    table[['q2_5', 'q16', 'q50', 'q84', 'q97_5']] = np.percentile(x, Q, axis=0).T
    table['cross_rhat'] = cross_rhat(c)
    for i in range(2):
        table[f'walker_split_rhat_{i}'] = f.rhat(own[i])
    table['tau_steps_max'] = [max(diag['modes'][j]['tau_steps'].get(k, np.nan) for j in '01') for k in names]
    # Prior of the mutual inclination: i_in from a sine law inside 65-115 deg, relative node uniform, i_out as fitted
    rng = np.random.default_rng(1)
    io = np.radians(x[:, col('i_out')])
    ci, dn = rng.uniform(-np.cos(np.radians(65)), np.cos(np.radians(65)), len(x)), rng.uniform(-np.pi, np.pi, len(x))
    prior = np.degrees(np.arccos(np.cos(io) * ci + np.sin(io) * np.sqrt(1 - ci * ci) * np.cos(dn)))
    post = x[:, col('mutual_deg')]
    bins = np.arange(0, 181, 10)
    summary = dict(retained_rows=len(y), **early, mutual_percentiles=Q, mutual_posterior_deg=np.percentile(post, Q).tolist(), mutual_prior_deg=np.percentile(prior, Q).tolist(),
                   within_10_deg_of_polar_posterior=float((abs(post - 90) < 10).mean()), within_10_deg_of_polar_prior=float((abs(prior - 90) < 10).mean()),
                   mutual_bins_deg=bins.tolist(), posterior_share=(np.histogram(post, bins)[0] / len(x)).tolist(), prior_share=(np.histogram(prior, bins)[0] / len(x)).tolist(),
                   median_dwarf_light_share=float(np.median(x[:, 2]**4 / (x[:, :3]**4).sum(axis=1))))
    if write:
        table.to_csv(R / 'agreement.csv', index=False, lineterminator='\n')
        (R / 'posterior.json').write_text(json.dumps(summary, indent=2) + '\n', newline='\n')
        return
    pd.testing.assert_frame_equal(table, pd.read_csv(R / 'agreement.csv'), rtol=1e-8)
    ref = json.loads((R / 'posterior.json').read_text())
    for k in summary:
        np.testing.assert_allclose(summary[k], ref[k], rtol=1e-8)


if __name__ == '__main__':
    extract(True)
    t = pd.read_csv(R / 'agreement.csv')
    for k in ('cross_rhat', 'walker_split_rhat_0', 'walker_split_rhat_1'):
        print(k, int((t[k] >= 1.05).sum()), 'of', len(t), t.loc[t[k].idxmax(), 'parameter'], round(t[k].max(), 4), t.parameter[t[k] >= 1.05].tolist())
    print((R / 'posterior.json').read_text())
