"""Offline checks of files, convergence, scores, controls, withheld velocities and forecasts. Needs no network and runs no sampling."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
source = Path(__file__).resolve().parent / 'zenodo'
if source.is_dir():
    sys.path.insert(0, str(source))
import hashlib
from audit import R, compute, plain, vector, np, pd, json, f
from chains import extract

assert __debug__ and f.rebound.__version__ == '4.4.10' and f.emcee.__version__ == '3.1.6'
manifest = json.loads((R / 'checksums.json').read_text())
for name, digest in manifest.items():
    assert hashlib.sha256((R / name).read_bytes()).hexdigest() == digest, name
for x in R.iterdir():
    if x.suffix in ('.py', '.md', '.csv', '.json'):
        raw = x.read_bytes()
        assert b'\r' not in raw and b'\xef\xbb\xbf' not in raw, x.name
full = (R / 'README.md').exists()
if full:
    from PIL import Image
    extract()
    for name in ('clock', 'velocities', 'limits'):
        assert (R / (name + '.webp')).stat().st_size < 150000
        with Image.open(R / (name + '.webp')) as im:
            assert im.format == 'WEBP' and im.width >= 1000
            im.load()

# Convergence exactly as the documents state it
diag = json.loads((R / 'diagnostics.json').read_text())
assert diag['converged'] is False and diag['cross_ensemble_converged'] is False
a = pd.read_csv(R / 'agreement.csv').set_index('parameter')
assert len(a) == 36 and a.index[a.sampled].tolist() == f.names
over = {k: round(v, 3) for k, v in a.cross_rhat.items() if v >= 1.05}
assert over == dict(M_A=1.067, M_B=1.071, M_C=1.060, photo_amp=1.066, a_out_AU=1.070)
assert [(a[k].idxmax(), round(a[k].max(), 3)) for k in ('walker_split_rhat_0', 'walker_split_rhat_1')] == [('M_A', 1.015), ('photo_amp', 1.014)]
f.setup(R)
for i in range(2):
    d = pd.read_csv(R / f'draws{i}.csv')
    assert abs(d.logp.max() - diag['modes'][str(i)]['MAP_logp']) < 1e-9
    for _, r in d.iloc[::200].iterrows():
        assert abs(f.posterior(vector(r))[0] - r.logp) < 2e-4


def check(x, y, where=''):
    if isinstance(x, dict):
        assert x.keys() == y.keys(), where
        for k in x:
            check(x[k], y[k], where + '/' + k)
    elif isinstance(x, list):
        assert len(x) == len(y), where
        for i, j in zip(x, y):
            check(i, j, where)
    elif isinstance(x, str):
        assert x == y, where
    else:
        np.testing.assert_allclose(x, y, rtol=1e-4, atol=2e-3, err_msg=where)


stats, tables = compute()
check(plain(stats), json.loads((R / 'results.json').read_text()))
assert len(f.obs) == 136 and int(tables['events'].n_used.sum()) == 2153 and tables['events'].sector.nunique() == 34 and len(f.y) == 48
s, m = stats['scores'], stats['rvs']['map_0']
assert round(s['triple_map_0']['lnP'], 2) == 172.98 and round(s['triple_map_1']['lnP'], 2) == 172.71
assert m['star_C']['no_free_amplitude']['chi2'] < 46 and stats['rvs']['constant']['chi2'] > 590 and m['opposite_sign']['no_free_amplitude']['chi2'] > 2500
assert m['star_C']['free_scale']['scale'] > 0 > m['opposite_sign']['free_scale']['scale']
assert stats['whfast_vs_ias15_s'] < .05 and set(tables['forecast'].date_tdb.str[:4]) == {'2027', '2028', '2029'}
for k, x in tables.items():
    y = pd.read_csv(R / (k + '.csv'))
    assert list(x) == list(y) and len(x) == len(y), k
    for name in x:
        if name != 'date_tdb':
            np.testing.assert_allclose(x[name], y[name], rtol=1e-8, atol=1e-3, err_msg=k + ' ' + name)
print('PASS TIC 32000625,', 'complete archive' if full else 'compact release', '| REBOUND', f.rebound.__version__,
      '| ln P %.2f and %.2f' % (s['triple_map_0']['lnP'], s['triple_map_1']['lnP']),
      '| withheld velocities chi2: triple %.1f, constant %.1f, opposite sign %.1f' % (m['star_C']['no_free_amplitude']['chi2'], stats['rvs']['constant']['chi2'], m['opposite_sign']['no_free_amplitude']['chi2']))
