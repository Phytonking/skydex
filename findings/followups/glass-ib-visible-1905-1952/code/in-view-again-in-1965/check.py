"""Counts the numbers of the text again from the attached tables and compares them. Plain Python 3: python3 check.py"""
import csv
import math
import os
import random
import statistics as st
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
good = bad = 0


def read(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def same(what, got, text):
    """got: counted here, text: as the text has it"""
    global good, bad
    ok = got == text
    good, bad = good + ok, bad + (not ok)
    print("ok   " if ok else "WRONG", what + ":", got, "" if ok else "(text: %s)" % (text,))


# ---- every night, from the single photographs
plates = read("plates.csv")
by_night = defaultdict(list)
for p in plates:
    p["mag"] = float(p["blue_mag"]) if p["blue_mag"] else None
    p["judged"] = "hidden" if p["mag"] is None or p["mag"] >= 13.3 else "in view" if p["mag"] <= 13.0 else "unclear"
    by_night[int(p["night"])].append(p)


def night_word(photos):
    """the word of most photographs, a tie is unclear"""
    c = Counter(p["judged"] for p in photos).most_common()
    return "unclear" if len(c) > 1 and c[0][1] == c[1][1] else c[0][0]


def middle(photos):
    found = [p["mag"] for p in photos if p["mag"] is not None]
    return st.median(found) if found else None


word = {n: night_word(v) for n, v in by_night.items()}
mag = {n: middle(v) for n, v in by_night.items()}
date = {n: v[0]["start_ut"][:10] for n, v in by_night.items()}
on = {d: n for n, d in date.items()}
nights = sorted(word)
count = lambda some: (len(some), *(sum(word[n] == w for n in some) for w in ("in view", "unclear", "hidden")))
years = lambda a, b: [n for n in nights if a <= int(date[n][:4]) <= b]
found_mag = lambda a, b: round(st.median(p["mag"] for n in years(a, b) for p in by_night[n] if p["mag"] is not None), 1)

same("photographs, nights", (len(plates), len(nights)), (614, 262))
same("words in the table follow the rule", all(p["judged"] == p["word"] for p in plates), True)
for (a, b), text in {(1963, 1963): (3, 0, 0, 3), (1964, 1964): (35, 1, 0, 34), (1965, 1965): (45, 29, 7, 9), (1966, 1969): (86, 0, 3, 83),
                     (1966, 1966): (37, 0, 0, 37), (1967, 1967): (13, 0, 2, 11), (1968, 1968): (18, 0, 1, 17), (1969, 1969): (18, 0, 0, 18), (1970, 1972): (85, 0, 0, 85),
                     (1970, 1976): (93, 0, 0, 93)}.items():
    same("%d to %d: nights, in view, unclear, hidden" % (a, b), count(years(a, b)), text)
same("blue magnitude when found, 1964 to 1969", [found_mag(y, y) for y in range(1964, 1970)], [14.0, 12.7, 13.8, 13.6, 13.8, 13.9])
same("the same, 1970, 1971, 1972, 1976", [found_mag(y, y) for y in (1970, 1971, 1972, 1976)], [14.0, 14.1, 14.1, 13.8])
in65 = years(1965, 1965)
other = [n for n in nights if n not in in65]
same("the other years: nights, in view, unclear, hidden", count(other), (217, 1, 3, 213))
view = [n for n in in65 if word[n] == "in view"]
seen = [mag[n] for n in other if mag[n] is not None]
step = st.median(seen) - st.median(mag[n] for n in view)
same("in view: brightest, faintest and middle night", tuple(round(f(mag[n] for n in view), 2) for f in (min, max, st.median)), (12.18, 12.95, 12.56))
same("brighter by, magnitudes and times", (round(step, 1), round(10 ** (0.4 * step), 1)), (1.4, 3.5))

# ---- the course of 1965
for d, text in {"1964-12-31": 12.0, "1965-01-11": 12.9, "1965-01-27": 13.0, "1965-02-05": 13.7, "1965-04-21": 13.2, "1965-05-02": 12.4, "1965-06-01": 12.9, "1966-02-16": 13.8}.items():
    same(d, round(mag[on[d]] + 1e-9, 1), text)
same("26 February and 4 March 1965", (round(mag[on["1965-02-26"]], 2), round(mag[on["1965-03-04"]], 2)), (12.45, 13.5))
same("bright nights from 23 to 28 February", count([n for n in in65 if "1965-02-23" <= date[n] <= "1965-02-28"]), (5, 5, 0, 0))
late = [n for n in in65 if date[n] >= "1965-04-28"]
same("from 28 April to the last night, 27 June", (date[late[0]], date[late[-1]], *count(late)), ("1965-04-28", "1965-06-27", 25, 24, 1, 0))
same("last night before the bright time, and the next ones after it", [date[nights[nights.index(on[d]) + k]] for d, k in (("1964-12-31", -1), ("1965-06-27", 1), ("1965-06-27", 2))], ["1964-06-07", "1966-01-24", "1966-02-16"])
same("cameras that show it", sorted({p["camera"] for n in view for p in by_night[n] if p["judged"] == "in view"}), ["Metcalf 25 cm", "Ross 7.6 cm", "Tessar 10 cm"])

# ---- the season
weeks = [n for n in other if "02-23" <= date[n][5:] <= "02-28" or "04-28" <= date[n][5:] <= "06-27"]
same("the same weeks of other years: years, nights, in view, unclear, hidden", (len({date[n][:4] for n in weeks}), *count(weeks)), (9, 66, 0, 1, 65))
months = Counter(int(date[n][5:7]) for n in nights)
same("nights January to June, July to October, November and December", (sum(months[m] for m in range(1, 7)), sum(months[m] for m in range(7, 11)), months[11] + months[12]), (254, 0, 8))

# ---- what "not found" is worth
lost = [n for n in nights if mag[n] is None]
best = {n: max(int(p["stars_12.84_12.96_13.04_found_of_3"]) for p in by_night[n]) for n in lost}
same("nights without the star; all three stars of 12.84 to 13.04 there; none there", (len(lost), sum(v == 3 for v in best.values()), sum(v == 0 for v in best.values())), (100, 82, 12))

# ---- steady stars on the same photographs
steady = read("steady-stars.csv")
same("steady stars, largest change", (len(steady), round(max(abs(float(s["blue_mag_then"]) - float(s["blue_mag_in_other_years"])) for s in steady), 2)), (16, 0.08))

# ---- the second measurement, without names
cuts = defaultdict(dict)
for r in read("nameless.csv"):
    cuts[r["cut"]][r["star"]] = r
value = lambda r: float(r["blue_mag"]) if r["seen"] == "yes" else 99.0
star = lambda c: cuts[c]["Glass I"]
reserve = {"01", "04", "08"}  # drawn last by lot, only for the case that another cut drops out (none did)
used = [c for c in cuts if star(c)["group"] in ("view", "hidden") and c not in reserve]
v, h = ([c for c in used if star(c)["group"] == g] for g in ("view", "hidden"))
same("cuts, and without names in view and hidden", (len(cuts), sum(value(star(c)) <= 13.2 for c in v), len(v), sum(value(star(c)) >= 13.3 for c in h), len(h)), (26, 8, 8, 8, 8))
same("years of the hidden ones", sorted({star(c)["start_ut"][:4] for c in h}), ["1970", "1971", "1972"])
same("check stars right, of 16", (sum(abs(value(cuts[c]["check star 12.72"]) - 12.72) <= 0.4 for c in used), sum(value(cuts[c]["check star 13.96"]) >= 13.3 for c in used)), (16, 16))
fall = {star(c)["start_ut"][:10]: abs(value(star(c)) - float(star(c)["archive_blue_mag"])) for c in cuts if star(c)["group"] == "fade"}
same("the fall: days, largest difference to the archive", (sorted(fall), round(max(fall.values()), 2)), (["1965-02-24", "1965-03-02", "1965-03-04", "1965-03-08"], 0.07))
same("single ones: 31 December 1964, 3 March 1970", tuple(round(value(star(c)), 1) for d in ("1964-12-31", "1970-03-03") for c in cuts if star(c)["start_ut"][:10] == d), (12.3, 14.2))

# ---- where the dot stood
A = math.radians(104.3)  # direction from Glass Ia to Glass Ib, 2.46 arcseconds away
dots = defaultdict(list)
for r in read("shift.csv"):
    dots[r["group"], r["night"]].append((float(r["east_arcsec"]), float(r["north_arcsec"])))
place = {"view": [], "hidden": []}
for (g, _), xy in dots.items():
    e, n = (st.median(c) for c in zip(*xy))
    place[g].append((e * math.sin(A) + n * math.cos(A), -e * math.cos(A) + n * math.sin(A)))
at = lambda g, i: st.median(x[i] for x in place[g])
lot = random.Random(1)
draw = lambda g: st.median(lot.choice(place[g])[0] for _ in place[g])
error = st.pstdev(draw("view") - draw("hidden") for _ in range(2000))
moved = at("view", 0) - at("hidden", 0)
same("nights for the place, in view and hidden", (len(place["view"]), len(place["hidden"])), (15, 62))
same("the dot moved toward Glass Ib, error, across", (round(moved, 2), round(error, 2), round(at("view", 1) - at("hidden", 1), 2)), (0.91, 0.19, -0.28))
same("in errors", round(moved / error, 1), 4.7)
same("from Glass Ia toward Glass Ib: hidden, in view", (round(at("hidden", 0), 1), round(at("view", 0), 1)), (1.1, 2.0))
of_plate = {p["plate_id"]: p["mag"] for p in plates}
by = defaultdict(list)
for r in read("shift.csv"):
    by[r["group"], r["night"]].append(of_plate[r["plate_id"]])
faint, bright = (st.median(st.median(m) for (g, _), m in by.items() if g == k) for k in ("hidden", "view"))
share, times = at("hidden", 0) / 2.46, 10 ** (0.4 * (faint - bright))
same("calculated after the look: share of Glass Ib when hidden, where the dot should stand", (round(share, 2), round((times - 1 + share) / times * 2.46, 1)), (0.45, 2.1))
others = read("neighbors.csv")
same("other stars, largest move along that line", (len(others), max(abs(float(r["moved_along_arcsec"])) for r in others)), (27, 0.38))

# ---- the numbers in the chart
rows = read("nights.csv")
drawn = lambda n: "%.2f" % (mag[n] + 1e-9) if mag[n] is not None else "15.00"
same("the chart has every night", (len(rows), all(int(r["night"]) in word and r["word"] == word[int(r["night"])] and abs(float(r["blue_mag"]) - float(drawn(int(r["night"])))) < 0.011 for r in rows)), (262, True))

print("\n%d of %d numbers agree with the text" % (good, good + bad))
raise SystemExit(bool(bad))
