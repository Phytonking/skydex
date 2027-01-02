"""check.py : counts the numbers of the follow-up again from the tables beside it (plain Python, no network)."""
import csv, datetime, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
def table(name): return list(csv.DictReader(open(os.path.join(HERE, name))))
years, evening, fits, gmn = map(table, ('japan_years.csv', 'japan_evening.csv', 'japan_fits.csv', 'gmn_label.csv'))
Y = [[int(x) for x in r.values()] for r in years]; total = sum(r[1] for r in Y)
print('Japan, 2007 to 2025, Sun within 10 degrees of 104.85:', total, 'entries')
for r in fits: print('  fits the rule: %s %s UTC, RA %s +- %s, Dec %s +- %s, %s km/s, %s cameras; %s degrees away, %s if the direction moves with the Sun' % tuple(r[k] for k in ('day_utc', 'time_utc', 'ra_deg', 'ra_error_deg', 'dec_deg', 'dec_error_deg', 'speed_kms', 'cameras', 'distance_deg', 'distance_moving_with_sun_deg')))
print('The evening of 6 July 2024, 17:30 to 20:30 UTC:', len(evening), 'entries in Japan,', sum(float(r['distance_deg']) < 3 and abs(float(r['speed_kms']) - 56) <= 3.5 for r in evening), 'fit')
area = lambda d: 1 - math.cos(math.radians(d))
others, ring = sum(r[3] for r in Y) - len(evening), sum(r[4] for r in Y)
print('Chance: %d of %d other entries of these hours lie within 15 degrees and 3.5 km/s; for %d entries this gives %.4f inside 3 degrees' % (ring, others, len(evening), ring / others * area(3) / area(15) * len(evening)))
print('        with the one of 2009 instead: %.4f' % (len(evening) / (total - 2)))
day = [r for r in gmn if r['time_utc'].startswith('2024')]; hours = [r for r in day if r['time_utc'] >= '2024-07-06 17:30' and any(s[:2] in ('AU', 'NZ') for s in r['stations'].split(','))]
label = [r for r in gmn if r['label_M2026-Y20']]; page = '20240706181227_e860P 20240706181630_89L0e 20240706181807_BFCRD 20240706181914_gvvoY 20240706182023_v1uI0 20240706183843_yl7Rd 20240706185558_uKa16 20240706202447_CmPmq'.split()
print('Global Meteor Network, Australia and New Zealand, same three hours:', len(hours), 'meteors, with the label M2026-Y20:', sum(bool(r['label_M2026-Y20']) for r in hours))
print('  with the label on 6 July 2024:', sum(r in day for r in label), '; of the eight of the page:', sum(r['id'] in page for r in label), '; in 2026:', [r['time_utc'] for r in label if r not in day])
same = {r[0]: r[2] for r in Y}; print('Japan at the same place of the orbit (Sun 104.80 to 104.93):', {y: n for y, n in same.items() if n}, '; expected in 2016 at the share of 2024: %.1f' % (2 / same[2024] * same[2016]))
for h, m in ((18, 12), (20, 24)): print('  in 2027 (three turns of 365.25636 days later):', (datetime.datetime(2024, 7, 6, h, m) + datetime.timedelta(days=3 * 365.25636)).strftime('%d %B %Y, %H:%M UTC'))
