"""Counts the numbers of the follow-up again from the tables beside it.   python3 check.py
Plain Python, no network, a few seconds. It says for each number whether it is the one in the text."""
import csv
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
    print("  %-88s %-14s %s" % (what, value, "as in the text" if ok else "THE TEXT SAYS %s" % (text,)))


def middle(values):
    v = sorted(values)
    return (v[len(v) // 2] + v[(len(v) - 1) // 2]) / 2


# ---------------------------------------------------------------- light -> molecules
AU = 1.495979e11                        # meters
H, LIGHT = 6.62607e-34, 2.99792458e8
CIRCLE = 12.3                           # arcseconds
WATER = dict(color=2.692, life=83000, photons=3.2e-4, mass=18)      # life in seconds and photons a second for each molecule, 1 au from the Sun
CARBON = dict(color=4.26, life=500000, photons=2.6e-3, mass=44)

shape = [(float(r["color_micrometers"]), float(r["share_of_top_100K"])) for r in table("bands.csv")]


def caught(color):
    "share of the band's top that a picture at this color catches"
    for (a, p), (b, q) in zip(shape, shape[1:]):
        if a <= color <= b and b - a < .1:
            return p + (q - p) * (color - a) / (b - a)
    return 0.


def width(a, b):
    s = [q for q in shape if a <= q[0] <= b]
    return sum((s[i + 1][0] - s[i][0]) * (s[i][1] + s[i + 1][1]) / 2 for i in range(len(s) - 1))


WATER["width"], CARBON["width"] = width(2.4, 2.96), width(4.08, 4.42)


def in_circle(life, sun, earth):
    "molecules in the circle for each one that leaves the body in a second: straight flight at 0.8 km/s over the root of the distance from the Sun"
    speed = 800 / math.sqrt(sun)
    R, L = CIRCLE / 206265 * earth * AU, speed * life * sun ** 2
    total, n = L * (1 - math.exp(-R / L)), 4000                # all shells smaller than the circle
    top = math.log(40 * L / R)
    for i in range(n):                                         # larger shells: only the part in front of and behind the circle
        r = R * math.exp((i + .5) / n * top)
        total += math.exp(-r / L) * (1 - math.sqrt(1 - (R / r) ** 2)) * r * top / n
    return total / speed


def molecules(mJy, gas, sun, earth):
    "light at the top of the band -> molecules a second"
    color = gas["color"] * 1e-6
    watts = mJy * 1e-29 * LIGHT * gas["width"] * 1e-6 / color ** 2
    photons = watts * 4 * math.pi * (earth * AU) ** 2 / (H * LIGHT / color)
    return photons / (gas["photons"] / sun ** 2) / in_circle(gas["life"], sun, earth)


def kilograms(number, gas):
    return number * gas["mass"] / 6.02214e26


# ---------------------------------------------------------------- the fit
def solve(A, y):
    "least squares by hand: solution and its matrix of errors"
    n = len(y)
    M = [A[i][:] + [y[i]] + [float(i == j) for j in range(n)] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i]))
        M[i], M[p] = M[p], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for k in range(n):
            if k != i:
                M[k] = [a - M[k][i] * b for a, b in zip(M[k], M[i])]
    return [M[i][n] for i in range(n)], [[M[i][n + 1 + j] for j in range(n)] for i in range(n)]


def fit(X, light, error):
    """light = dust (first two columns of X) + gas (third column). The dust may differ by 10 in 100 from picture to picture.
    -> gas, its error, how well the fit holds (1 is as expected)"""
    dust = [abs(v) for v in light]
    for _ in range(60):
        w = [1 / (e * e + (.1 * d) ** 2) for e, d in zip(error, dust)]
        N = [[sum(u * x[i] * x[j] for u, x in zip(w, X)) for j in range(3)] for i in range(3)]
        p, K = solve(N, [sum(u * x[i] * v for u, x, v in zip(w, X, light)) for i in range(3)])
        dust = [abs(x[0] * p[0] + x[1] * p[1]) for x in X]
    left = sum(u * (v - sum(a * b for a, b in zip(x, p))) ** 2 for u, x, v in zip(w, X, light))
    return p[2], math.sqrt(K[2][2]), left / (len(light) - 3)


KEYS = ("color_micrometers", "light_mJy", "error_mJy", "fixed_light_mJy", "sun_au", "earth_au", "day_MJD")
pictures = {}
for r in table("light.csv"):
    if r["left_out"] == "" and r["light_mJy"] and r["fixed_light_mJy"]:
        visit = r["body"] + ("" if r["body"] == "2010 CA54" else " 2025" if float(r["day_MJD"]) < 61050 else " 2026")
        pictures.setdefault((visit, r["place"]), []).append([float(r[k]) for k in KEYS])


def clean(q):
    "6 in 100 of a star stay behind when the other days are taken away: taken off, and added to the error"
    return q[1] - .06 * q[3], math.hypot(q[2], .06 * q[3])


def in_band(q):
    return 2.6 <= q[0] <= 2.76


def gas(rows, which):
    "the amount by the plan's rules, or None with too few pictures -> light, error, molecules, their error, pictures in the band and beside it"
    water = which is WATER
    rows = [q for q in rows if (2.4 <= q[0] <= 2.95 if water else 3.81 < q[0] < 4.42)]
    on = [q for q in rows if (in_band(q) if water else caught(q[0]) >= .2)]
    off = [q for q in rows if (not in_band(q) if water else caught(q[0]) < .08)]
    if len(on) < 1 or len(off) < 3:
        return None
    sun, earth = middle([q[4] for q in rows]), middle([q[5] for q in rows])
    at, start, step = (2.665, 2.6, .1) if water else (4.26, 4.25, .15)
    X, light, error = [], [], []
    for q in rows:
        k = (q[5] / earth) ** 2 * ((q[4] / sun) ** 2 if water else 1)
        v, e = clean(q)
        X.append([(at / q[0]) ** 2, (at / q[0]) ** 2 * (q[0] - start) / step, caught(q[0])])
        light.append(v * k)
        error.append(e * k)
    top, e, _ = fit(X, light, error)
    return top, e, molecules(top, which, sun, earth), molecules(e, which, sun, earth), len(on), len(off)


# ---------------------------------------------------------------- bare rock in sunlight
SUN = ((.55, -26.77), (.9, -27.07), (1.235, -27.03), (1.65, -26.91), (2.16, -26.49), (2.45, -26.28), (2.66, -26.12), (3., -25.88))
# the Sun's brightness at 1 au, AB magnitudes (Willmer 2018), beyond 2.45 micrometers as of a hot body


def rock(color, sun, earth, bright):
    "light in millijansky of a body of absolute magnitude `bright`, in the Sun's color, darker by 0.04 magnitudes for each degree between Sun and Earth"
    angle = math.degrees(math.acos((sun * sun + earth * earth - 1) / (2 * sun * earth)))
    V = bright + 5 * math.log10(sun * earth) + .04 * angle
    for (a, p), (b, q) in zip(SUN, SUN[1:]):
        if a <= color <= b:
            return 3.631e6 * 10 ** (-.4 * (V + p + (q - p) * (color - a) / (b - a) + 26.77))


def times_rock(rows, bright):
    "mean of light over rock, its error, number of pictures"
    x = [(clean(q)[0] / rock(q[0], q[4], q[5], bright), clean(q)[1] / rock(q[0], q[4], q[5], bright)) for q in rows]
    w = [1 / e ** 2 for _, e in x]
    a = sum(u * v for u, (v, _) in zip(w, x)) / sum(w)
    spread = sum(u * (v - a) ** 2 for u, (v, _) in zip(w, x)) / (len(x) - 1)
    return a, sum(w) ** -.5 * max(1, spread ** .5), len(x)


body = pictures["2010 CA54", "body"]
near = sorted(q for q in body if 2.4 <= q[0] <= 2.95)
on, off = [q for q in near if in_band(q)], [q for q in near if not in_band(q)]

# ---------------------------------------------------------------- the tail
def spread(values):
    "error of one value: 1.48 times the middle distance from the middle value"
    m = middle(values)
    return 1.4826 * middle([abs(v - m) for v in values])


def plain(values):
    m = sum(values) / len(values)
    return math.sqrt(sum((v - m) ** 2 for v in values) / len(values))


def together(x):
    w = [1 / e ** 2 for _, e in x]
    return sum(u * v for u, (v, _) in zip(w, x)) / sum(w), sum(w) ** -.5


EAST, WEST = "toward_65_to_125", "toward_245_to_305"
decam = {}
for r in table("tail-and-stars.csv"):
    decam.setdefault(r["picture"], []).append(r)
decam = [decam[k] for k in sorted(decam)]


def tail(side, use=lambda r: True, error=spread):
    "for each picture the light beside the body and its error from the stars"
    return [(float(p[0][side]), error([float(r[side]) for r in p[1:] if use(r) and r[side] != "nan"])) for p in decam]


print("The tail of 2010 CA54, Dark Energy Camera")
east, west = tail(EAST), tail(WEST)
say("comparison stars", " ".join(str(len(p) - 1) for p in decam), "37 42 31 75")
say("east side", ", ".join("%.2f +- %.2f" % x for x in east), "0.25 +- 0.05, 0.26 +- 0.02, 0.38 +- 0.02, 0.16 +- 0.16")
say("opposite side", ", ".join("%.2f +- %.2f" % x for x in west), "-0.02 +- 0.05, 0.01 +- 0.02, 0.07 +- 0.03, -0.09 +- 0.22")
a, e = together(east)
say("east side, all together", "%.3f +- %.3f, %.0f" % (a, e, a / e), "0.328 +- 0.012, 26")
a, e = together(west)
say("opposite side, all together", "%.3f +- %.3f, %.1f" % (a, e, a / e), "0.026 +- 0.016, 1.7")
for name, x, text in (("15 May", east[:2], "0.26 +- 0.02, 13.5"), ("16 May", east[2:], "0.38 +- 0.02, 23.3")):
    a, e = together(x)
    say("night of %s, errors" % name, "%.2f +- %.2f, %.1f" % (a, e, a / e), text)
real = tail(EAST, lambda r: not r["note"])
say("error of the second picture without the particle track", "%.2f" % real[1][1], "0.02")
a, e = together(real)
say("all together without it", "%.3f +- %.3f, %.0f" % (a, e, a / e), "0.326 +- 0.012, 27")
a, e = together(tail(EAST, lambda r: not r["note"] and float(r["light_as_share_of_body"]) <= 1.01, plain))
say("plain spread of the stars no brighter than the body", "%.3f +- %.3f, %.0f" % (a, e, a / e), "0.336 +- 0.016, 21")
say("the two near-infrared pictures differ by, errors", "%.1f" % ((east[2][0] - east[1][0]) / math.hypot(east[1][1], east[2][1])), "4.8")
say("largest star in them", " ".join("%.2f" % max(float(r[EAST]) for r in p[1:]) for p in decam[1:3]), "0.08 0.05")
steps = {}
for r in table("tail-by-direction.csv"):
    steps.setdefault(r["picture"], []).append((math.radians(float(r["position_angle_from"]) + 15), float(r["share_of_body"])))
point = [math.degrees(math.atan2(sum(v * math.sin(t) for t, v in steps[k]), sum(v * math.cos(t) for t, v in steps[k]))) % 360 for k in sorted(steps)]
say("the light in them points to, degrees", " ".join("%.0f" % v for v in point[1:3]), "80 77")
blind = table("nameless-tail.csv")
ours = [r for r in blind if r["what"] == "2010 CA54"]
say("nameless cases, 2010 CA54 among them", "%d, %d" % (len(blind), len(ours)), "24, 4")
yes = [r for r in blind if r["answer"] == "yes"]
say("called yes", ", ".join("%s %s" % (r["what"], r["filter"]) for r in yes), "2010 CA54 i, 2010 CA54 i")
say("their errors, degrees from east", "%s, %s" % (" ".join(r["errors"] for r in yes), " ".join(r["degrees_from_east"] for r in yes)), "9.7 11.0, 0 0")
say("highest of the 20 stars, errors", "%.1f" % max(float(r["errors"]) for r in blind if r not in ours), "2.9")

print("\n2010 CA54, the twelve pictures at 2.4 to 2.95 micrometers")
say("light in the four pictures in the band, mJy", " ".join("%.2f" % q[1] for q in on), "0.32 0.35 0.39 0.29")
say("error of each, largest", "%.2f" % max(q[2] for q in on), "0.05")
say("days", " ".join("%.0f" % (math.floor(d) - 60795) for d in sorted({math.floor(q[6]) for q in on})) + " May 2025", "4 5 15 May 2025")
say("pictures beside the band", str(len(off)), "8")
W = [1 / q[2] ** 2 for q in off]
say("their mean light, mJy", "%.2f" % (sum(u * q[1] for u, q in zip(W, off)) / sum(W)), "0.10")
say("the faintest in the band is brighter than the brightest beside it", "%s" % (min(q[1] for q in on) > max(q[1] for q in off)), "True")
say("light of the same places on other days, largest, mJy, below", "%.2f" % (math.ceil(100 * max(abs(q[3]) for q in near)) / 100), "0.04")
top, e, n, en, a, b = gas(body, WATER)
say("water: times its error", "%.1f" % (top / e), "5.6")
say("molecules a second, 10^25", "%.1f +- %.1f" % (n / 1e25, en / 1e25), "6.5 +- 1.2")
say("kilograms a second", "%.2f +- %.2f" % (kilograms(n, WATER), kilograms(en, WATER)), "1.95 +- 0.35")
strongest = max(on, key=lambda q: clean(q)[0] / clean(q)[1])
t = gas([q for q in body if q is not strongest], WATER)
say("without the strongest picture, errors", "%.1f" % (t[0] / t[1]), "4.4")
short = [q for q in off if q[0] < 2.6]
say("pictures on the short side of the band", str(len(short)), "1")
t = gas([q for q in body if q not in short], WATER)
say("without it, errors", "%.1f" % (t[0] / t[1]), "2.4")

print("\nThe dust from other colors (added after the result)")
k, ek, _ = times_rock([q for q in body if 1.1 <= q[0] < 2.], 17.2)
W = [1 / q[2] ** 2 for q in on]
say("sunlit dust in the band, from the light at 1.1 to 2.0 micrometers, mJy", "%.2f" % (k * sum(u * rock(q[0], q[4], q[5], 17.2) for u, q in zip(W, on)) / sum(W)), "0.05")


def all_colors(rows):
    "dust: sunlight times (height + redness); errors widened by how badly the fit holds"
    sun, earth = middle([q[4] for q in near]), middle([q[5] for q in near])
    X = [[rock(q[0], q[4], q[5], 17.2), rock(q[0], q[4], q[5], 17.2) * (q[0] - 2.68), caught(q[0]) * (sun * earth / q[4] / q[5]) ** 2] for q in rows]
    v, e, left = fit(X, [clean(q)[0] for q in rows], [clean(q)[1] for q in rows])
    return v / e / max(1, left ** .5)


wide = [q for q in body if 1.1 <= q[0] <= 2.95]
say("all colors from 1.1 to 2.95 micrometers together, errors", "%.1f" % all_colors(wide), "4.6")
say("the same without the picture on the short side", "%.1f" % all_colors([q for q in wide if q not in short]), "4.7")

print("\n2010 CA54, carbon dioxide")
top, e, n, en, a, b = gas(body, CARBON)
say("pictures in its band", str(a), "1")
say("at most, kilograms a second (3 errors)", "%.1f" % kilograms(max(n, 0) + 3 * en, CARBON), "0.4")

print("\nBrightness at 0.9 to 2.4 micrometers against the body as faint as the entry saw it before (H 17.9 and 17.2)")
for visit, bright, text, mag in (("2013 BU1 2026", 17.9, "14.9 +- 1.7 (75)", "2.9"), ("2013 BU1 2025", 17.9, "15.8 +- 4.5 (47)", None), ("2010 CA54", 17.2, "5.0 +- 0.9 (46)", "1.8")):
    x = times_rock([q for q in pictures[visit, "body"] if .9 <= q[0] <= 2.4 and abs(q[3]) < 3], bright)
    say(visit + ": times, error (pictures)", "%.1f +- %.1f (%d)" % x, text)
    if mag:
        say(visit + ": in magnitudes", "%.1f" % (2.5 * math.log10(x[0])), mag)

print("\n2013 BU1, water")
t = gas(pictures["2013 BU1 2025", "body"], WATER)
say("October 2025, at most, kilograms a second (3 errors)", "%.1f" % kilograms(max(t[2], 0) + 3 * t[3], WATER), "2.3")
t = gas(pictures["2013 BU1 2026", "body"], WATER)
say("April 2026, errors, pictures in the band", "%.1f, %d" % (t[0] / t[1], t[4]), "1.7, 1")

print("\nEmpty places beside the two bodies, water")
found = {}
for (visit, place), rows in pictures.items():
    if place != "body":
        t = gas(rows, WATER)
        found[visit, place] = t[0] / t[1]
        print("     %-14s %-17s %5.1f errors, %d pictures in the band, %d beside" % (visit, place, t[0] / t[1], t[4], t[5]))
say("places", str(len(found)), "12")
over = [k for k in found if abs(found[k]) > 4]
say("beyond 4 errors", ", ".join("%s %s" % k for k in over), "2013 BU1 2025 empty -42 pixels")
say("that one", "%.1f" % found[over[0]], "4.5")
say("the others, farthest from zero", "%.1f" % max((abs(v) for k, v in found.items() if k not in over)), "2.2")
stars = [q for q in pictures[over[0]] if 2.4 <= q[0] <= 2.95 and q[3] > 3]
say("star there in pictures beside the band, mJy", " ".join("%.1f" % q[3] for q in sorted(stars, key=lambda q: q[3])), "3.5 3.9")
t = [gas([q for q in pictures[over[0]] if q is not s], WATER) for s in stars]
say("errors without either of them", " ".join("%.1f" % v for v in sorted(v[0] / v[1] for v in t)), "2.5 3.0")

print("\nMeasured again without names: water")
cases = table("nameless-water.csv")
value = {r["case"]: float(r["more_mJy"]) / float(r["error_mJy"]) for r in cases}
say("cases", str(len(cases)), "11")
say("called yes", ", ".join(sorted(r["what"] for r in cases if r["answer"] == "yes")), "2010 CA54, P/2018 VN2")
say("2010 CA54, errors", next(r["more_in_errors"] for r in cases if r["kind"] == "body"), "6.7")
say("six empty places, farthest from zero, errors, at most", "%.1f" % max(abs(float(r["more_in_errors"])) for r in cases if r["kind"] == "empty"), "1.2")
say("called unclear, errors", " ".join(sorted(r["more_in_errors"] for r in cases if r["answer"] == "unclear")), "3.3 4.0 5.1")
say("cases with 2010 CA54's pictures", str(sum("2010 CA54" in r["what"] for r in cases)), "6")

print("\n" + ("everything agrees with the text" if not bad else "DIFFERENT FROM THE TEXT: " + "; ".join(bad)))
