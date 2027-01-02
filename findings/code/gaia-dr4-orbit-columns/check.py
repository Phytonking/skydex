"""Recompute the numbers in the entry. Python standard library only, offline."""
import csv, math, os, statistics, collections
D = os.path.dirname(os.path.abspath(__file__))
def rows(n): return list(csv.DictReader(open(os.path.join(D, n))))

# ---- 1. mass_function
C = 86400 * 1e9 / (2 * math.pi * 6.6743e-11 * 1.989e30)   # M_sun per (km/s)^3 day
print('constant: %.6e' % C)
def parts(x):
    K1, K2, P, e, m = (float(x[k]) if x[k] else float('nan') for k in
        ('semi_amplitude_primary', 'semi_amplitude_secondary', 'period', 'eccentricity', 'mass_function_1'))
    g = C * (1 - e * e) ** 1.5 * P
    return m, g * K1**3, g * (K1 + K2) ** 2 * K2, K1, K2
def near(a, b, t): return abs(a / b - 1) < t
sb2 = rows('rows_sb2_a.csv') + rows('rows_sb2_b.csv')
for t in sorted({x['solution_type'] for x in sb2}):
    s = [x for x in sb2 if x['solution_type'] == t]
    print('%-18s rows %5d  M1 sin^3 i (0.5%%) %5d  SB1 formula %d  second element filled %d' % (t, len(s),
        sum(near(parts(x)[0], parts(x)[2], .005) for x in s), sum(near(parts(x)[0], parts(x)[1], .005) for x in s),
        sum(x['mass_function_2'] != '' for x in s)))
d = [abs(parts(x)[0] / parts(x)[2] - 1) for x in sb2]
print('all SB2 rows', len(sb2), ' within 1e-6:', sum(v < 1e-6 for v in d), ' within 0.5%:', sum(v < .005 for v in d),
      ' differ by more:', sum(v >= .005 for v in d))
off = [parts(x)[0] / parts(x)[2] for x in sb2 if not near(parts(x)[0], parts(x)[2], .005)]
print('the others: stored / M1 sin^3 i from %.2f to %.2f; within 10%%: %d' % (min(off), max(off), sum(abs(v - 1) < .1 for v in off)))
r = sorted(parts(x)[0] / parts(x)[1] for x in sb2)
print('stored / SB1 mass function: min %.2f median %.2f max %.0f' % (r[0], statistics.median(r), r[-1]))
ctl = rows('rows_sb1_control.csv')
print('control, random SB1 rows:', len(ctl), ' within 1e-6 of the SB1 formula:', sum(near(parts(x)[0], parts(x)[1], 1e-6) for x in ctl))
x = [x for x in sb2 if x['source_id'] == '1102883177746176'][0]
m, f, m1, K1, K2 = parts(x)
def companion(f, M1):
    lo, hi = 0.0, 100.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid**3 / (M1 + mid) ** 2 < f else (lo, mid)
    return lo
print('example: stored %.4f  M1 sin^3 i %.4f  M2 sin^3 i %.4f  SB1 mass function %.4f' % (m, m1, m1 * K1 / K2, f))
print('         least companion of a 1.1 M_sun star: from the stored number %.2f, from K1 %.2f' % (companion(m, 1.1), companion(f, 1.1)))

# ---- 2. correlations
def vals(x): return [float(t) for t in x['correlations'].split(' ') if t]
def over(v): return abs(v) > 1.000001
a = rows('corr_rows.csv')
print('rows with a coefficient beyond +-1:', len(a), dict(collections.Counter(x['table'] for x in a)))
print('  flag bit 40 set:', sum(x['flag_bit_40'] == '1' for x in a), ' not set:', sum(x['flag_bit_40'] == '0' for x in a))
print('  largest |r|:', max(float(x['max_abs_r']) for x in a))
u = rows('corr_unflagged_full.csv')
print('without bit 40, full arrays:', len(u), ' with |r| > 1:', sum(any(map(over, vals(x))) for x in u),
      ' eccentricity 0:', sum(x['eccentricity'] == '0' for x in u), ' largest |r|:', max(max(map(abs, vals(x))) for x in u))
left = n = 0
for x in u:                      # two-body rows, leaving out every pair with eccentricity (parameter 9 counted from 0)
    if x['solution_type'] != 'OrbitalAlternative': continue
    M = int(x['bit_index']).bit_length() - 1
    pairs = [(i, j) for j in range(M) for i in range(j)]
    n += 1
    left += any(v and over(float(v)) for (i, j), v in zip(pairs, x['correlations'].split(' ')) if 9 not in (i, j))
print('two-body rows without bit 40:', n, ' still bad without the eccentricity pairs:', left)
c = rows('corr_control_full.csv')
print('control, random other rows of the same types:', len(c), ' with |r| > 1:', sum(any(map(over, vals(x))) for x in c))
