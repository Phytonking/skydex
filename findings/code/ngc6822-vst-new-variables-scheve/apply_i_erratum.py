#!/usr/bin/env python3
"""Erratum 2027-01-02: apply the Gaia-to-i zero-point correction to the shipped i-band tables.

Usage:  python -I -X utf8 apply_i_erratum.py

Background. The per-frame zero point of the VST i band was tied to Gaia-derived i magnitudes. The
Gaia G-to-i relation used had the wrong sign on its constant term (+0.29676; Gaia DR2, Evans et al.
2018, and Gaia EDR3/DR3, Riello et al. 2021, both have a negative constant). The zero point was
therefore set 2 x 0.29676 = 0.594 mag too bright. Measured against isolated constant stars in all six
detectors the offset is -0.60 +/- 0.03 mag (a zero point, no colour trend over BP-RP 0.6-3.0). So

    i_true     = i_published + 0.60
    (r-i)_true = (r-i)_published - 0.60

r is unchanged. Periods, amplitudes, nightly errors and the r-only detection statistics are unchanged.

The forced-photometry pipeline that carries the wrong-sign constant is not part of this repository
(see README.md), so the correction is applied here as a fixed offset to the tables that were
published. The tables as first published are kept unchanged in pre_erratum/. This script reads
those and writes catalog.csv and lightcurves.csv; it can be re-run any number of times with the
same result. Run analyze.py afterwards to regenerate lc_stats.csv, figures/ and overview.png.
"""
import csv
import os

I_SHIFT = 0.60          # mag, added to i
ERRATUM_NOTE = "erratum 2027-01-02: mag_i +0.60 and colour_r_i -0.60 (Gaia G-to-i sign fix); see entry"
HERE = os.path.dirname(os.path.abspath(__file__))


def read(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rd = csv.DictReader(fh)
        return rd.fieldnames, list(rd)


def write(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=fields)
        wr.writeheader()
        wr.writerows(rows)


def main():
    src = os.path.join(HERE, "pre_erratum")

    fields, cat = read(os.path.join(src, "catalog.csv"))
    for r in cat:
        r_mag, i_old, ri_old = float(r["mag_r"]), float(r["mag_i"]), float(r["colour_r_i"])
        # the published colour must be the published r minus the published i
        assert abs((r_mag - i_old) - ri_old) < 0.0015, r["id"]
        i_new = round(i_old + I_SHIFT, 3)
        r["mag_i"] = f"{i_new:.3f}"
        r["colour_r_i"] = f"{r_mag - i_new:.3f}"
        r["revision_note"] = (r["revision_note"] + "; " if r["revision_note"] else "") + ERRATUM_NOTE
    write(os.path.join(HERE, "catalog.csv"), fields, cat)

    fields, lcs = read(os.path.join(src, "lightcurves.csv"))
    n_i = 0
    for r in lcs:
        if r["band"] == "i":
            r["mag"] = repr(round(float(r["mag"]) + I_SHIFT, 9))
            n_i += 1
    write(os.path.join(HERE, "lightcurves.csv"), fields, lcs)
    print(f"catalog.csv: {len(cat)} stars; lightcurves.csv: {n_i} i-band points shifted by {I_SHIFT:+.2f} of {len(lcs)}")
    for r in cat:
        print(f"  {r['id']}  r={r['mag_r']}  i={r['mag_i']}  r-i={r['colour_r_i']}")


if __name__ == "__main__":
    main()
