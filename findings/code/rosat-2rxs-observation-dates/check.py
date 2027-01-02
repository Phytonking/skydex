#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the files beside this script. Standard library only."""
import csv, os, datetime as dt
D = os.path.dirname(os.path.abspath(__file__))
def rows(f, sep=","):
    with open(os.path.join(D, f), newline="") as h: return list(csv.DictReader(h, delimiter=sep))
Z = 48043 + 0.879745370373712                       # MJD of clock zero, from the FITS headers
T0 = dt.datetime(1858, 11, 17)
def mjd(s): return (dt.datetime.fromisoformat(s) - T0).total_seconds() / 86400
def date(m): return (T0 + dt.timedelta(days=m)).strftime("%Y-%m-%d %H:%M:%S")
LO, HI = 16579678, 22571989                        # first and last affected clock reading, s

print("1. Affected rows (names and which date)")
a = rows("affected_rows_a.csv") + rows("affected_rows_b.csv"); w = [int(r["which"]) for r in a]
n_start = sum(x & 1 for x in w); n_end = sum(x >> 1 & 1 for x in w)
print("  rows", len(a), "start", n_start, "end", n_end, "both", w.count(3), "start only", w.count(1), "end only", w.count(2))
assert (len(a), n_start, n_end, w.count(3), w.count(1), w.count(2)) == (41225, 27097, 40425, 26297, 800, 14128)
assert len({r["name_after_2RXS"] for r in a}) == len(a)
print("  rows whose end minus start is off by 10,390 s:", w.count(1) + w.count(2), "of 135118 rows in the table")
which = {"2RXS " + r["name_after_2RXS"]: int(r["which"]) for r in a}

print("2. Sample of the table (every 60th row and rows at the edges of the window)")
s = rows("sample_rows.csv"); res = {"shifted": [], "other": []}
for r in s:
    got = 0
    for bit, c, t in ((1, "clock_time", "time"), (2, "clock_end_time", "end_time")):
        clock, served = float(r[c]), float(r[t])
        d = (served - Z - clock / 86400) * 86400
        shifted = d > 5000
        assert shifted == (LO <= clock <= HI)
        res["shifted" if shifted else "other"].append(d)
        got += bit * shifted
    assert got == which.get(r["name"], 0)
for k, v in res.items():
    print(f"  {k}: {len(v)} dates, date minus clock form from {min(v):.1f} to {max(v):.1f} s")
assert all(abs(x - 10390) < 0.1 for x in res["shifted"]) and all(-4.2 < x < 0.1 for x in res["other"])
print("  in the shifted values, date = 48044.0 + clock/86400: offset from Z is", round((48044 - Z) * 86400, 3), "s")

print("3. Clock calibration points of the ROSAT guest observer facility (periods 1 and 2)")
period, pts = 0, []
for line in open(os.path.join(D, "ephemsc-ut.dat")):
    f = line.split()
    if line.strip()[:2] in ("1.", "2.", "3.") and "Period" in line: period = int(line.strip()[0])
    elif period in (1, 2) and len(f) == 6 and f[0].isdigit():
        ut = dt.datetime(int(f[1]), 1, 1) + dt.timedelta(days=int(f[0]) - 1, hours=int(f[2]), minutes=int(f[3]), seconds=float(f[4]))
        clock = int(f[5]) + (20606971 if period == 2 else 0)   # the memo's offset after the January 1991 clock reset
        pts.append((period, clock, ((ut - T0).total_seconds() / 86400 - Z - clock / 86400) * 86400))
dev = [p[2] for p in pts]
last1 = max(c for p, c, _ in pts if p == 1); first2 = min(c for p, c, _ in pts if p == 2)
print(f"  {len(pts)} points, UT minus clock form from {min(dev):.1f} to {max(dev):.1f} s")
print(f"  last point of period 1 at clock {last1}, {LO - last1} s before the first affected reading")
print(f"  first point of period 2 at clock {first2}, {first2 - HI} s after the last affected reading")
assert len(pts) == 47 and max(map(abs, dev)) < 5 and (LO - last1, first2 - HI) == (125, 55424)

print("4. Event-file headers in the HEASARC archive")
for r in rows("event_file_headers.csv"):
    for d_, t_, k in (("date_obs", "time_obs", "tstart"), ("date_end", "time_end", "tstop")):
        h = mjd(r[d_] + "T" + r[t_]); clock = int(r[k])
        d = (h - Z - clock / 86400) * 86400
        print(f"  {r['file']} {k} {clock}: header {r[d_]} {r[t_]}, minus clock form {d:+.1f} s", "(clock inside the window)" if LO <= clock <= HI else "")
        assert abs(d) < 5

print("5. End dates of the first ROSAT faint source catalogue (1RXS), given to 0.01 d, sources within 30 arcsec")
for f, lab in (("rxs1_shifted", "2RXS end date affected"), ("rxs1_control", "2RXS end date not affected (control)")):
    m = rows(f + ".csv") if f == "rxs1_shifted" else rows(f + "_a.csv") + rows(f + "_b.csv"); n_clock = n_served = earlier = 0
    for r in m:
        clock, x = float(r["clock_end_time"]), float(r["rxs1_end_mjd"])
        d = x - Z - clock / 86400
        served = (48044 if LO <= clock <= HI else Z) + clock / 86400
        c, v = abs(d) < 0.011, abs(x - served) < 0.011
        n_clock += c; n_served += v; earlier += (not c and not v and d < 0)
    print(f"  {lab}: {len(m)} matched, {n_clock} within 0.011 d of the clock form, {n_served} of the served date", end="")
    if "shifted" in f:
        print(f"; of the rest {earlier} are earlier than the clock form")
        assert (len(m), n_clock, n_served, earlier) == (18964, 7733, 39, 10527)
    else:
        print(); assert (len(m), n_clock) == (46940, 14713)

print("6. Twenty rows of the authors' table at VizieR (IDIA mirror)")
v = rows("vizier20.tsv", "\t"); k = 0
for r in v:
    for n, sh in (("1", "heasarc_start_shifted"), ("2", "heasarc_end_shifted")):
        d = (mjd(r["date" + n] + "T" + r["time" + n]) - Z - float(r["ObsClock" + n]) / 86400) * 86400
        assert (d > 5000) == (r[sh] == "1") and (abs(d - 10390) < 1.5 or -4.5 < d < 0.5)
    k += 1
print("  rows", k, "with a shifted date", sum("1" in (r["heasarc_start_shifted"], r["heasarc_end_shifted"]) for r in v), ": both copies alike")
assert k == 20

print("7. Correction")
def fixed(clock): return Z + clock / 86400
def fixed_drift(clock): return 48043.879749069 + clock * (1 - 8.863748e-8) / 86400
r = next(x for x in s if x["name"] in which and which[x["name"]] == 3)
print(f"  {r['name']}: served {date(float(r['time']))}, from the clock {date(fixed(float(r['clock_time'])))} UT")
print(f"  difference between the two formulas at the window: {(fixed(LO) - fixed_drift(LO)) * 86400:.1f} to {(fixed(HI) - fixed_drift(HI)) * 86400:.1f} s")
print("All checks passed.")
