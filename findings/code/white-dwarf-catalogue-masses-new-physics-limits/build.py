"""Write chart.csv and the entry's chart block from results.json. Offline."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))


def chart_rows():
    r = json.load(open(os.path.join(HERE, 'results.json')))['noisy']
    rows = []
    for cat in ('JE18', 'GF21', 'JE23'):
        for case in ('up2', 'up5', 'up10'):
            v = r[cat][case]
            x = round(v['planted_pct'])
            rows.append((x, round(v['f_independent_mass'] * v['planted_pct'], 3), 'Independent mass'))
            rows.append((x, round(v['f_pair'] * v['planted_pct'], 3), 'Catalogue mass'))
    return rows


if __name__ == '__main__':
    with open(os.path.join(HERE, 'chart.csv'), 'w', newline='\n') as f:
        f.write('planted,seen,kind\n')
        for row in chart_rows():
            f.write('%s,%s,%s\n' % row)
