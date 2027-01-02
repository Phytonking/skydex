#!/usr/bin/env python3
"""Recount the numbers of this entry from the table beside this file. Usage: python3 recount.py"""
import collections, csv, os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "register_1327_objects.csv"), encoding="utf-8")))
print("objects", len(rows), "different names", len({r["id"] for r in rows}))
for c in ("kind", "status", "telescope"):
    print(c, dict(collections.Counter(r[c] for r in rows).most_common()))
free = [r for r in rows if r["status"] == "no match found"]
marked = [r for r in free if r["mpc_near_duplicate"] not in ("none", "", "not sent")]
print("no match found, by kind", dict(collections.Counter(r["kind"] for r in free)))
print("no match found, with near-duplicate marks", len(marked))
print("first listed in this register", sum(r["first_listed_in"] == "this register" for r in rows))
print("not sent to the MPC", [r["id"] for r in rows if r["mpc_submission_id"].startswith("not sent")])
