"""Find the wrong names again from the saved rows, offline, with the Python standard library only.

table2.csv is the whole VizieR table (name, place, period; line order is the row number). The script turns
every name into coordinates, lists the rows more than 60 arcsec away, and compares both places with saved
Gaia DR3, VSX, SIMBAD and survey rows. `python check.py --write` writes rows.csv and chart.csv again."""
import collections, csv, math, os, statistics as st, sys
H = os.path.dirname(os.path.abspath(__file__)); fail = []
def load(f): return list(csv.DictReader(open(os.path.join(H, f), encoding='utf-8', newline='')))
def need(what, got, want):
    print('%-66s %s' % (what, got))
    if got != want: fail.append('%s: got %s, expected %s' % (what, got, want))
def sep(a, b):
    """angle between two places, degrees"""
    r = math.radians
    return math.degrees(2 * math.asin(math.sqrt(math.sin(r(b[1] - a[1]) / 2) ** 2 + math.cos(r(a[1])) * math.cos(r(b[1])) * math.sin(r(b[0] - a[0]) / 2) ** 2)))
def place(n):
    n = n[1:]; i = max(n.rfind('+'), n.rfind('-')); a, b = n[:i], n[i + 1:]
    return (15 * (int(a[:2]) + int(a[2:4]) / 60 + float(a[4:]) / 3600), (-1 if n[i] == '-' else 1) * (int(b[:2]) + int(b[2:4]) / 60 + float(b[4:]) / 3600))
def same(p, q): return abs(p / q - 1) < .002
def digits(s): return ''.join(c for c in s if c.isdigit() or c == '.')

T = {i: dict(name=r['name'], pos=(float(r['ra']), float(r['dec'])), P=float(r['period']), raw=r) for i, r in enumerate(load('table2.csv'), 1)}
off = {i: sep(place(r['name']), r['pos']) for i, r in T.items()}
W = [i for i in T if off[i] * 3600 > 60]
need('rows, names within 60 arcsec, wrong names', (len(T), len(T) - len(W), len(W)), (10540, 10507, 33))
need('largest offset of the other names, arcsec', round(max(off[i] for i in T if i not in W) * 3600, 2), 4.95)
v = [off[i] for i in W]; need('offsets in degrees: smallest, median, largest', (round(min(v), 1), round(st.median(v), 1), round(max(v), 1)), (8.5, 67.2, 136.8))
p = [T[i]['P'] for i in W]; need('periods of the 33: shortest, longest, days', (round(min(p), 3), round(max(p), 3)), (0.491, 0.510))
need('rows of the whole table between 0.491 and 0.510 d', sum(.491 <= r['P'] <= .510 for r in T.values()), 697)

S = {int(r['row']): r for r in load('survey_rows.csv')}
need("survey's own file: lines kept, and lines that differ from VizieR", (len(S), sum((S[i]['name'], float(S[i]['ra']), float(S[i]['dec']), float(S[i]['period'])) != (T[i]['name'], *T[i]['pos'], T[i]['P']) for i in S)), (65, 0))
at = {}
for i in W:
    q = place(T[i]['name']); m = [j for j in T if j != i and abs(T[j]['pos'][1] - q[1]) < .01 and sep(q, T[j]['pos']) * 3600 < 10]
    at[i] = m[0] if m else None
need('named place is another row of the table', sum(j is not None for j in at.values()), 33)
css = [i for i in W if S[at[i]]['other_name'].startswith('CSS') and digits(S[at[i]]['other_name']) == digits(T[i]['name'])]
need("and that row's other name is the same one with CSS", len(css), 28)

G = collections.defaultdict(list)
for g in load('gaia_rr_lyrae.csv'):
    if g['source_id']: G[g['place'], int(g['row'])].append((float(g['pf'] or g['p1_o']) if g['pf'] or g['p1_o'] else None, g['source_id']))
    else: G[g['place'], int(g['row'])]
def match(where, i): return any(q and same(q, T[i]['P']) for q, _ in G[where, i])
need("Gaia RR Lyrae star of the row's period at the row's place", sum(match('row', i) for i in W), 32)
need('the exception', [(i, T[i]['name']) for i in W if not match('row', i)], [(6463, 'J092942.0-154231')])
need('at the named place: any RR Lyrae star, one of the same period', (sum(bool(G['named', i]) for i in W), sum(match('named', i) for i in W)), (30, 1))
pairs = [(i, j) for i in W for j in W if i != j]
need('chance: Gaia star of another of the 33 rows fits, of pairs', (sum(any(q and same(q, T[i]['P']) for q, _ in G['row', j]) for i, j in pairs), len(pairs)), (142, 1056))
C = load('control.csv')
need('control of 50 rows with fitting names', (sum(bool(c['gaia_row_period']) and same(float(c['gaia_row_period']), T[int(c['recno'])]['P']) for c in C), len(C)), (46, 50))
C = [i for w, i in G if w == 'control']; need('control of 300 other rows with fitting names', (sum(match('control', i) for i in C), len(C), sum(i in W for i in C)), (272, 300, 0))

def near(r, q): return sep((float(r['ra']), float(r['dec'])), q) * 3600 < 30
X = {r['name'].replace('SSS_', ''): r for r in load('vsx_rows.csv')}
need("VSX uses the name: for the star at the row's place, at the named place", (sum(T[i]['name'] in X and near(X[T[i]['name']], T[i]['pos']) for i in W), sum(T[i]['name'] in X and near(X[T[i]['name']], place(T[i]['name'])) for i in W)), (24, 1))
Y = {r['name'].split()[-1]: r for r in load('simbad_rows.csv')}
need("SIMBAD has the name: at the row's place, at the named place", (sum(near(Y[T[i]['name']], T[i]['pos']) for i in W), sum(near(Y[T[i]['name']], place(T[i]['name'])) for i in W)), (30, 3))

out = []; chart = []
for i in W:
    r = T[i]; q = place(r['name']); a = (G['row', i] or [('', '')])[0]; b = (G['named', i] or [('', '')])[0]; n = r['name']
    out.append(dict(row=i, name='SSS_' + n, ra=r['raw']['ra'], dec=r['raw']['dec'], period_d=r['raw']['period'], name_ra='%.4f' % q[0], name_dec='%.4f' % q[1], offset_deg='%.2f' % off[i],
        gaia_at_row=a[1], gaia_period_at_row='%.5f' % a[0] if a[0] else '', gaia_at_named_place=b[1], gaia_period_at_named_place='%.5f' % b[0] if b[0] else '',
        row_at_named_place=at[i], other_name_of_that_row=S[at[i]]['other_name'], vsx_uses_name_at_row=int(n in X and near(X[n], r['pos'])), simbad_has_name_at='row' if near(Y[n], r['pos']) else 'named place'))
    for w, g in (("At the row's position", a), ('At the place the name gives', b)):
        if g[0]: chart.append(dict(name=n, period=r['raw']['period'], gaia='%.5f' % g[0], where=w))
for f, rows in (('rows.csv', out), ('chart.csv', chart)):
    if '--write' in sys.argv:
        with open(os.path.join(H, f), 'w', newline='', encoding='utf-8') as h:
            w = csv.DictWriter(h, list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
    need('lines of %s that differ from this run' % f, sum({k: str(x) for k, x in a.items()} != b for a, b in zip(rows, load(f))) + abs(len(rows) - len(load(f))), 0)
print('FAIL\n' + '\n'.join(fail) if fail else 'all checks pass')
sys.exit(1 if fail else 0)
