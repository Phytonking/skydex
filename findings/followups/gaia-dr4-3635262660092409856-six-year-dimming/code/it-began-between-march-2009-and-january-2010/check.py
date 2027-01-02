"""Counts the numbers of the follow-up again from the tables beside it.   python3 check.py
Plain Python, no network, a few seconds. It says for each number whether it is the one in the text."""
import csv
import datetime
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
bad = []


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def say(what, value, text):
    ok = value == text
    if not ok:
        bad.append(what)
    print("  %-84s %-26s %s" % (what, value, "as in the text" if ok else "THE TEXT SAYS %s" % text))


def middle(values):
    v = sorted(x for x in values if x is not None)
    return (v[len(v) // 2] + v[(len(v) - 1) // 2]) / 2 if v else None


def minus(a, b):
    return None if a is None or b is None else a - b


def date(mjd):
    d = datetime.date(1858, 11, 17) + datetime.timedelta(days=int(mjd))
    return "%d %s %d" % (d.day, d.strftime("%B"), d.year)


# ---------------------------------------------------------------- brightness in every picture
STEP = 54950                                   # between 18 March 2009 and 11 January 2010
rows = table("brightness.csv")
days = [float(r["day_MJD"]) for r in rows]
chip = [r["chip"] for r in rows]
names = ["neighbor_%d" % k for k in range(1, 9)]
light = {n: [float(r[n]) if r[n] else None for r in rows] for n in ["red_dwarf"] + names}
P = range(len(rows))


def steady(stars):
    "the middle brightness of every neighbor, and what each picture as a whole is off by"
    core = [s for s in stars if sum(light[s][p] is not None for p in P) > .5 * len(rows)]
    whole = [middle([light[s][p] for s in core]) for p in P]
    own = {s: middle([minus(light[s][p], whole[p]) for p in P]) for s in core}
    for _ in range(5):
        whole = [middle([minus(light[s][p], own[s]) for s in core]) for p in P]
        own = {s: middle([minus(light[s][p], whole[p]) for p in P]) for s in core}
    return {s: middle([minus(light[s][p], whole[p]) for p in P]) for s in stars}


own = steady(names)
off = {s: [minus(light[s][p], own[s]) for p in P] for s in names}


def against(star, others):
    "the star's brightness in every picture with at least three of the others, minus the middle of what these are off by"
    out = []
    for p in P:
        v = [off[s][p] for s in others if off[s][p] is not None]
        out.append(light[star][p] - middle(v) if len(v) >= 3 and light[star][p] is not None else None)
    return out


def nights(values):
    "middle of each night; zero = the middle of 2003 to March 2009"
    z = middle([v for v, d in zip(values, days) if d < STEP])
    out = {}
    for v, d in zip(values, days):
        if v is not None:
            out.setdefault(int(d), []).append(v - z)
    return {m: middle(v) for m, v in sorted(out.items())}


dwarf = nights(against("red_dwarf", names))
before, after = [v for m, v in dwarf.items() if m < STEP], [v for m, v in dwarf.items() if m > STEP]
span = lambda v: "%+.2f to %+.2f" % (min(v), max(v))
at = lambda y, m, d: dwarf[(datetime.date(y, m, d) - datetime.date(1858, 11, 17)).days]
in_time = lambda a, b: [v for m, v in dwarf.items() if (datetime.date(*a) - datetime.date(1858, 11, 17)).days <= m <= (datetime.date(*b) - datetime.date(1858, 11, 17)).days]

print("The red dwarf, magnitudes fainter than the middle of 2003 to March 2009")
say("nights up to March 2009", str(len(before)), "27")
say("their values", span(before), "-0.02 to +0.04")
say("last of them, and next one", "%s, %s" % (date(max(m for m in dwarf if m < STEP)), date(min(m for m in dwarf if m > STEP))), "18 March 2009, 11 January 2010")
say("nights from 2010 on", str(len(after)), "29")
say("faintest step of them", "%.2f" % min(after), "0.07")
say("11 January and 21 April 2010", "%.2f %.2f" % (at(2010, 1, 11), at(2010, 4, 21)), "0.12 0.21")
v = in_time((2011, 1, 1), (2012, 12, 31))
say("January 2011 to April 2012", "%d nights, %s" % (len(v), span(v)), "14 nights, +0.08 to +0.15")
v = in_time((2013, 1, 1), (2013, 12, 31))
say("March and April 2013", "%d nights, %s" % (len(v), span(v)), "7 nights, +0.14 to +0.20")
say("7, 11, 13 and 29 March 2014", " ".join("%.2f" % at(2014, 3, d) for d in (7, 11, 13, 29)), "0.43 0.18 0.24 0.13")
say("28 March and 1 April 2015", "%.2f %.2f" % (at(2015, 3, 28), at(2015, 4, 1)), "0.07 0.08")
say("the three pictures of 7 March 2014 differ by", "%.3f" % (lambda v: max(v) - min(v))([a for a, d in zip(against("red_dwarf", names), days) if int(d) == 56723]), "0.015")
year = lambda m: 2000 + (m - 51544.5) / 365.25
say("years from these two nights to early February 2016", "%.1f to %.1f" % (2016.1 - year(55207), 2016.1 - year(54908)), "6.1 to 6.9")

print("\nThe eight neighbors, each treated like the red dwarf")
star = {r["name"]: r for r in table("stars.csv")}
steps, far = {}, {}
for s in names:
    n = nights(against(s, [o for o in names if o != s]))
    b, a = [v for m, v in n.items() if m < STEP], [v for m, v in n.items() if m > STEP]
    steps[s], far[s] = middle(a) - middle(b), max(abs(v - middle(n.values())) for v in n.values())
    print("     %s: r %.1f, g-i %.1f, %2d and %2d nights, step %+.3f, farthest night %.3f" % (s, float(star[s]["r"]), float(star[s]["g"]) - float(star[s]["i"]), len(b), len(a), steps[s], far[s]))
say("largest step of a neighbor, below", "%.2f" % (math.ceil(100 * max(abs(v) for v in steps.values())) / 100), "0.01")
say("step of the red dwarf", "%.2f" % (middle(after) - middle(before)), "0.13")
bright = [s for s in names if float(star[s]["r"]) < 17]
say("farthest night of the five brighter and the three fainter ones", "%.2f %.2f" % (max(far[s] for s in bright), max(far[s] for s in names if s not in bright)), "0.03 0.07")
color = lambda s: "%.1f" % (float(star[s]["g"]) - float(star[s]["i"]))
say("color g-i of the red dwarf and of neighbor 6", "%s %s" % (color("red_dwarf"), color("neighbor_6")), "2.4 2.3")
alone = [minus(a, b) for a, b in zip(light["red_dwarf"], light["neighbor_6"])]
z = middle([v for v, d in zip(alone, days) if d < STEP])
say("against neighbor 6 alone, pictures of 11 January 2010", " ".join("%.2f" % (v - z) for v, d in zip(alone, days) if int(d) == 55207), "0.12 0.11")
say("the same, 21 April 2010", " ".join("%.2f" % (v - z) for v, d in zip(alone, days) if int(d) == 55307), "0.23 0.21 0.21")
n = nights(alone)
say("the same, all nights: before, after", "%s, %s" % (span([v for m, v in n.items() if m < STEP]), span([v for m, v in n.items() if m > STEP])), "-0.02 to +0.02, +0.07 to +0.39")

print("\nThe four chips of the camera")
on = {m: c for m, c in zip([int(d) for d in days], chip)}
for c, text in (("1", "0.00 0.10"), ("2", "-0.01 0.12"), ("3", "0.02 0.14"), ("4", "0.01 0.14")):
    say("chip %s, before and after" % c, "%.2f %.2f" % tuple(round(middle([v for m, v in dwarf.items() if on[m] == c and (m < STEP) == w]), 2) + 0. for w in (True, False)), text)

print("\nInfrared: VISTA (2 July 2010) against 2MASS (30 January 1999)")
num = lambda r, k: float(r[k]) if r[k] else None
pairs = table("infrared.csv")
for band, text in (("J", "0.14, 41 neighbors, scatter 0.03"), ("H", "0.12, 36 neighbors, scatter 0.04"), ("Ks", "0.12, 31 neighbors, scatter 0.04")):
    me = pairs[0]
    use = []
    for r in pairs[1:]:
        a, e, b, j, k = num(r, band + "_1999"), num(r, "e_%s_1999" % band), num(r, band + "_2010"), num(r, "J_1999"), num(r, "Ks_1999")
        if None not in (a, e, b, j, k) and e < .06 and 12 < a < num(me, band + "_1999") + 1.2:
            use.append((j - k, b - a))
    keep = use
    for _ in range(6):                          # straight line in color through the neighbors
        x, y = [q[0] for q in keep], [q[1] for q in keep]
        mx, my = sum(x) / len(x), sum(y) / len(y)
        slope = sum((p - mx) * (q - my) for p, q in keep) / sum((p - mx) ** 2 for p in x)
        rest = lambda q: q[1] - my - slope * (q[0] - mx)
        wide = 1.48 * middle([abs(rest(q)) for q in keep])
        keep = [q for q in use if abs(rest(q)) < 3.5 * max(wide, .015)]
    wide = 1.48 * middle([abs(rest(q)) for q in keep])
    say("%s: fainter by, neighbors" % band, "%.2f, %d neighbors, scatter %.2f" % (rest((num(me, "J_1999") - num(me, "Ks_1999"), num(me, band + "_2010") - num(me, band + "_1999"))), len(keep), wide), text)

# the table for the chart
chart = []
other = nights(against("neighbor_6", [o for o in names if o != "neighbor_6"]))
for kind, n in (("the red dwarf", dwarf), ("a neighbor of nearly the same color", other)):
    for m, v in n.items():
        k = [p for p in P if int(days[p]) == m and light["red_dwarf" if n is dwarf else "neighbor_6"][p] is not None]
        chart.append([kind, (datetime.date(1858, 11, 17) + datetime.timedelta(days=m)).isoformat(), "%.3f" % year(m + .3), "%.3f" % v, str(len(k))])
file = os.path.join(HERE, "nights.csv")
if os.path.exists(file):
    say("\n  nights.csv holds the same values", str([list(r.values()) for r in table("nights.csv")] == chart), "True")
else:
    with open(file, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["star", "night", "year", "magnitudes_fainter", "pictures"])
        w.writerows(chart)

print("\n" + ("everything agrees with the text" if not bad else "DIFFERENT FROM THE TEXT: " + "; ".join(bad)))
