#!/usr/bin/env python3
"""Recompute every count in the entry from stars.csv and other_types.csv (Python standard library, offline, seconds)."""
import csv, math, pathlib, re
from collections import Counter

HERE = pathlib.Path(__file__).parent
SEQ = "OBAFGKM"
# BP-RP colour of a dwarf by spectral type (O5 = 5, B0 = 10, ... M9 = 69)
COL = [(5, -.45), (10, -.40), (12, -.33), (15, -.22), (18, -.12), (19, -.07), (20, 0), (22, .10), (25, .20), (27, .29), (30, .39),
       (32, .49), (35, .59), (38, .70), (40, .77), (42, .82), (45, .87), (48, .98), (50, 1.00), (52, 1.10), (55, 1.41), (60, 1.84),
       (62, 2.09), (65, 2.9), (69, 3.5)]


def colour(t):
    n = SEQ.index(t[0]) * 10 + int(t[1])
    if n <= COL[0][0]:
        return COL[0][1]
    for (a, x), (b, y) in zip(COL, COL[1:]):
        if n <= b:
            return x + (y - x) * (n - a) / (b - a)
    return COL[-1][1]


def num(s):
    return float(s) if s else math.nan


def verdict(r, limit=0.0, slope=2.5, slack=0.2, errors=3, use_bias=False):
    """Status of a star, and its absolute magnitude at the smallest parallax and with the most dust allowed."""
    if r["identity"] != "ok":
        return r["identity"], None
    g, c, p, e, b = (num(r[k]) for k in ("G", "bp_rp", "parallax_mas", "parallax_error_mas", "tentative_parallax_bias"))
    if math.isnan(e):
        return "no parallax", None
    if g < 3:
        return "too bright for Gaia", None
    t = "F8" if r["set"] == "cepheid" else r["sptype"].replace(" ", "").upper()
    dust = max(0.3, slope * max(0, c - colour(t) + slack))
    plim = 100 * 10 ** (-(g - dust - limit) / 5)          # parallax at which the star would have M_G = limit
    if not errors * e + 0.03 < plim / 2:
        return "parallax error too large", None
    if not num(r["ruwe"]) < 1.4:
        return "RUWE 1.4 or more, or missing", None
    low = (p - b if use_bias else min(p, p - b if b == b else p)) - errors * e - 0.03
    m = g - dust + 5 * math.log10(low / 100) if low > 0 else None
    return ("too faint" if low > plim else "not contradicted"), m


def light(t):
    """'faint' for class III, IV, V; 'bright' for I, II; None without a class."""
    t = t.replace(" ", "").replace(":", "")
    m = re.match(r"^(?:[kgh]*[OBAFGKM][\d.]*(?:[hm][OBAFGKM][\d.]*)*(?:/\d)?|[a-z]?[OBAFGKM][\d.]*)(.*)$", t)
    if not m:
        return None
    r = m.group(1).strip("()")
    if re.match(r"^(III|IV|V)", r):
        return "faint"
    if re.match(r"^I(?!V)", r):
        return "bright"
    return "faint" if re.search(r"\((III|IV|V)", t) else None


def place(t):
    m = re.match(r"^[a-z]?([OBAFGKM])([\d.]+)?", t.replace(" ", ""))
    return SEQ.index(m.group(1)) * 10 + float(m.group(2) or 5) if m else None


PEC = re.compile(r"Am|k[OBAFGK]\d.*m|g[OBAFGK]\d.*m|p|Sr|met weak|sh|Ba|wk")


def group(r, types):
    """1 wrong star or misprint, 2 peculiar, 3 other types mostly III to V, 4 the rest."""
    own, oth, used = r["sptype"].replace(" ", "").upper(), [], False
    for x in types:
        if not used and x["type"].upper().replace(" ", "") == own:
            used = True
        else:
            oth.append(x)
    n = Counter(light(x["type"]) for x in oth)
    far = [abs(place(x["type"]) - place(own)) >= 10 for x in oth if place(x["type"]) is not None]
    other_star = any("not HD" in x["remark"] and x["type"].upper() == own for x in types)
    bluer = num(r["bp_rp"]) - colour(own) < -0.35
    if other_star or bluer or (far and sum(far) > len(far) / 2):
        k = 1
    elif any(PEC.search(x["type"] + (" met weak" if "met weak" in x["remark"] else "")) for x in oth):
        k = 2
    else:
        k = 3 if n["faint"] > n["bright"] else 4
    return k, n


S = list(csv.DictReader(open(HERE / "stars.csv", encoding="utf8")))
OT = {}
for x in csv.DictReader(open(HERE / "other_types.csv", encoding="utf8")):
    OT.setdefault(x["name"], []).append(x)
res = {}
for s in ("listed", "listed_OB", "dwarf_FGK", "dwarf_BA", "giant_GK", "cepheid", "lmc"):
    rows = [r for r in S if r["set"] == s]
    c = Counter(verdict(r)[0] for r in rows)
    t = c["too faint"] + c["not contradicted"]
    res[s] = (len(rows), t, c["too faint"])
    print(f"{s}: {len(rows)} rows, testable {t} ({t/len(rows):.1%}), too faint {c['too faint']} ({c['too faint']/t:.1%})")
    if s == "listed":
        print("   not testable:", {k: v for k, v in c.items() if k not in ("too faint", "not contradicted")})
assert res["listed"] == (668, 448, 52) and res["dwarf_FGK"][1:] == (122, 110)
assert res["cepheid"][1:] == (333, 0) and res["lmc"][1:] == (365, 0) and res["listed_OB"][1:] == (315, 1)
assert res["dwarf_BA"][1:] == (120, 43) and res["giant_GK"][1:] == (221, 35)

L = [r for r in S if r["set"] == "listed"]
V = [(r, *verdict(r)) for r in L]
F = [(r, m) for r, v, m in V if v == "too faint"]
by = Counter(("I" if r["cls"] == "I" else "II") + " " + r["sptype"].strip()[0] for r, m in F)
al = Counter(("I" if r["cls"] == "I" else "II") + " " + r["sptype"].strip()[0] for r, v, m in V if v in ("too faint", "not contradicted"))
print("too faint of testable, by class and type:", {k: f"{by[k]}/{al[k]}" for k in sorted(al)})
assert (by["II F"], al["II F"]) == (24, 38) and (by["I F"], al["I F"]) == (12, 89)
print("fainter than M_G +2 even so:", sum(m > 2 for r, m in F), " between 0 and +0.5:", sum(m < .5 for r, m in F))
assert sum(m > 2 for r, m in F) == 13

G = Counter(); later = Counter()
for r, v, m in V:
    if v in ("too faint", "not contradicted"):
        k, n = group(r, OT.get(r["name"], []))
        G[v, k] += 1
        later[v] += n["faint"] > n["bright"]
        later[v, "any"] += n["faint"] + n["bright"] > 0
print("groups of the too faint:", [G["too faint", k] for k in (1, 2, 3, 4)], " of the others:", [G["not contradicted", k] for k in (1, 2, 3, 4)])
print("other types mostly III to V: too faint", later["too faint"], "of 52; others", later["not contradicted"], "of 396")
assert [G["too faint", k] for k in (1, 2, 3, 4)] == [2, 7, 27, 16]
assert (later["too faint"], later["not contradicted"]) == (36, 96)
y57 = sum(any(x["source"] == "1957PASP...69..147B" and light(x["type"]) == "faint" for x in OT.get(r["name"], [])) for r, m in F)
print("given class III to V in the 1957 list:", y57)

print("other choices (listed, dwarfs, Cepheids, LMC too faint):")
for name, kw in {"limit M_G -1": dict(limit=-1), "limit +1": dict(limit=1), "limit +2": dict(limit=2), "dust slope 3.1": dict(slope=3.1),
                 "colour slack 0.4": dict(slack=.4), "5 errors": dict(errors=5), "no slack": dict(slack=0), "parallax bias removed": dict(use_bias=True)}.items():
    print("  ", name, [sum(verdict(r, **kw)[0] == "too faint" for r in S if r["set"] == s) for s in ("listed", "dwarf_FGK", "cepheid", "lmc")])

# every usable dwarf of types F, G, K, and the lines of the 1964 list itself
D = list(csv.DictReader(open(HERE / "dwarfs_all.csv", encoding="utf8")))
v = [(r, verdict(r)[0]) for r in D]
ok = [r for r, x in v if x == "not contradicted"]
nf = sum(x == "too faint" for r, x in v)
print(f"all dwarfs F, G, K: too faint {nf} of {nf + len(ok)} ({nf / (nf + len(ok)):.1%})")
best = [num(r["G"]) - 2.5 * max(0, num(r["bp_rp"]) - colour(r["sptype"].replace(" ", "").upper())) + 5 * math.log10(num(r["parallax_mas"]) / 100) for r in ok]
print("   those that pass: faintest best-estimate M_G", round(max(best), 2), "median", round(sorted(best)[len(best) // 2], 2))
Y = {}
for x in csv.DictReader(open(HERE / "list_1964.csv", encoding="utf8")):
    Y.setdefault(x["name"], []).append(x["type"])
both = {k: sum(any(light(t.replace(",", ".")) == "faint" for t in Y.get(r["name"], [])[1:]) for r, x, m in V if x == k) for k in ("too faint", "not contradicted")}
print("1964 list gives III to V on a later line:", both)
first = sum(Y.get(r["name"], [""])[0].replace(" ", "") == r["sptype"].replace(" ", "") for r, x, m in V if x in both)
print("2003 catalogue has the first line:", first, "of 448")
FIND = {"1952ApJ...115..475N", "1960LS....C02....0S"}
same = lambda a, b: a.upper().replace(" ", "").replace(":", "") == b.upper().replace(" ", "").replace(":", "")
src = Counter(next((x["source"] for x in OT.get(r["name"], []) if same(x["type"], r["sptype"]) and x["source"] in FIND), "") for r, m in F)
print("class taken from two finding lists of luminous stars:", dict(src))
print("class II type F too faint at limit +1:", sum(verdict(r, limit=1)[0] == "too faint" for r in L if r["cls"] == "II" and r["sptype"].strip()[0] == "F"))
best = [num(r["G"]) - 2.5 * max(0, num(r["bp_rp"]) - colour(r["sptype"].replace(" ", "").upper())) + 5 * math.log10(num(r["parallax_mas"]) / 100) for r, m in F]
print("best-estimate M_G of the 52: brightest", round(min(best), 2), "median", round(sorted(best)[26], 2))
assert (nf, nf + len(ok)) == (762, 855) and both == {"too faint": 21, "not contradicted": 30} and first == 447
assert sum(n for k, n in src.items() if k) == 26
assert nf / (nf + len(ok)) < 0.90          # the line set beforehand was 90 per cent: missed on all usable dwarfs
SB = list(csv.DictReader(open(HERE / "simbad_types.csv", encoding="utf8")))
n_sb = sum(light(x["simbad_type"]) == "bright" for x in SB)
print("SIMBAD gives class I or II for", n_sb, "of", len(SB))
assert {x["name"] for x in SB} == {r["name"] for r, m in F} and n_sb == 22

C = list(csv.DictReader(open(HERE / "chart.csv", encoding="utf8")))
M = {r["name"]: m for r in S if r["set"] in ("listed", "cepheid") for m in [verdict(r)[1]] if m is not None}
assert len(C) == len(M) and all(abs(M[c["name"]] - float(c["M_faint"])) < .02 for c in C)
print("chart.csv agrees,", len(C), "points")
print("ALL CHECKS PASS")
