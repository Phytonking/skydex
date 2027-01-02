"""make_tables.py : makes the four small tables from the public lists. Not needed to check the numbers (check.py does that from the tables).
Usage: python3 make_tables.py JAPAN GMN
JAPAN = a folder with 007a.zip to 025a.zip from https://www.astro.sk/iaumdcDB/public/data/SNMv3/ (72 MB in all)
GMN = a folder with the four files named in FILES below, from https://globalmeteornetwork.org/data/traj_summary_data/daily/ (9 MB)
Plain Python, no network, about half a minute."""
import csv, io, math, os, sys, zipfile
RA, DEC, SPEED, SUN = 338.6, -26.3, 56.0, 104.85      # the page's stream, and the Sun's longitude on that evening
FILES = ['traj_summary_%s.txt' % x for x in ('20240705_solrange_104.0-105.0', '20240706_solrange_105.0-106.0', '20260706_solrange_104.0-105.0', '20260707_solrange_105.0-106.0')]
EPS = math.radians(23.4392911); HERE = os.path.dirname(os.path.abspath(__file__))
def vector(ra, dec):
    a, d = math.radians(ra), math.radians(dec); return math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)
def with_sun(ra, dec, sun):                            # ecliptic direction, turned back by the Sun's longitude
    x, y, z = vector(ra, dec); y, z = y * math.cos(EPS) + z * math.sin(EPS), z * math.cos(EPS) - y * math.sin(EPS); s = math.radians(sun)
    return x * math.cos(s) + y * math.sin(s), y * math.cos(s) - x * math.sin(s), z
def angle(p, q): return math.degrees(math.acos(max(-1, min(1, sum(a * b for a, b in zip(p, q))))))
fixed, moving = vector(RA, DEC), with_sun(RA, DEC, SUN)
def save(name, head, rows):
    with open(os.path.join(HERE, name), 'w', newline='') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(rows)

years, evening, fits = [], [], []
for year in range(2007, 2026):
    z = zipfile.ZipFile(os.path.join(sys.argv[1], '%03da.zip' % (year - 2000))); name = [n for n in z.namelist() if n.endswith('_S.csv')][0]
    rows = csv.reader(io.TextIOWrapper(z.open(name), encoding='utf-8', errors='replace')); next(rows); n = same = evening_n = ring = 0
    for r in rows:
        r = [c.strip() for c in r]; day, clock, mjd, sun, ra, ra_err, dec, dec_err, v, v_err = r[0], r[1], *map(float, r[2:10])
        if abs((sun - SUN + 180) % 360 - 180) > 10: continue
        n += 1; same += 104.80 <= sun <= 104.93; late = 17.5 / 24 <= mjd % 1 < 20.5 / 24; evening_n += late
        a, b = angle(vector(ra, dec), fixed), angle(with_sun(ra, dec, sun), moving); ok = abs(v - SPEED) <= 3.5
        if ok and late and b < 15 and day != '2024/07/06': ring += 1
        line = [day, clock, r[3], r[4], r[5], r[6], r[7], r[8], '%.2f' % a, '%.2f' % b]
        if day == '2024/07/06' and late: evening.append(line)
        if ok and min(a, b) < 3: fits.append(line + [r[14], r[15], r[21], r[22], r[34], r[35]])
    years.append([year, n, same, evening_n, ring])
head = ['day_utc', 'time_utc', 'sun_longitude_deg', 'ra_deg', 'ra_error_deg', 'dec_deg', 'dec_error_deg', 'speed_kms', 'distance_deg', 'distance_moving_with_sun_deg']
save('japan_years.csv', ['year', 'entries_within_10_deg_of_sun_longitude', 'entries_at_same_place_104.80_to_104.93', 'entries_17:30_to_20:30_utc', 'of_these_within_15_deg_and_3.5_kms_without_6_july_2024'], years)
save('japan_evening.csv', head, sorted(evening, key=lambda r: r[1]))
save('japan_fits.csv', head + ['closest_to_sun_au', 'closest_to_sun_error_au', 'tilt_deg', 'tilt_error_deg', 'cameras', 'direction_error_deg'], fits)
gmn = []
for f in FILES:
    for l in open(os.path.join(sys.argv[2], f), errors='replace'):
        c = [x.strip() for x in l.split(';')]
        if l.startswith('#') or len(c) < 80: continue
        t = c[2][:19]; south = any(s[:2] in ('AU', 'NZ') for s in c[-1].split(','))
        if c[4] == 'M26Y20' or ('2024-07-06 17:30' <= t < '2024-07-06 20:30' and south): gmn.append([c[0], t, c[5], c[7], c[8], c[9], c[10], c[15], c[37], c[4] if c[4] == 'M26Y20' else '', c[-1]])
save('gmn_label.csv', ['id', 'time_utc', 'sun_longitude_deg', 'ra_deg', 'ra_error_deg', 'dec_deg', 'dec_error_deg', 'speed_kms', 'closest_to_sun_au', 'label_M2026-Y20', 'stations'], gmn)
print(len(evening), 'entries that evening;', len(fits), 'fit;', len(gmn), 'rows of the Global Meteor Network')
