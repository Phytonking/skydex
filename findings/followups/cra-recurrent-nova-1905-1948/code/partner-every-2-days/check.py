"""Counts the numbers of the follow-up again. Plain Python, no network, only the tables in this folder.
With the word "write" it also writes folded.csv, the numbers in the chart."""
import csv
import math
import os
import sys
from statistics import mean, median, stdev

HERE = os.path.dirname(os.path.abspath(__file__))
PERIOD, START = 2.233541, 1659.9351  # the clock: days, and the middle of dip 0 (barycentric Julian date - 2,457,000)


def table(name):
    return list(csv.DictReader(open(os.path.join(HERE, name))))


def off(t, period=PERIOD, start=START):
    """Days from the nearest expected middle of a dip."""
    return (t - start + period / 2) % period - period / 2


def line(n, t, e):
    """Straight line t = start + period * n. Returns period, its error, start, error function."""
    w = [x ** -2 for x in e]
    m = sum(a * b for a, b in zip(w, n)) / sum(w)
    c = sum(a * b for a, b in zip(w, t)) / sum(w)
    s = sum(a * (b - m) ** 2 for a, b in zip(w, n))
    p = sum(a * (b - m) * (x - c) for a, b, x in zip(w, n, t)) / s
    return p, s ** -0.5, c - p * m, lambda k: math.hypot(sum(w) ** -0.5, s ** -0.5 * (k - m))


def widened(n, t, e):
    """The same, with one more error added in square until the points fit the line."""
    low, high = 0.0, 1.0
    for _ in range(60):
        x = (low + high) / 2
        q = [math.hypot(a, x) for a in e]
        p, _, s, _ = line(n, t, q)
        chi = sum(((b - s - p * a) / c) ** 2 for a, b, c in zip(n, t, q))
        low, high = (x, high) if chi > len(n) - 2 else (low, x)
    return (high,) + line(n, t, [math.hypot(a, high) for a in e])


print("1. THE CLOCK")
dips = table("dip_times.csv")
for name, rows in (("four sectors", [d for d in dips if d["in_the_clock"] == "yes"]), ("with 2026", dips)):
    n, t, e = ([float(d[k]) for d in rows] for k in ("cycle", "middle_btjd", "formal_error_days"))
    x, p, ep, s, err = widened(n, t, e)
    print(f"  {name}: {p:.6f} +- {ep:.6f} days, start {s:.4f}, dips early or late by {x:.3f} days beyond their errors;",
          f"clock good to {err(-182):.3f} days in May 2018, {err(1257):.3f} in March 2027")

light = {}
for r in table("tess_half_hours.csv"):
    light.setdefault(int(r["sector"]), []).append((float(r["btjd"]), float(r["light_electrons_per_second"])))
four = [d for d in dips if d["in_the_clock"] == "yes"]
rest = [[d for d in four if d is not out] for out in four]
print("  one sector left out:", ", ".join(f"{line([float(d['cycle']) for d in r], [float(d['middle_btjd']) for d in r], [math.hypot(float(d['formal_error_days']), 0.017) for d in r])[0]:.6f}" for r in rest))
print("  the same from the half hours, another shape of dip (straight sides, 0.5 days long):")
own = []
for sector, rows in light.items():
    best = (1e99,)
    k = round((mean(t for t, _ in rows) - START) / PERIOD)
    for step in range(-60, 61):
        x = step * 0.002
        m = [min(1.0, max(0.0, (0.25 - abs(off(t - x))) / 0.22)) for t, _ in rows]
        a, b = mean(m), mean(f for _, f in rows)
        sm, sf = sum((v - a) ** 2 for v in m), sum((v - a) * (f - b) for v, (_, f) in zip(m, rows))
        left = sum((f - b) ** 2 for _, f in rows) - sf * sf / sm
        best = min(best, (left, x, -sf / sm))
    own.append((k, START + k * PERIOD + best[1], best[2]))
    print(f"    sector {sector}: middle {own[-1][1]:.3f}, {best[1]*1440:+.0f} minutes from the clock, depth {best[2]:.0f} electrons per second")
p, ep, s, _ = line([o[0] for o in own[:4]], [o[1] for o in own[:4]], [0.017] * 4)
print(f"    period {p:.6f} +- {ep:.6f}, start {s:.4f}")

print("2. IS IT HALF OR DOUBLE THE PERIOD?")


def depth(rows, middle):
    part = [(t - middle, f) for t, f in rows if abs(t - middle) < 0.5]
    inside, before, after = ([f for d, f in part if a < d < b] for a, b in ((-0.09, 0.09), (-0.5, -0.28), (0.28, 0.5)))
    return (mean(before) + mean(after)) / 2 - mean(inside) if min(map(len, (inside, before, after))) >= 5 else None


for sector, rows in light.items():
    first, last = (int((rows[i][0] - START) // PERIOD) for i in (0, -1))
    every = {n: depth(rows, START + n * PERIOD) for n in range(first - 1, last + 3)}
    half = [d for d in (depth(rows, START + (n + 0.5) * PERIOD) for n in range(first - 1, last + 3)) if d is not None]
    even, odd = ([d for n, d in every.items() if n % 2 == q and d is not None] for q in (0, 1))
    print(f"  sector {sector}: even dips {mean(even):.0f} +- {stdev(even)/len(even)**.5:.0f}, odd dips {mean(odd):.0f} +- {stdev(odd)/len(odd)**.5:.0f},",
          f"half way between two dips {mean(half):.0f} +- {stdev(half)/len(half)**.5:.0f} electrons per second")

groups = {"2019 and 2021": (13, 39), "2023 and 2025": (66, 93), "2026": (104,)}
level = {s: median(f for t, f in rows if abs(off(t)) > 0.3) for s, rows in light.items()}


def folded(sectors, width):
    count = round(PERIOD / width)
    boxes = [[] for _ in range(count)]
    for s in sectors:
        for t, f in light[s]:
            boxes[min(count - 1, int((off(t) + PERIOD / 2) / PERIOD * count))].append((round((t - START) / PERIOD), f - level[s]))
    out = []
    for i, box in enumerate(boxes):
        per_dip = [mean(f for k, f in box if k == n) for n in {k for k, _ in box}]
        out.append(((i + 0.5) / count * PERIOD - PERIOD / 2, mean(f for _, f in box), stdev(per_dip) / len(per_dip) ** 0.5))
    return out


fine = folded((13, 39), 0.03)
deepest = min(y for _, y, _ in fine)
low = [x for x, y, _ in fine if y < deepest / 2 and abs(x) < 0.3]
length = low[-1] - low[0] + PERIOD / len(fine)
print(f"  2019 and 2021: the dip is {length:.2f} days long at half its depth")

print("3. MAY 2018, DARK ENERGY CAMERA (clock fixed before)")
camera = table("dark_energy_camera.csv")
NIGHTS = {"10 May": 58248, "12 May": 58250, "19 May": 58257, "21 May": 58259}


def seen(star, band, night):
    return [r for r in camera if r["star"] == star and r["filter"] == band and math.floor(float(r["mjd"]) - 0.2) == NIGHTS[night]]


stars = list(dict.fromkeys(r["star"] for r in camera))
for band, inside, outside in (("i", "10 May", ["12 May"]), ("z", "10 May", ["12 May"]), ("g", "19 May", ["12 May", "21 May"]), ("r", "19 May", ["12 May", "21 May"])):
    text = []
    for star in stars:
        a = mean(float(r["magnitude"]) for r in seen(star, band, inside))
        b = [mean(float(r["magnitude"]) for r in seen(star, band, n)) for n in outside]
        text.append(f"{star} {a:.2f} against {', '.join(f'{v:.2f}' for v in b)}: {a - mean(b):+.2f}")
    print(f"  {band}, {inside} (" + f"{off(float(seen('nova', band, inside)[0]['btjd'])):+.2f} days) against", " and ".join(f"{n} ({off(float(seen('nova', band, n)[0]['btjd'])):+.2f})" for n in outside), "|", " | ".join(text))
print("  cycle numbers of 10 and 19 May:", ", ".join(str(round((float(seen("nova", b, n)[0]["btjd"]) - START) / PERIOD)) for b, n in (("i", "10 May"), ("g", "19 May"))))
print("  share of the light lost: " + ", ".join(f"{m} magnitudes = {1-10**(-.4*m):.0%}" for m in (2.08, 1.61, 0.98)))

print("  Other counts of the cycles:")
t = [float(d["middle_btjd"]) for d in four]
e = [math.hypot(float(d["formal_error_days"]), 0.017) for d in four]
for guess in (2.2405, 2.2335, 2.2266):
    n = [round((x - t[0]) / guess) for x in t]
    p, _, s, _ = line(n, t, e)
    where = [f"{k} {off(mean(float(r['btjd']) for r in camera if r['star'] == 'nova' and math.floor(float(r['mjd'])-0.2) == v), p, s):+.2f}" for k, v in NIGHTS.items()]
    print(f"    {p:.4f} days: {', '.join(where)}; the dip of 2026 {off(float(dips[4]['middle_btjd']), p, s):+.2f} days")

times = {k: [float(r["btjd"]) for r in camera if r["star"] == "nova" and math.floor(float(r["mjd"]) - 0.2) == v] for k, v in NIGHTS.items()}
hits = 0
for i in range(20000):
    s = i / 20000 * PERIOD
    hits += all(abs(off(x, PERIOD, s)) < 0.12 for k in ("10 May", "19 May") for x in times[k]) and all(abs(off(x, PERIOD, s)) > 0.24 for k in ("12 May", "21 May") for x in times[k])
print(f"  a wrong clock with the same period puts the four nights right in {hits/200:.2f} of 100 cases")

gaia = [(float(r["btjd"]), float(r["g_mag"])) for r in table("gaia_visits.csv")]
quiet = [(t, g) for t, g in gaia if t > 470 and abs(off(t)) >= 0.25]
pairs = [abs(b[1] - a[1]) >= 0.5 for i, a in enumerate(quiet) for b in quiet[i + 1:] if 1 <= b[0] - a[0] <= 12]
print(f"  the star's own restlessness: {sum(pairs)} of {len(pairs)} pairs of Gaia's visits outside the dips, 1 to 12 days apart, differ by 0.5 or more: chance {(sum(pairs)/len(pairs)/2)**2:.1%}")

print("4. GAIA")
print(f"  {len(gaia)} visits, G {min(g for _, g in gaia):.1f} to {max(g for _, g in gaia):.1f}; until April 2016 middle {median(g for t, g in gaia if t < 510):.1f}")
for a, b in zip(gaia, gaia[1:]):
    if b[0] - a[0] < 0.1 and abs(b[1] - a[1]) > 1:
        print(f"  jump from {a[1]:.1f} to {b[1]:.1f} within {(b[0]-a[0])*24:.1f} hours, {off(a[0]):+.2f} to {off(b[0]):+.2f} days from the middle of a dip")
print("  faint state, August 2017:", ", ".join(f"{g:.2f} at {off(t):+.2f}" for t, g in gaia if 978 < t < 980))

print("5. SIZE, DISTANCE, PEAKS")


def room(m2, m1):
    """Room for the partner (Roche lobe, Eggleton 1983) in solar radii, and the distance between the two stars."""
    q, apart = m2 / m1, 4.2083 * ((m1 + m2) * PERIOD ** 2) ** (1 / 3)
    return apart * 0.49 * q ** (2 / 3) / (0.6 * q ** (2 / 3) + math.log(1 + q ** (1 / 3))), apart


sizes = [room(m2, m1)[0] for m2 in (0.5, 0.8, 1.1, 1.4) for m1 in (1.0, 1.2, 1.35)]
print(f"  partner of 0.5 to 1.4 Suns beside a white dwarf of 1.0 to 1.35: {min(sizes):.1f} to {max(sizes):.1f} times the Sun's size. Beside a black hole of 6: {room(.5, 6)[0]:.1f} to {room(1.4, 6)[0]:.1f}")
wide = [math.sin(math.pi * length / PERIOD) * room(m2, m1)[1] for m2 in (0.5, 1.4) for m1 in (1.0, 1.35)]
print(f"  from the length of the dip alone, seen edge-on: at least {min(wide):.1f} to {max(wide):.1f}")


def hidden(m2, m1, tilt, share, hot):
    """Share of the light of a flat, round disk behind the partner (a ball that fills its room) in the middle of the dip."""
    size, apart = room(m2, m1)
    edge, lean = share * room(m1, m2)[0], math.cos(math.radians(tilt))
    all_light = gone = 0.0
    for j in range(100):
        r = edge * 10 ** (-3 + 3 * (j + 0.5) / 100)
        light_here = r * r * (1 / (math.exp(min(700, 14388 / (0.48 * 5000 * (r / edge) ** -0.75))) - 1) if hot else 1)  # hot: 5,000 degrees at the edge
        for k in range(72):
            x, y = r * math.cos(math.pi * k / 36), r * math.sin(math.pi * k / 36)
            all_light += light_here
            gone += light_here * (x * x + ((y - apart) * lean) ** 2 < size ** 2)
    return gone / all_light


for tilt in (76, 80, 85, 90):
    h = [hidden(m2, m1, tilt, share, hot) for m2, m1 in ((0.5, 1.0), (0.8, 1.2), (1.4, 1.35)) for share in (0.6, 0.85) for hot in (False, True)]
    print(f"  a disk of 60 to 85% of its room, seen {90-tilt} degrees from edge-on: {min(h):.0%} to {max(h):.0%} hidden")
FAINTEST, DUST_G, DUST_B = max(g for _, g in gaia), 0.275, 0.455  # magnitudes; dust from E(B-V) 0.111
GIANTS = (6.22, 5.91)  # absolute G + 5 log(size) of swollen stars of 4,330 and 4,560 degrees (see README)
far = [FAINTEST - 2.5 * math.log10(share) - DUST_G - (x - 5 * math.log10(r)) for share in (1.0, 0.4) for x in GIANTS for r in (min(sizes), max(sizes))]
print(f"  distance {10**(min(far)/5-2):.0f} to {10**(max(far)/5-2):.0f} kiloparsecs; peaks of 9.4 and 9.2 (blue) at absolute magnitude {9.4-DUST_B-min(far):.1f} to {9.2-DUST_B-max(far):.1f}")
print(f"  height below the plane of the Milky Way: {10**(min(far)/5-2)*math.sin(math.radians(8.88)):.1f} to {10**(max(far)/5-2)*math.sin(math.radians(8.88)):.1f} kiloparsecs")

if "write" in sys.argv:
    with open(os.path.join(HERE, "folded.csv"), "w") as h:
        h.write("years,days_from_middle,light,plus_minus\n")
        for name, sectors in groups.items():
            for x, y, d in folded(sectors, 0.08):
                h.write(f"{name},{x:.3f},{y:.1f},{d:.1f}\n")
