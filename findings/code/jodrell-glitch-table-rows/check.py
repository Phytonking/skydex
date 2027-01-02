"""Recompute the numbers in the entry. Python standard library only, offline."""
import csv, os, collections
D = os.path.dirname(os.path.abspath(__file__))
def rows(n): return list(csv.DictReader(open(os.path.join(D, n), encoding='utf-8')))

def parse(s):
    """'8.6(1.1)' -> (value string, error string or None)"""
    v, _, e = s.partition('(')
    return v, e.rstrip(')') or None
def unit(s): return 10.0 ** -len(s.partition('.')[2])
def value_differs(a, b, quantity, ea=None, eb=None):
    if quantity == 'epoch':
        return abs(float(a) - float(b)) > max(1.0, float(ea or 0), float(eb or 0))
    return abs(float(a) - float(b)) > max(unit(a), unit(b)) * 1.000001
def error_differs(t, p):
    """Agree if within one unit of the coarser last digit, or if the table's is the paper's rounded to its digits."""
    u = unit(t)
    return value_differs(t, p, 'error') and not abs(float(t) - float(p)) < u

wrong = rows('wrong.csv')
bad = collections.defaultdict(list)
for x in wrong:
    (tv, te), (pv, pe) = parse(x['table_shows']), parse(x['paper_gives'])
    v = value_differs(tv, pv, x['quantity'], te, pe)
    e = te is not None and pe is not None and error_differs(te, pe)
    assert (v if x['group'] == 'value' else e and not v), x['row']
    bad[int(x['row'])].append(x)
group = {r: v[0]['group'] for r, v in bad.items()}
print('rows that differ:', len(bad), '| epoch, size or second value:', sum(g == 'value' for g in group.values()),
      '| error only:', sum(g == 'error' for g in group.values()))
print('  value rows:', sorted(r for r, g in group.items() if g == 'value'))
print('  error rows:', sorted(r for r, g in group.items() if g == 'error'))
for r in (554, 555, 556, 557):
    x = bad[r][0]
    print('  row %d table / paper = %.0f' % (r, float(parse(x['table_shows'])[0]) / float(parse(x['paper_gives'])[0])))
print('ATNF glitch table, read 2027-01-02:', dict(collections.Counter(v[0]['atnf_state'] for v in bad.values())))

status = rows('status.csv')
c = collections.Counter(x['status'] for x in status)
print('table rows:', len(status), dict(c))
print('compared (agree + wrong + ambiguous):', c['agree'] + c['wrong'] + c['ambiguous'])
print('not compared, by reason:', dict(collections.Counter(x['reason_if_not_compared'] for x in status if x['status'] == 'not compared')))
assert {int(x['row']) for x in status if x['status'] == 'wrong'} == set(bad)
seen = rows('seen_before.csv')
assert {x['row'] for x in seen} == {x['row'] for x in status if x['status'] == 'seen before'}
print('seen before the rule, not counted:', [(x['jname'], x['table_mjd']) for x in seen])

# control: a planted slip in each table value must be flagged
n = 0
for x in wrong:
    t, te = parse(x['table_shows'])
    if x['quantity'] == 'epoch':
        assert value_differs(str(float(t) + 100), t, 'epoch', None, None)
    else:
        assert value_differs('%g' % (float(t) * 10), t, x['quantity'])
    assert not value_differs(t, t, x['quantity'])
    n += 1
print('planted slips flagged:', n, 'of', len(wrong))
