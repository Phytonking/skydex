"""Three figures, drawn only from the attached CSV and JSON files."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

R = Path(__file__).resolve().parent
read = lambda n: pd.read_csv(R / (n + '.csv'))
blue, orange, ink, soft = '#257de0', '#f47230', '#1f2a33', '#66737d'
plt.rcParams.update({'font.size': 10, 'font.family': 'DejaVu Sans', 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#b9c3ca', 'text.color': ink,
                     'axes.labelcolor': ink, 'xtick.color': soft, 'ytick.color': soft, 'axes.titleweight': 'bold', 'axes.titlesize': 11,
                     'axes.axisbelow': True, 'legend.frameon': False, 'legend.fontsize': 9})


def panels(title, ratios=(1, 1)):
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.6), layout='constrained', gridspec_kw=dict(width_ratios=ratios))
    fig.suptitle('TIC 32000625: ' + title, fontsize=14, fontweight='bold')
    for a in axs:
        a.grid(axis='y', color='#e8ecef')
    return axs


def save(name):
    plt.savefig(R / (name + '.webp'), dpi=126, pil_kwargs={'quality': 90})
    plt.close()


e, c, g, r = read('events'), read('curve'), read('forecast'), json.loads((R / 'results.json').read_text())
a, b = panels('both kinds of eclipse run early and late together')
seen = c[c.triple_btjd < e.t_mid_btjd.max() + 40]
a.plot(seen.triple_btjd, seen.triple_minus_linear_min, color=soft, lw=1.3, label='Triple, best draw', zorder=1)
for k, color, mark, label in [(0, blue, 'o', 'Primary'), (1, orange, 's', 'Secondary')]:
    x = e[e.secondary == k]
    a.scatter(x.t_mid_btjd, x.linear_oc_min, color=color, marker=mark, s=22, edgecolors='white', linewidths=.6, label=label, zorder=3)
a.axhline(0, color=soft, lw=1, ls=':')
a.set(title='136 mean eclipse times, 2018–2025', xlabel='BTJD (days)', ylabel='Offset from linear clock (min)', ylim=(seen.triple_minus_linear_min.min() - 1, seen.triple_minus_linear_min.max() + 3.5))
a.legend(ncol=3, loc='upper center', columnspacing=1.2, handletextpad=.5)
b.fill_between(g.map_btjd, g.draws16_minus_linear_min, g.draws84_minus_linear_min, color=blue, alpha=.3, lw=0, label='Middle 68% of 128 draws')
b.plot(g.map_btjd, g.map_minus_linear_min, color=ink, lw=1.3, label='Best draw (MAP)')
b.axhline(0, color=soft, lw=1, ls=':', label='Linear clock')
b.set(title='Primary eclipse forecast, 2027–2029', xlabel='BTJD (days)', ylabel='Offset from linear clock (min)', ylim=(g.draws16_minus_linear_min.min() - 1, g.draws84_minus_linear_min.max() + 4))
b.legend(ncol=2, loc='upper center')
save('clock')

v, k, lit, V = read('velocities'), read('velocity_curve'), read('literature_rv'), r['rvs']
a, b = panels('velocities the fit never saw', (1.7, 1))
a.fill_between(k.btjd, k.draws16, k.draws84, color=blue, alpha=.25, lw=0, label='Middle 68% of 128 draws')
a.plot(k.btjd, k.map_star_C, color=blue, lw=1.3, label='Predicted, best draw')
a.errorbar(v.btjd_tdb, v.radial_velocity, v.radial_velocity_error, fmt='o', color=ink, ms=4.5, lw=1, label='29 Gaia visits')
for (_, x), mark in zip(lit.iterrows(), 'D^'):
    a.errorbar(x.btjd_utc, x.radial_velocity, x.radial_velocity_error, fmt=mark, color=orange, ms=7, lw=1.3, mec='white', label=f'{x.source}, archive', zorder=4)
a.set(title='Third star moving toward and away from us', xlabel='BTJD (days)', ylabel='Velocity (km/s)', ylim=(-20, 48))
a.legend(ncol=2, loc='upper center')
M = V['map_0']
bars = [('Opposite sign', M['opposite_sign']['no_free_amplitude']['chi2'], soft), ('Constant velocity', V['constant']['chi2'], soft), ('Triple,\nsize as predicted', M['star_C']['no_free_amplitude']['chi2'], blue),
        (f'Triple, size free\n(scale {M["star_C"]["free_scale"]["scale"]:.2f})', M['star_C']['free_scale']['chi2'], blue)]
y = np.arange(4)[::-1]
b.grid(False)
b.barh(y, [x[1] for x in bars], color=[x[2] for x in bars], height=.6)
for i, x in zip(y, bars):
    b.text(x[1] * 1.12, i, f'{x[1]:,.0f}', va='center', fontweight='bold')
b.set_yticks(y, [x[0] for x in bars])
b.set(xscale='log', xlim=(10, 12000), title='Misfit of 29 visits (lower is better)', xlabel='χ², log scale')
save('velocities')

s, n = read('period_scan'), json.loads((R / 'posterior.json').read_text())
a, b = panels('what the data fix, and what they do not')
for name, color, label in [('eclipses', blue, 'Eclipse times'), ('astrometry', orange, 'Gaia positions'), ('velocities', ink, 'Gaia velocities (withheld)')]:
    a.plot(s.P_out, s[name] / s[name].min(), color=color, lw=1.6, label=f'{label}, best {r["period_scan"][name]["P_out"]:.0f} d')
a.set(xscale='log', yscale='log', ylim=(.8, 2500), title='Outer period, each data set on its own', xlabel='Outer period (days)', ylabel='Misfit relative to best')
a.set_xticks([300, 500, 750, 1000, 2000, 3000], ['300', '500', '750', '1000', '2000', '3000'])
a.minorticks_off()
a.legend(loc='upper center')
edge = n['mutual_bins_deg']
b.stairs(np.array(n['posterior_share']) * 100, edge, fill=True, color=blue, alpha=.35, label='After the fit')
b.stairs(np.array(n['prior_share']) * 100, edge, color=ink, lw=1.6, ls='--', label='Assumed before the fit')
b.set(title='Tilt between the two orbits: not measured', xlabel='Mutual inclination (deg)', ylabel='Share of draws (%)', ylim=(0, 10.5), xlim=(0, 180))
b.set_xticks(range(0, 181, 30))
b.legend(loc='upper center', ncol=2)
save('limits')
