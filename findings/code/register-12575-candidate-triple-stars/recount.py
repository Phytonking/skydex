#!/usr/bin/env python3
"""Recount the numbers of this entry from the table parts beside this file. Usage: python3 recount.py"""
import collections, csv, glob, os
here = os.path.dirname(os.path.abspath(__file__))
rows = [r for f in sorted(glob.glob(os.path.join(here, "register_part*.csv"))) for r in csv.DictReader(open(f, encoding="utf-8"))]
cand = [r for r in rows if r["counted_as_candidate"] == "yes"]
print("systems", len(rows), "different Gaia numbers", len({r["gaia_dr4"] for r in rows}), "candidates", len(cand), "not counted", len(rows) - len(cand))
for c in ("label", "evidence_level", "how_found", "earlier_report"):
    print(c, dict(collections.Counter(r[c] for r in cand).most_common()))
print("both periods measured", sum(bool(r["short_period_d"] and r["long_period_d"]) for r in cand), "gap on the sky", sum(bool(r["gap_arcsec"]) for r in cand))
