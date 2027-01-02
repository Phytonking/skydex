"""Recompute the numbers of the entry from the attached rows. Python standard library only, offline."""
import bisect, collections, csv, math, os
D = os.path.dirname(os.path.abspath(__file__))
def rows(n): return list(csv.DictReader(open(os.path.join(D, n))))
G, MSUN, RSUN = 6.674e-8, 1.98892e33, 6.957e10
grid = collections.defaultdict(lambda: ([], []))          # (layers, mass) -> log Teff, log g
for x in rows('sequences_grid.csv'):
    a = grid[(x['layers'], float(x['mass']))]
    a[0].append(float(x['log_teff'])); a[1].append(float(x['logg']))
MASSES = sorted({m for _, m in grid})

def interp(x, xs, ys):                                    # xs increasing; None outside
    if x < xs[0] or x > xs[-1]: return None
    i = min(max(bisect.bisect_right(xs, x), 1), len(xs) - 1)
    return ys[i-1] + (ys[i] - ys[i-1]) * (x - xs[i-1]) / (xs[i] - xs[i-1])

def loggs(layers, teff):
    return [interp(math.log10(teff), *grid[(layers, m)]) for m in MASSES]

def mass_at_logg(layers, teff, logg):
    return interp(logg, loggs(layers, teff), MASSES)

def mass_at_radius(layers, teff, radius):
    pairs = sorted((math.sqrt(G * m * MSUN / 10**g) / RSUN, m) for m, g in zip(MASSES, loggs(layers, teff)))
    return interp(radius, [p[0] for p in pairs], [p[1] for p in pairs])

def cls(teff, logg, mass, ref):
    alt = 'thick' if ref == 'thin' else 'thin'
    a, b = mass_at_logg(ref, teff, logg), mass_at_logg(alt, teff, logg)
    if abs(mass - a) <= 0.01 and abs(mass - a) <= abs(mass - b): return 'stated', mass - a
    if abs(mass - b) <= 0.01: return 'other', mass - a
    return ('above' if mass > a else 'below'), mass - a

def med(v): v = sorted(v); return v[len(v) // 2]
def val(x): return float(x['teff']), float(x['logg_served']), float(x['mass_served'])
def radius(logg, mass): return math.sqrt(G * mass * MSUN / 10**logg) / RSUN

print('1. rows more than 0.03 above the thin sequences below 30,000 K (all attached)')
s = rows('rows_above.csv')
for model in ('He', 'mixed'):
    x = [val(r) for r in s if r['model'] == model]
    e = [m - mass_at_logg('thin', t, g) for t, g, m in x]
    mr = [mass_at_radius('thin', t, radius(g, m)) for t, g, m in x]
    assert all(t < 30000 and d > 0.0295 for (t, _, _), d in zip(x, e))
    print('  %-5s rows %d  excess min/median/max %.3f %.3f %.3f' % (model, len(x), min(e), med(e), max(e)))
    print('        thin-layer mass at the same radius: min/median/max %.3f %.3f %.3f, below 0.46: %d' %
          (min(mr), med(mr), max(mr), sum(m < 0.46 for m in mr)))
print('  stars', len({r['source_id'] for r in s}))

print('2. samples (250 per group and model)')
p = rows('rows_samples.csv')
for grp in ('hot', 'control'):
    x = [r for r in p if r['group'] == grp]
    c = collections.Counter(cls(*val(r), 'thin')[0] for r in x)
    # nearest H-column row, corrected to this row's Teff and log g with the thick grid
    d = []
    for r in x:
        t, g, m = val(r)
        th, gh, mh = float(r['near_H_teff']), float(r['near_H_logg']), float(r['near_H_mass'])
        d.append(m - mh - (mass_at_logg('thick', t, g) - mass_at_logg('thick', th, gh)))
    print('  %-7s %d %s  within 0.005 of the H-column relation: %d' % (grp, len(x), dict(c), sum(abs(v) <= 0.005 for v in d)))

print('3. the two rows worked through in the entry')
for sid, t, g, m in (('6290599729550103424', 27378, 7.7973, 0.6162), ('3652587110760111488', 35471, 7.8599, 0.5926)):
    R = radius(g, m)
    print('  %s radius %.5f  thin at log g %.3f  thin at radius %.3f' % (sid, R, mass_at_logg('thin', t, g), mass_at_radius('thin', t, R)))

print('4. H column: rows more than 0.01 above the thick sequences (all attached)')
h = rows('rows_h_above.csv')
e = [cls(*val(r), 'thick')[1] for r in h]
print('  %d rows, excess median %.3f max %.3f' % (len(h), med(e), max(e)))
print('The counts over the whole catalogue are in full_run.txt.')
