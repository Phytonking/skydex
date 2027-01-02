"""Standard library, offline. Recomputes the numbers from the files beside it."""
import csv, os, collections, datetime as D
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
T0 = D.datetime(2001, 1, 1)                       # MET zero, MJD 51910
MJD0 = D.datetime(1858, 11, 17)
def met(s): return T0 + D.timedelta(seconds=float(s))
def last_sunday(y, m):
    d = D.datetime(y, m, 31, 1)                   # 01:00 UTC, the UK changeover
    return d - D.timedelta(days=(d.weekday() + 1) % 7)
def bst(u): return last_sunday(u.year, 3) <= u < last_sunday(u.year, 10)
PAIRS = ['time', 'end_time', 'time_blind', 'end_time_blind', 'time_determine', 'end_time_determine']
print('1. All rows (server counts by MET day and whole-hour offset "catalogue time minus MET")')
total = collections.Counter()
for p in PAIRS:
    c = collections.Counter(); bad = 0; two = []
    for r in rd(f'days_{p}.csv'):
        n = int(r['rows'])
        if not r['met_day']:
            c['empty'] += n; continue
        h = int(r['offset_h']); ends = (met(r['min_met']), met(r['max_met']))
        season = {bst(u) for u in ends}
        if season != {h > 0}: bad += n
        c[('summer' if h else 'winter', h)] += n
        if h == 2: two += ends
    late = c[('summer', 1)] + c[('summer', 2)]
    print(f'   {p}: rows {sum(c.values())}, winter +0 h {c[("winter",0)]}, summer +1 h {c[("summer",1)]},'
          f' summer +2 h {c[("summer",2)]}, empty {c["empty"]}, rows against the UK rule {bad}')
    gap = [(last_sunday(u.year, 10) - u).total_seconds() / 3600 for u in two]
    print(f'      +2 h rows lie {min(gap):.2f} to {max(gap):.2f} h before the October change')
    total['late'] += late; total['filled'] += sum(c.values()) - c['empty']
print('   all six columns: late', total['late'], 'of', total['filled'], 'times')
print('2. Sample rows (every row with 20.0 <= dec <= 20.4)')
S = rd('sample_rows.csv'); res = collections.defaultdict(list); bad = 0
for r in S:
    for p in PAIRS:
        m = 'time_met' if p == 'time' else p + '_met'
        if not r[p] or not r[m]: continue
        d = (float(r[p]) - 51910) * 86400 - float(r[m]); h = round(d / 3600)
        if (h > 0) != bst(met(r[m])): bad += 1
        res[h].append(d - 3600 * h)
print('   rows', len(S), 'against the UK rule', bad)
for h in sorted(res):
    print(f'   offset {h} h: {len(res[h])} times, remainder {min(res[h]):.0f} to {max(res[h]):.0f} s (clock correction)')
print('3. Against the Swift observation list (HEASARC swiftmastr)')
iso = lambda m: (MJD0 + D.timedelta(days=float(m))).strftime('%Y-%m-%d %H:%M:%S')
for r in rd('observations.csv'):
    a, b = float(r['obs_start_mjd']), float(r['obs_stop_mjd'])
    u = 51910 + float(r['catalogue_met']) / 86400
    inside = lambda x: 'inside' if a - 2e-5 <= x <= b + 2e-5 else 'OUTSIDE'
    print(f"   {r['name']} {r['column']} obs {r['obsid']} {iso(a)} to {iso(b)[11:]}:"
          f" date column {iso(r['catalogue_mjd'])} {inside(float(r['catalogue_mjd']))},"
          f" MET {iso(u)} {inside(u)}")
