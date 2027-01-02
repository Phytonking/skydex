"""Counts the numbers of the text again from the attached tables and compares them. Plain Python 3, a few seconds.
run: python3 check.py          (python3 check.py make   writes carbon-dioxide.csv and chart.csv anew)"""
import csv
import math
import os
import statistics as st
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
AU, PLANCK, LIGHT, KG = 1.495978707e11, 6.62607e-34, 2.998e8, 18.015 * 1.6605e-27
COMETS = {  # day, distance from the Sun and from Webb in au, printed by others: carbon dioxide for 100 of water, water in molecules a second
    "22P": ("2022-08-25", 2.183, 1.421, "18 (AKARI, 2009)", ""),
    "3I, August 2025": ("2025-08-06", 3.32, 2.73, "760 to 800", ""),
    "C/2025 K1": ("2026-01-07", 1.95, 1.525, "", ""),
    "C/2025 K1, piece D": ("2026-01-07", 1.95, 1.525, "", ""),
    "238P": ("2022-09-08", 2.428, 2.091, "below 0.7", "9.9e24"),
    "133P, June 2024": ("2024-06-12", 2.674, 1.973, "below 0.7", "1.9e25"),
    "133P, October 2024": ("2024-10-14", 2.747, 2.271, "below 0.9", "1.4e25"),
    "358P": ("2024-01-08", 2.416, 2.183, "below 0.2", "5.0e25"),
    "457P": ("2024-09-20", 2.335, 2.171, "", "below 2.0e24"),
    "210P": ("2026-02-17", 1.608, 1.247, "", "")}
good = bad = 0


def read(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def same(what, got, text):
    """got: counted here, text: as the text or the README has it"""
    global good, bad
    ok = got == text
    good, bad = good + ok, bad + (not ok)
    print("ok   " if ok else "WRONG", what + ":", got, "" if ok else "(text: %s)" % (text,))


def column(r, d, circle, life):
    """molecules in the circle when one a second leaves the nucleus: straight flight at 0.8 km/s over the root of r, life in seconds times r squared"""
    v, radius, n, k = 800 / r ** .5, circle / 206265 * d * AU, 300, 150
    reach = v * life * r * r
    angle = [1 / math.cos((i + .5) / k * math.pi / 2) / reach for i in range(k)]
    return sum(sum(math.exp(-(j + .5) / n * radius * a) for a in angle) / k for j in range(n)) * 2 * math.pi / (4 * v) * radius / n


def solve(m, b):
    """Gauss, for a few unknowns"""
    a = [row[:] + [y] for row, y in zip(m, b)]
    for i in range(len(a)):
        p = max(range(i, len(a)), key=lambda q: abs(a[q][i]))
        a[i], a[p] = a[p], a[i]
        for q in range(len(a)):
            if q != i:
                f = a[q][i] / a[i][i]
                a[q] = [u - f * w for u, w in zip(a[q], a[i])]
    return [a[i][-1] / a[i][i] for i in range(len(a))]


def fit(light, middle, wide, span, degree):
    """a bell curve of fixed color and width on a curve. Returns its height, the error, and the light without the curve"""
    pts = [(q, s) for q, s in light if abs(q - middle) < span and math.isfinite(s)]
    rows = [[math.exp(-.5 * ((q - middle) / (wide / 2.3548)) ** 2)] + [((q - middle) / span) ** k for k in range(degree + 1)] for q, _ in pts]
    n = degree + 2
    m = [[sum(r[i] * r[j] for r in rows) for j in range(n)] for i in range(n)]
    p = solve(m, [sum(r[i] * s for r, (_, s) in zip(rows, pts)) for i in range(n)])
    left = [s - sum(a * b for a, b in zip(p, r)) for r, (_, s) in zip(rows, pts)]
    x, y = left[1:], left[:-1]
    mx, my = st.mean(x), st.mean(y)
    alike = max(0, sum((a - mx) * (b - my) for a, b in zip(x, y)) / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)))
    error = math.sqrt(sum(v * v for v in left) / (len(pts) - n) * solve(m, [1] + [0] * (n - 1))[0] * (1 + alike) / (1 - alike))
    return p[0], error, [(q, v + p[0] * r[0]) for (q, _), v, r in zip(pts, left, rows)]


def watt(height, wide, middle):
    return height * wide * 1.0645e-6 * LIGHT / (middle * 1e-6) ** 2 * 1e-32


def rate(w, r, d, cloud, glow, color):
    """light -> molecules a second. glow: photons a molecule sends out per second at the Earth's distance"""
    return w * 4 * math.pi * (d * AU) ** 2 / (cloud * glow / r ** 2 * PLANCK * LIGHT / (color * 1e-6))


light = {}
for q in read("spectra.csv"):
    light.setdefault((q["comet"], float(q["circle_arcsec"])), []).append((float(q["micrometers"]), float(q["light_1e-32_W_per_m2_Hz"])))
result = {}
for (name, circle), s in light.items():
    _, r, d, _, _ = COMETS[name]
    w, c = fit(s, 2.675, .11, .25, 1), fit(s, 4.262, .06, .3, 2)
    k1, k2 = column(r, d, circle, 83000.), column(r, d, circle, 5e5)
    water, dw = (rate(watt(v, .11, 2.675), r, d, k1, 3.2e-4, 2.68) for v in w[:2])
    gas, dg = (rate(watt(v, .06, 4.262), r, d, k2, 2.6e-3, 4.26) for v in c[:2])
    share, error = 100 * gas / water, 100 * math.hypot(dg / water, gas / water * dw / water)
    result[name, circle] = dict(water=water, dw=dw, kg=water * KG, share=share, error=error, top=max(share, 0) + 3 * error, curves=(w, c))

if sys.argv[1:] == ["make"]:
    with open(os.path.join(HERE, "carbon-dioxide.csv"), "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["comet", "day", "sun_au", "webb_au", "circle_arcsec", "water_1e25_molecules_per_s", "error", "water_kg_per_s", "carbon_dioxide_per_100_water", "error_of_it", "at_most", "printed_carbon_dioxide", "printed_water_molecules_per_s"])
        for (name, circle), v in result.items():
            day, r, d, pc, pw = COMETS[name]
            out.writerow([name, day, r, d, circle, "%.2f" % (v["water"] / 1e25), "%.2f" % (v["dw"] / 1e25), "%.2f" % v["kg"], "%.2f" % v["share"], "%.2f" % v["error"], "%.2f" % v["top"], pc, pw])
    with open(os.path.join(HERE, "chart.csv"), "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["comet", "color_micrometers", "light"])
        for name, label in (("22P", "22P, ordinary"), ("238P", "238P, asteroid belt"), ("C/2025 K1", "C/2025 K1, Oort cloud"), ("210P", "210P")):
            w, c = result[name, 1.0]["curves"]
            for q, v in w[2] + c[2]:
                out.writerow([label, "%.4f" % q, "%.3f" % (v / w[0])])

two = lambda v: round(v + 1e-9, 2)
both = lambda name: [(two(result[name, q]["share"]) + 0.0, two(result[name, q]["error"])) for q in (.3, 1.0)]
top = lambda name, q=1.0: two(result[name, q]["top"])

# ---- carbon dioxide
same("210P, small and large circle", both("210P"), [(-0.02, 0.16), (-0.01, 0.04)])
same("210P, at most", (top("210P", .3), top("210P")), (0.47, 0.12))
same("that is 1 molecule for more than 200 of water, in both circles", all(result["210P", q]["top"] < .5 for q in (.3, 1.0)), True)
same("238P", both("238P"), [(-0.05, 0.18), (-0.10, 0.18)])
same("358P", both("358P"), [(0.21, 0.24), (0.52, 0.30)])
same("C/2025 K1", both("C/2025 K1"), [(-0.10, 0.07), (0.03, 0.05)])
same("22P", [(round(a, 1), round(b)) for a, b in both("22P")], [(19.8, 7), (22.4, 8)])
same("at most: 238P, 358P, K1", (top("238P"), top("358P", .3), top("C/2025 K1")), (0.53, 0.92, 0.18))
same("K1, piece D, circles of 0.3 and 0.5", [(two(result["C/2025 K1, piece D", q]["share"]), two(result["C/2025 K1, piece D", q]["error"]), two(result["C/2025 K1, piece D", q]["top"])) for q in (.3, .5)], [(0.11, 0.07, 0.31), (0.12, 0.06, 0.31)])
same("missed: 133P in June and October, at most", [round(min(result[n, q]["top"] for q in (.3, 1.0)), 1) for n in ("133P, June 2024", "133P, October 2024")], [3.4, 2.8])
threeI = [result["3I, August 2025", q]["share"] for q in (.3, 1.0)]
same("missed: 3I", [round(v) for v in threeI], [244, 302])
same("3I is too low by", (round(760 / threeI[1], 1), round(800 / threeI[0], 1)), (2.5, 3.3))
same("210P if the water were 1.6 times too high, large and small circle", [round(1.6 * result["210P", q]["top"], 2) for q in (1.0, .3)], [0.19, 0.75])
same("210P if the miss of 3I were in it, too", round(800 / threeI[0] * result["210P", 1.0]["top"], 1), 0.4)

# ---- water
for name, text in {"210P": (3.3, 3.7), "238P": (0.4, 0.5), "358P": (0.7, 0.9), "133P, June 2024": (0.4, 0.5), "133P, October 2024": (0.4, 0.4)}.items():
    same("water by the bell curve, %s, kilograms a second" % name, tuple(round(result[name, q]["kg"], 1) for q in (.3, 1.0)), text)
times = {n: [result[n, q]["water"] / float(COMETS[n][4]) for q in (.3, 1.0)] for n in ("238P", "358P", "133P, June 2024", "133P, October 2024")}
same("ours against the printed water: 238P, 358P", [[round(v, 1) for v in times[n]] for n in ("238P", "358P")], [[1.4, 1.6], [0.5, 0.6]])
same("133P, June and October", [[round(v, 1) for v in times[n]] for n in ("133P, June 2024", "133P, October 2024")], [[0.7, 0.8], [0.9, 0.9]])
summed = {}
for q in read("water.csv"):
    _, r, d, _, _ = COMETS[q["comet"]]
    c = float(q["circle_arcsec"])
    summed[q["comet"], c] = rate(float(q["water_light_W_per_m2"]), r, d, column(r, d, c, 83000.), 3.2e-4, 2.68) * KG
same("water by adding up the light: 210P in 0.2, 0.3 and 1.0 arcseconds", [round(summed["210P", c], 1) for c in (.2, .3, 1.0)], [2.4, 2.7, 3.1])
same("the same for 238P in 0.3 and 1.0", [round(summed["238P", c], 2) for c in (.3, 1.0)], [0.33, 0.39])
sums = {float(q["circle_arcsec"]): float(q["water_light_W_per_m2"]) for q in read("water.csv") if q["comet"] == "210P"}
same("growth of the light from 0.3 to 1.2 arcseconds, power", round(math.log(sums[1.2] / sums[.3]) / math.log(4), 2), 1.10)
same("circles in kilometers at 210P", [round(c / 206265 * 1.247 * AU / 1e5) * 100 for c in (.3, 1.0)], [300, 900])

# ---- SPHEREx, six days before: Webb's spectrum through SPHEREx's filters, times 9.87 for the larger circle (water_210p.py)
s = light["210P", 1.0]
a, b = st.mean(v for q, v in s if 2.45 < q < 2.57), st.mean(v for q, v in s if 2.80 < q < 2.92)
rest = [(q, v - (a + (b - a) * (q - 2.51) / .35)) for q, v in s if 2.3 < q < 3.1]
rows = read("spherex.csv")
webb = []
for q in rows:
    c = float(q["micrometers"])
    through = [math.exp(-.5 * ((x - c) / (c / 35.3 / 2.3548)) ** 2) for x, _ in rest]
    webb.append(sum(t * v for t, (_, v) in zip(through, rest)) / sum(through) * 1e-3 * 9.87)


def against(values, errors):
    """SPHEREx = times x Webb + steady light"""
    w = [1 / (e * e + (.03 * v) ** 2) for v, e in zip(values, errors)]
    m = [[sum(k * t * t for k, t in zip(w, webb)), sum(k * t for k, t in zip(w, webb))], [sum(k * t for k, t in zip(w, webb)), sum(w)]]
    return solve(m, [sum(k * t * v for k, t, v in zip(w, webb, values)), sum(k * v for k, v in zip(w, values))])[0]


ours = against([float(q["our_light_mJy"]) for q in rows], [float(q["our_error_mJy"]) for q in rows])
page = against([float(q["light_on_this_page_mJy"]) for q in rows], [.06] * 4)
same("SPHEREx needs so many times Webb's water: our light, the page's", (round(ours, 1), round(page, 2)), (1.6, 1.75))
same("closer to the Sun explains", round((1.608 / 1.533) ** 2, 1), 1.1)

# ---- without names
names = read("nameless.csv")
planted = {float(q["planted_per_100"]): q for q in names if q["what_it_was"] == "made-up"}
same("nine spectra, five made up", (len(names), len(planted)), (9, 5))
same("planted, came back (larger circle)", [(k, round(float(planted[k]["large_circle"]), 1)) for k in sorted(planted)], [(0, 0.0), (1, 1.1), (2, 2.2), (5, 5.6), (20, 22.4)])
same("210P, K1 without names", [(float(q["large_circle"]), float(q["error_large"])) for w in ("210P", "C/2025 K1") for q in names if q["what_it_was"] == w], [(0.0, 0.05), (0.04, 0.08)])

# ---- the second count from Webb's pictures
second = [{k: v if k == "comet" else float(v) for k, v in q.items()} for q in read("second-count.csv")]
pick = lambda comet, circle, plant, degrees=(1, 2): [q for q in second if q["comet"] == comet and q["circle_arcsec"] == circle and q["planted_per_100"] == plant and q["curve_degree"] in degrees]
V, E = "carbon_dioxide_per_100_water", "error"
middle = lambda rows: (two(st.median(q[V] for q in rows)), two(st.median(q[E] for q in rows)))
most = lambda rows: two(max(max(q[V], 0) + 3 * q[E] for q in rows))
same("ways to draw the background", len(pick("210P", 1.0, 0)), 18)
same("210P, curves of second degree, small and large circle", (middle(pick("210P", .3, 0, (2,))), middle(pick("210P", 1.0, 0, (2,)))), ((-0.03, 0.11), (-0.04, 0.05)))
same("210P, at most in any way, small and large circle", (most(pick("210P", .3, 0)), most(pick("210P", 1.0, 0))), (0.55, 0.29))
same("half a molecule for 100 planted, comes back in the large circle", middle(pick("210P", 1.0, .5)), (0.45, 0.07))
same("22P there, small and large circle", [round(middle(pick("22P", c, 0, (2,)))[0]) for c in (.3, 1.0)], [23, 21])

# ---- the attached results and the chart
kept = {(q["comet"], float(q["circle_arcsec"])): q for q in read("carbon-dioxide.csv")}
same("carbon-dioxide.csv agrees", set(kept) == set(result) and all(abs(float(kept[k]["carbon_dioxide_per_100_water"]) - v["share"]) < .006 and abs(float(kept[k]["at_most"]) - v["top"]) < .006 and abs(float(kept[k]["water_kg_per_s"]) - v["kg"]) < .006 for k, v in result.items()), True)
drawn = read("chart.csv")
gas = lambda label: round(max(float(q["light"]) for q in drawn if q["comet"].startswith(label) and 4.22 < float(q["color_micrometers"]) < 4.31), 1)
same("chart: highest light at carbon dioxide's color, 22P and 210P", (gas("22P"), gas("210P")), (7.7, 0.0))

print("\n%d of %d numbers agree with the text" % (good, good + bad))
raise SystemExit(bool(bad))
