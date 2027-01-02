#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the files beside this script. Standard library only."""
import csv, os, math, collections, datetime as dt
D = os.path.dirname(os.path.abspath(__file__))
def rows(*names):
    out = []
    for n in names:
        with open(os.path.join(D, n), newline="") as h: out += list(csv.DictReader(h))
    return out
T0 = dt.datetime(1858, 11, 17)
def mjd(date, time): return (dt.datetime.fromisoformat(date + "T" + time) - T0).total_seconds() / 86400

print("1. julian_date against mjd_time, every row of rosatlog")
L = rows("log_a.csv", "log_b.csv", "log_c.csv")
d = [math.floor(float(r["mjd_time"])) + int(r["q"]) / 4 - 0.5 - float(r["mjd_time"]) for r in L if r["q"]]
print(f"  rows {len(L)}, with a julian_date {len(d)}; julian_date - 2400000.5 - mjd_time: {min(d):.4f} to {max(d):.4f} d")
print("  rows within 0.125 d of one day:", sum(abs(x - 1) <= 0.1251 for x in d), " within 0.125 d of zero:", sum(abs(x) <= 0.1251 for x in d))
assert (len(L), len(d)) == (61400, 61301) and all(abs(x - 1) <= 0.1251 for x in d)
print("  rows within 0.01 d of one day (the tolerance of the written rule):", sum(abs(x - 1) <= 0.01 for x in d))

print("2. Start times against rosmaster (same ROR), rows met within a tolerance at each whole-day offset")
P = rows("start_a.csv", "start_b.csv")
for tol in (5, 180):
    hit = collections.defaultdict(set)
    for r in P:
        x = float(r["master_start"]) - float(r["mjd_time"]); k = round(x)
        if abs(x - k) * 86400 < tol: hit[k].add(r["row"])
    print(f"  within {tol} s:", {k: len(hit[k]) for k in range(-3, 4)})
    if tol == 5: assert [len(hit[k]) for k in (-1, 0, 1)] == [1, 5, 10331]
    else: assert [len(hit[k]) for k in (-1, 0, 1)] == [44, 159, 10792]
plus = {(r["ror"], r["master_start"]) for r in P if round(float(r["master_start"]) - float(r["mjd_time"])) == 1}
plus_rows = {r["row"] for r in P if round(float(r["master_start"]) - float(r["mjd_time"])) == 1}
zero = {}
for r in P:
    if r["row"] not in plus_rows and round(float(r["master_start"]) - float(r["mjd_time"])) == 0:
        zero[r["row"]] = (r["ror"], r["master_start"])
again = sum(v in plus for v in zero.values())
print(f"  rows met at the same day and not at +1: {len(zero)}; in {again} the same start is met at +1 by another row")
assert (len(zero), again) == (158, 157)

print("3. End times against rosmaster")
E = rows("end_a.csv")
for tol in (5, 180):
    hit = collections.defaultdict(set)
    for r in E:
        x = float(r["master_end"]) - float(r["mjd_end_time"]); k = round(x)
        if abs(x - k) * 86400 < tol: hit[k].add(r["row"])
    print(f"  within {tol} s:", {k: len(hit[k]) for k in range(-3, 4)})
    assert len(hit[1]) > 20 * max(len(hit[k]) for k in (-3, -2, -1, 0, 2, 3))

print("4. Satellite clock: mjd_time - sclk_start/86400 groups into one value per clock zero")
z = [float(r["mjd_time"]) - int(r["sclk_start"]) / 86400 for r in L if r["sclk_start"]]
count = collections.Counter(round(x, 2) for x in z)
zeros = sorted(k for k, n in count.items() if n > 500)
near = sum(min(abs(x - k) for k in zeros) < 0.012 for x in z)
print("  clock zeros seen:", zeros, " rows near one of them:", near, "of", len(z))
first = [x for x in z if abs(x - zeros[0]) < 0.012]
first.sort(); med = first[len(first) // 2]
Z = 48043 + 0.879745370370074        # MJDREFI + MJDREFF in the FITS headers (clock zero, 1 June 1990)
print(f"  first zero, median {med:.4f}, {len(first)} rows; FITS clock zero {Z:.4f}; difference {Z - med:.4f} d")
assert abs(Z - med - 1) < 0.001

noq = [float(r["mjd_time"]) - int(r["sclk_start"]) / 86400 for r in L if not r["q"]]
print("  rows without julian_date:", len(noq), "of them on one of the same clock zeros:", sum(min(abs(x - k) for k in zeros) < 0.012 for x in noq))

print("5. Three FITS event-file headers of the HEASARC ROSAT archive")
H, T = rows("headers.csv"), rows("header_rows.csv")
for h in H:
    s = mjd(h["date_obs"], h["time_obs"]); e = mjd(h["date_end"], h["time_end"])
    clock = float(h["mjdrefi"]) + float(h["mjdreff"]) + int(h["scseqbeg"]) / 86400
    r = [x for x in T if x["ror"] == h["ror"]]
    a = min(r, key=lambda x: float(x["mjd_time"])); b = max(r, key=lambda x: float(x["mjd_end_time"]))
    ds, de = s - float(a["mjd_time"]), e - float(b["mjd_end_time"])
    print(f"  ROR {h['ror']}: header start {h['date_obs']} {h['time_obs']} (clock form differs {abs(s-clock)*86400:.0f} s), "
          f"end {h['date_end']} {h['time_end']}; header - table: start {ds:.4f} d, end {de:.4f} d")
    assert abs(ds - 1) < 0.002 and abs(de - 1) < 0.002 and abs(s - clock) * 86400 < 20
r = sorted((x for x in T if x["ror"] == "110180"), key=lambda x: float(x["mjd_time"]))
print("  ROR 110180 (clock not yet reset): table sclk", r[0]["sclk_start"], r[-1]["sclk_end"], "header", H[0]["scseqbeg"], H[0]["scseqend"])
assert abs(int(r[0]["sclk_start"]) - int(H[0]["scseqbeg"])) <= 5 and abs(int(r[-1]["sclk_end"]) - int(H[0]["scseqend"])) <= 5

print("6. Ten rows")
for r in rows("ten_rows.csv"):
    a = float(r["rosmaster_start_time"]) - float(r["mjd_time"]); b = float(r["julian_date_minus_2400000"]) - 0.5 - float(r["mjd_time"])
    print(f"  ROR {r['ror']}: rosmaster - mjd_time {a:.4f} d; julian_date - 2400000.5 - mjd_time {b:.2f} d")
    assert abs(a - 1) < 0.002 and abs(b - 1) <= 0.1251
print("All checks passed.")
