"""Test each unit label against the saved rows, offline, with the Python standard library only.

served_*.csv are rows as VizieR's IDIA mirror served them on 2 January 2027, served_labels.csv the unit and
description it served for each column. For every table the script (1) reads the label, (2) asks whether the
numbers can be right under that label and under the other unit, and (3) compares the served numbers with the
printed table, source file or other catalogue saved in cells.csv, label_only_cells.csv, kepler.csv, gaia.csv."""
import collections, csv, math, os, statistics as st, sys
H = os.path.dirname(os.path.abspath(__file__)); fail = []
def load(f): return list(csv.DictReader(open(os.path.join(H, f), encoding='utf-8', newline='')))
def F(x):
    try: return float(x)
    except (TypeError, ValueError): return None
def need(what, got, want):
    print('%-72s %s' % (what, got))
    if got != want: fail.append('%s: got %s, expected %s' % (what, got, want))
TAB = {'J/A+A/684/A124': ('served_AA_684_A124.csv', 'MainID'), 'J/AJ/158/87/table7': ('served_AJ_158_87_table7.csv', 'EPIC'),
       'J/AJ/163/178/table1': ('served_AJ_163_178_table1.csv', 'Name'), 'J/AJ/156/264/table2': ('served_AJ_156_264_table2.csv', 'KOI'),
       'J/AJ/158/73/catalog': ('served_AJ_158_73_catalog.csv', 'ID'), 'J/ApJS/229/30/catalog': ('served_ApJS_229_30_catalog.csv', 'KIC'),
       'J/ApJ/887/169/table3': ('served_ApJ_887_169_table3.csv', 'dt'), 'J/ApJ/897/74/ysos': ('served_ApJ_897_74_ysos.csv', 'Seq')}
R = {t: load(f) for t, (f, _) in TAB.items()}
U = {(r['table'], r['column']): r for r in load('served_labels.csv')}
def label(t, cols, unit): need('label of %s %s' % (t, ', '.join(cols)), {U[t, c]['unit_as_served'] for c in cols}, {unit})
NEAREST = 0.7687   # parallax of Proxima Centauri, arcsec: no star can have more

print('1. Labels as served, and what they would mean')
t = 'J/A+A/684/A124'; label(t, ['Period'], 'd')
f = [1.0361e-7 * F(r['K2']) ** 3 * F(r['Period']) for r in R[t] if F(r['K2']) and F(r['Period'])]
need('  unseen mass over 20 suns: as days, as hours, of', (sum(x > 20 for x in f), sum(x / 24 > 20 for x in f), len(f)), (28, 0, 44))
for t, cols, c, want in (('J/AJ/158/87/table7', ['plx'], 'plx', (73, 0, 73)), ('J/AJ/163/178/table1', ['plx', 'e_plx'], 'plx', (338, 0, 338)),
                         ('J/AJ/156/264/table2', ['plxspec', 'E_plxspec', 'e_plxspec'], 'plxspec', (1114, 0, 1189))):
    label(t, cols, 'arcsec'); v = [F(r[c]) for r in R[t] if F(r[c]) is not None]
    need('  nearer than the nearest star: as arcsec, as mas, of', (sum(x > NEAREST for x in v), sum(x / 1000 > NEAREST for x in v), len(v)), want)
need('  J/AJ/156/264 plx beside it is labelled mas; plxspec / plx, median', (U[t, 'plx']['unit_as_served'], round(st.median(F(r['plxspec']) / F(r['plx']) for r in R[t]), 2)), ('mas', 1.0))
t = 'J/AJ/158/73/catalog'; label(t, ['Plx', 'e_Plx'], 'mas'); label(t, ['pmRA', 'e_pmRA', 'pmDE', 'e_pmDE'], 'mas/yr')
need('  distance times parallax (1 if the unit fits), median: as mas', round(st.median(F(r['Dist']) * F(r['Plx']) / 1000 for r in R[t])), 942)
t = 'J/ApJ/887/169/table3'; label(t, ['Teff', 'e_Teff', 'E_Teff'], 'K'); label(t, ['Rph', 'e_Rph', 'E_Rph'], '10+15cm'); label(t, ['Lbol', 'e_Lbol', 'E_Lbol'], '10-7W')
AU, LSUN, SIGMA = 1.495978707e13, 3.828e33, 5.670374e-5
need('  factors: AU in 10^15 cm, solar luminosity in erg/s', ('%.5f' % (AU / 1e15), '%.4g' % LSUN), ('0.01496', '3.828e+33'))
bb = lambda r, R1, T1, L1: 4 * math.pi * (F(r['Rph']) * R1) ** 2 * SIGMA * (F(r['Teff']) * T1) ** 4 / (F(r['Lbol']) * L1)
q = [bb(r, 1e15, 1, 1) for r in R[t]]; need('  black-body light over listed light: as labelled, smallest', '%.1e' % min(q), '2.2e+25')
q = [bb(r, AU, 1000, LSUN) for r in R[t]]; need('  the same in AU, 1000 K and solar luminosities: range, rows', ('%.2f' % min(q), '%.2f' % max(q), len(q)), ('1.27', '1.28', 21))
t = 'J/ApJS/229/30/catalog'; label(t, ['Dist', 'E_Dist', 'e_Dist'], 'kpc')
m = [4.74 - 5 * math.log10(F(r['Rad'])) - 10 * math.log10(F(r['Teff']) / 5772) + 5 * math.log10(F(r['Dist']) * 100) + (F(r['Av']) or 0) for r in R[t] if F(r['Dist'])]
need('  star would be fainter than magnitude 21: as kpc, as pc, of', (sum(x > 21 for x in m), sum(x - 15 > 21 for x in m), len(m)), (504, 0, 504))
t = 'J/ApJ/897/74/ysos'; label(t, ['Teff', 'e_Teff'], 'K'); label(t, ['Mdisk', 'e_Mdisk'], 'Msun'); label(t, ['Menv/dt', 'e_Menv/dt'], 'Msun/yr')
need('  columns whose description gives the factor', sum('10^' in U[t, c]['description_as_served'] for c in ('Teff', 'e_Teff', 'Mdisk', 'e_Mdisk', 'Menv/dt', 'e_Menv/dt')), 6)
need('  disk heavier than its star: as suns, as 0.001 suns, of', (sum(F(r['Mdisk']) > F(r['Mass']) for r in R[t]), sum(F(r['Mdisk']) / 1000 > F(r['Mass']) for r in R[t]), len(R[t])), (40, 0, 49))

print('2. Served numbers beside the printed tables and source files')
norm = lambda s: ' '.join(s.split())
IX = {t: collections.defaultdict(list) for t in TAB}
for t, (_, key) in TAB.items():
    for r in R[t]: IX[t][norm(r[key])].append(r)
def rounds(v, printed):
    """v agrees with the printed number to the digits that are printed (significant digits if there is no decimal point)"""
    p = F(printed); d = printed.lstrip('-')
    step = 10.0 ** -len(d.split('.')[1]) if '.' in d else 10.0 ** (len(d) - len(d.rstrip('0')))
    return abs(v - p) <= 0.5 * step + 1e-6 * abs(p) + 1e-9
def compare(rows, col, scale):
    c = collections.defaultdict(lambda: [0, 0])
    for r in rows:
        k = (r['table'], r['column']); c[k][1] += 1
        c[k][0] += any(rounds(F(x[r['column']]) / scale.get(k, 1), r[col]) for x in IX[r['table']][norm(r['row'])] if F(x[r['column']]) is not None)
    return c
WANT = {('J/A+A/684/A124', 'Period'): 150, ('J/AJ/158/73/catalog', 'Plx'): 70, ('J/AJ/158/73/catalog', 'pmRA'): 70, ('J/AJ/158/73/catalog', 'pmDE'): 70}
c = compare(load('label_only_cells.csv'), 'source_value', {})
for k, n in {**WANT, ('J/ApJ/897/74/ysos', 'Teff'): 49, ('J/ApJ/897/74/ysos', 'Mdisk'): 49, ('J/ApJ/897/74/ysos', 'Menv/dt'): 49}.items():
    need('%s %s: rows equal to the source file, of' % k, tuple(c[k]), (n, n))
c = compare(load('cells.csv'), 'paper_value', {('J/ApJ/887/169/table3', 'Lbol'): 1e10, ('J/ApJS/229/30/catalog', 'Dist'): 1000})
for k, n in {('J/AJ/158/87/table7', 'plx'): 63, ('J/AJ/163/178/table1', 'plx'): 12, ('J/AJ/156/264/table2', 'plxspec'): 12, ('J/ApJ/887/169/table3', 'Teff'): 21,
             ('J/ApJ/887/169/table3', 'Rph'): 21, ('J/ApJ/887/169/table3', 'Lbol'): 21}.items():
    need('%s %s: rows that round to the printed value, of' % k, tuple(c[k]), (n, n))
need('J/ApJS/229/30 Dist / 1000: rows that round to the printed kpc, of', tuple(c['J/ApJS/229/30/catalog', 'Dist']), (6, 6))

print('3. Served numbers beside other catalogues')
need('J/ApJS/229/30 Dist equal to the NASA archive in parsecs, of', (sum(abs(F(IX['J/ApJS/229/30/catalog'][k['kepid']][0]['Dist']) - F(k['archive_dist_pc'])) <= 1e-3 * F(k['archive_dist_pc']) for k in load('kepler.csv')), len(load('kepler.csv'))), (500, 500))
p, m = [], []
for g in load('gaia.csv'):
    r = IX['J/AJ/158/73/catalog'][g['ID']][0]
    if F(g['dr4_plx_mas']) > 5 * F(g['dr4_plx_err_mas']): p.append(F(r['Plx']) / F(g['dr4_plx_mas']))
    m.append(math.hypot(F(r['pmRA']), F(r['pmDE'])) / math.hypot(F(g['dr4_pmra_mas']), F(g['dr4_pmdec_mas'])))
need('J/AJ/158/73 over Gaia DR4 in mas, parallax: stars, median ratio', (len(p), round(st.median(p))), (48, 1049))
need('J/AJ/158/73 over Gaia DR4 in mas/yr, motion: stars, median ratio', (len(m), round(st.median(m))), (52, 989))
print('FAIL\n' + '\n'.join(fail) if fail else 'all checks pass')
sys.exit(1 if fail else 0)
