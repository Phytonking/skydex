"""Rerun the simulation, check its main numbers and the stored second run. Offline; exits 0 on success."""
import csv, json, os, sys
import experiment, build

HERE = os.path.dirname(os.path.abspath(__file__))
bad = []


def need(label, ok):
    if not ok:
        bad.append(label)


new = experiment.main()
old = json.load(open(os.path.join(HERE, 'results.json')))
cells = []
for lab in ('noiseless', 'noisy'):
    for cat, cases in old[lab].items():
        for case, v in cases.items():
            cells.append((lab, cat, case, v))
            for key, val in v.items():
                need('%s %s %s %s differs on rerun' % (lab, cat, case, key), abs(new[lab][cat][case][key] - val) < 2e-3)
need('24 runs', len(cells) == 24)
need('pair keeps under 1 percent', max(abs(v[k]) for *_, v in cells for k in ('f_pair', 'f_pair_per_star')) < 0.01)
need('radius keeps 99 to 105 percent', all(0.99 <= v['f_radius_alone'] <= 1.05 for *_, v in cells))
ok = [v for *_, v in cells if 0.90 <= v['f_independent_mass'] <= 1.10]
off = [(l, c, k, v['f_independent_mass']) for l, c, k, v in cells if not 0.90 <= v['f_independent_mass'] <= 1.10]
need('control passes in 21 of 24', len(ok) == 21)
need('the 3 others are noisy, mass-dependent, 112 to 115 percent',
     all(l == 'noisy' and k == 'lower_limit_mass' and 1.115 < f < 1.15 for l, c, k, f in off))
need('star by star control 99 to 101 percent', all(0.99 <= v['f_independent_mass_per_star'] <= 1.01 for *_, v in cells))
need('other curve under 10 percent', max(abs(v['f_zero_t_curve']) for *_, v in cells) < 0.10)
need('at least 4542 of 5000 stars', min(v['n'] for *_, v in cells) == 4542)
for case, lo, hi in (('up2', -0.017, -0.013), ('up5', -0.040, -0.033), ('up10', -0.078, -0.065),
                     ('lower_limit_mass', 0.043, 0.047)):
    need('mass shift ' + case, all(lo <= v['mass_shift_msun'] <= hi for l, c, k, v in cells if k == case))
s = json.load(open(os.path.join(HERE, 'second_run.json')))
runs = s['runs']
need('second run: 126 runs', len(runs) == 126 and len({r['seed'] for r in runs}) == 3 and len({r['case'] for r in runs}) == 7)
need('second run: independent masses 95 to 105 percent', all(0.95 <= r['ind'] <= 1.05 for r in runs))
need('second run: pair keeps under 1 percent', all(abs(r['pair']) < 0.01 for r in runs))
need('second run: other curve 15 percent or less', all(max(abs(r['zt']), abs(r['zt_mm'])) <= 0.15 for r in runs))
need('second run: few rows above 1.24 solar masses', all(v[1] < 0.005 for v in s['rows_above'].values()))
e = new['eclipsing']
need('eclipsing 9', e['all']['n'] == 9 and round(e['all']['mean'], 3) == 1.002 and round(e['all']['err'], 3) == 0.018)
h = e['without_high_one']
need('eclipsing 8', h['n'] == 8 and round(h['mean'], 3) == 0.996 and round(h['err'], 3) == 0.007)
with open(os.path.join(HERE, 'parsons2017.csv'), encoding='utf8') as f:
    used = [float(r['M']) for r in csv.DictReader(f) if float(r['M']) > 0.5 and float(r['Teff']) < 40000]
need('eclipsing masses 0.51 to 0.84', len(used) == 9 and round(min(used), 2) == 0.51 and max(used) == 0.84)
with open(os.path.join(HERE, 'chart.csv')) as f:
    got = f.read().split()
want = 'planted,seen,kind\n' + ''.join('%s,%s,%s\n' % r for r in build.chart_rows())
need('chart.csv matches results', got == want.split())
for b in bad:
    print('FAIL', b)
print('FAIL' if bad else 'PASS', len(bad), 'problems')
sys.exit(1 if bad else 0)
