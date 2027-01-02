#!/usr/bin/env python3
"""Counts the numbers of the entry again from the tables beside this file.
Plain Python 3, no packages, no network, about a second.    python3 check.py"""
import collections, csv, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FAULT = 'OGLE-BLG-RRLYR-06325'
good = bad = 0


def read(name):
    with open(os.path.join(HERE, name + '.csv'), newline='') as f:
        return list(csv.DictReader(f))


def is_(text, got, want, tol=0.):
    """one number counted again against the one in the entry"""
    global good, bad
    ok = abs(got - want) <= tol + 1e-12
    good += ok; bad += not ok
    print('  %-5s %s: %.6g%s' % ('ok' if ok else 'WRONG', text, got, '' if ok else ' (entry: %s)' % want))


def at_most(k, n, p):
    """chance of k or fewer hits in n tries"""
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def zero(f, lo=0., hi=1.):
    """where the falling function f crosses zero"""
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    return (lo + hi) / 2


def rates(a, A, b, B):
    """a falls in A star-years against b in B: ratio of the rates, its exact 95% range, chance of a or fewer if both rates were the same"""
    r = lambda p: p / (1 - p) * B / A
    high = zero(lambda p: at_most(a, a + b, p) - .025)
    low = zero(lambda p: .025 - (1 - at_most(a - 1, a + b, p)))
    return a / A / (b / B), r(low), r(high), at_most(a, a + b, A / (A + B))


def middle(v):
    v = sorted(v)
    return (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2


print('1. Shares and rates, from counts.csv')
C = {r['kind']: r for r in read('counts')}
n = lambda kind, column: int(C[kind][column])
ceph, without = 'overtone Cepheids', 'RRab without ' + FAULT
b, B = n(ceph, 'stars_that_fell'), n(ceph, 'star_years_at_risk')
is_('RR Lyrae stars that count', n('RRab', 'stars') + n('RRc', 'stars'), 66869)
is_('nearly silent, without the fault', n(without, 'stars_silent') + n('RRc', 'stars_silent'), 27)
for kind, want in ((ceph, 1991), ('RRab', 10538), (without, 13910), ('RRc', 8452)):
    is_(kind + ', nearly silent at any one time, 1 in', n(kind, 'good_years') / n(kind, 'years_silent'), want, .5)
for kind, expected, ratio, low, high, chance in (('RRab', 74.0, .20, .08, .53, .0006), (without, 74.0, .19, .08, .50, .0004), ('RRc', 21.3, .38, .13, 1.10, .038)):
    A = n(kind, 'star_years_at_risk') * n(kind, 'found_in_exam') / n(kind, 'planted_in_exam')      # planted silent years that the program found
    r = rates(n(kind, 'stars_that_fell'), A, b, B)
    is_(kind + ', falls expected at the Cepheids\' rate', b * A / B, expected, .05)
    is_('   rate as part of theirs', r[0], ratio, .005)
    is_('   95% range, from', r[1], low, .005)
    is_('   to', r[2], high, .006)
    is_('   chance of so few', r[3], chance, 5e-5 if chance < .01 else 5e-4)

print('2. The rule once more on the stars with a nearly silent year, from sleeper-years.csv')
years, kinds = collections.defaultdict(list), {}
for r in read('sleeper-years'):
    years[r['star']].append((int(r['year']), float(r['height_mag']), float(r['error_mag']), float(r['spread_mag'])))
    kinds[r['star']] = r['kind']
count, deepest, mood, single = collections.Counter(), [], collections.Counter(), []
for star, Y in years.items():
    full = sorted((y[1] for y in Y), reverse=True)[1]                                 # the second strongest year ...
    while True:
        new = sorted((y[1] for y in Y if y[2] <= full / 12), reverse=True)[1]         # ... of those measured well enough
        if abs(new - full) < 1e-9:
            break
        full = new
    Y = [y for y in Y if y[2] <= full / 12]
    strong = [y[0] for y in Y if y[1] >= .7 * full]
    wide = middle([y[3] for y in Y if y[0] in strong])
    silent = [y for y in Y if y[1] + 2 * y[2] <= full / 3 and y[3] <= wide / 2]
    fell = [y for y in silent if y[0] > min(strong)]
    k = kinds[star] if star != FAULT else 'fault'
    count[k, 'stars'] += 1; count[k, 'years'] += len(silent); count[k, 'fell'] += bool(fell)
    if k == 'overtone Cepheid' and fell:
        deepest.append(min(y[1] for y in fell) / full)
    part, at = [y[1] / full for y in Y], [i for i, y in enumerate(Y) if y in silent]
    first, last = at[0], at[-1]
    again = any(Y[i][0] in strong for i in range(first, last))
    while first and part[first - 1] < .8:
        first -= 1
    while last < len(Y) - 1 and part[last + 1] < .8:
        last += 1
    rest = part[:first] + part[last + 1:]
    sort = 'more than once' if again else 'other weak years' if any(x < .8 for x in rest) else 'one spell'
    mood[k, sort] += 1
    if k == 'RRab' and sort == 'one spell':
        single.append(star[5:8] + star[-6:])
for k, want in (('RRab', (18, 25, 14)), ('RRc', (9, 12, 8)), ('overtone Cepheid', (10, 19, 9)), ('fault', (1, 8, 1))):
    for what, w in zip(('stars', 'years', 'fell'), want):
        is_('%s, nearly silent: %s' % (k, what), count[k, what], w)
is_('RRab nearly silent more than once', mood['RRab', 'more than once'], 5)
is_('RRab with other weak years', mood['RRab', 'other weak years'], 8)
is_('RRab with one weak spell only (%s)' % ', '.join(single), mood['RRab', 'one spell'], 5)
is_('Cepheids restless in other years', mood['overtone Cepheid', 'more than once'] + mood['overtone Cepheid', 'other weak years'], 7)

print('3. Measured again without names, from second-measurement.csv')
M = read('second-measurement')
asked = collections.defaultdict(list)
for r in M:
    if r['group'].startswith('nearly') and r['year_in_question'] == 'yes':
        asked[r['star']].append(r['word'])
true = {s: w for s, w in asked.items() if s != FAULT}
is_('stars asked about', len(true), 27)
is_('quiet, too', sum('quiet' in w for w in true.values()), 22)
is_('not settled', sum('quiet' not in w for w in true.values()), 5)
P = [r for r in M if r['group'].startswith('weakened') and r['year_in_question'] == 'yes']
is_('weakened years put in', len(P), 20)
is_('of these recognized', sum(r['word'] == 'quiet' for r in P), 17)
S = [r for r in M if not r['group'].startswith('nearly') and r['year_in_question'] == 'no']
is_('steady years', len(S), 504)
is_('of these called quiet', sum(r['word'] == 'quiet' for r in S), 0)

print('4. Would years as quiet as the Cepheids\' have been seen in RR Lyrae stars? From errors.csv')
E = collections.defaultdict(list)
for r in read('errors'):
    E[r['kind']].append(((float(r['error_from']) + float(r['error_to'])) / 2, int(r['years'])))
E['RRab'] = E['RRab, Magellanic Clouds'] + E['RRab, toward the center']
size = lambda k: sum(m for e, m in E[k])
seen = lambda k, left: sum(m * .5 * (1 + math.erf((1 / 3 - 2 * e - left) / e / math.sqrt(2))) for e, m in E[k]) / size(k)
for k, fell, expected, ratio, chance in (('RRab', 14, 66.9, .21, .0008), ('RRab, Magellanic Clouds', 3, 23.1, .13, .001), ('RRc', 8, 21.8, .37, .034)):
    A = size(k) * sum(seen(k, d) / seen(ceph, d) for d in deepest) / len(deepest)
    r = rates(fell, A, b, B)
    is_(k + ', falls expected', b * A / B, expected, .15)
    is_('   rate as part of theirs', r[0], ratio, .006)
    is_('   chance of so few', r[3], chance, .0006 if chance > .01 else .00005)

print('5. The picture, from weakest.csv')
W = collections.defaultdict(list)
for r in read('weakest'):
    W[r['kind']].append(r)
for k, left in ((ceph, 10), ('RR Lyrae stars, RRc', 10), ('RR Lyrae stars, RRab', 22)):
    is_(k + ', stars left of the line', sum(int(r['stars']) for r in W[k] if float(r['to']) < .34), left)
    is_('   the bars together minus all stars', sum(int(r['stars']) for r in W[k]) - int(W[k][0]['of']), 0)

print('%d numbers counted again, %d wrong' % (good + bad, bad))
sys.exit(bool(bad))
