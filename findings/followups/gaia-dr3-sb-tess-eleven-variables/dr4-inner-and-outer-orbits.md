---
parent: gaia-dr3-sb-tess-eleven-variables
id: dr4-inner-and-outer-orbits
title: "Gaia DR4: the one phase mismatch is gone, and Gaia lists a 301-day outer orbit for that star"
kind: follow-up
author: "Tim Swanson (@collectrix)"
date: '2027-01-02'
summary: "With the DR4 inner orbit, the TESS minimum of Gaia DR3 5254162307856007552 falls 0.009 +/- 0.023 cycles from conjunction (DR3: -0.093). DR4 also lists outer orbits of 301 d for it and 459 d for TYC 1336-1762-1."
reproduce:
  command: "cd findings/followups/gaia-dr3-sb-tess-eleven-variables/code/dr4-inner-and-outer-orbits && python3 check.py"
  files:
    - path: findings/followups/gaia-dr3-sb-tess-eleven-variables/code/dr4-inner-and-outer-orbits/check.py
      label: "Phase test, outer masses, predicted velocities; standard library only"
    - path: findings/followups/gaia-dr3-sb-tess-eleven-variables/code/dr4-inner-and-outer-orbits/dr4_rows.csv
      label: "Gaia DR4 rows used"
    - path: findings/followups/gaia-dr3-sb-tess-eleven-variables/code/dr4-inner-and-outer-orbits/table.csv
      label: "The entry's table"
  data_inputs: "Gaia DR4 nss_two_body_orbit, rvs_two_body_orbit, nss_acceleration_astro, nss_masses"
evidence:
  - label: Phase, 5254162307856007552
    value: "+0.009 +/- 0.023 cycles with DR4 (DR3: -0.093 +/- 0.013)"
  - label: Outer orbits
    value: "300.8 +/- 1.3 d and 458.8 +/- 2.5 d"
---

## Findings
- The entry lists 5254162307856007552 as having no Gaia phase match. The DR4 inner orbit (P = 3.06173 d) now agrees with the TESS minimum. The 11 other stars with both a DR3 phase match and a DR4 `SB1` orbit, recomputed the same way, stay within 0.06 cycles of zero.
- Outer orbits, from the astrometry (`Orbital` rows, separate from the `SB1` inner rows; not a joint fit):

| Star | period (d) | e | incl. (deg) | significance | minimum outer mass (Msun) |
|---|---:|---:|---:|---:|---:|
| 5254162307856007552 | 300.8 +/- 1.3 | 0.37 +/- 0.08 | 96 +/- 2 | 19 | 0.43 (0.40-0.46) |
| TYC 1336-1762-1 | 458.8 +/- 2.5 | 0.12 +/- 0.07 | 80 +/- 2 | 26 | 0.22 (0.21-0.24) |

- The minimum masses assume a dark outer star and Gaia's mass for the inner pair. `nss_masses` already gives similar values (0.38-0.43 and 0.21-0.23).
- `rvs_two_body_orbit` has both periods. Its velocity amplitudes are 6.5 +/- 1.1 km/s (astrometry predicts 7.7 for a dark outer star) and 8.0 +/- 3.3 km/s (predicts 4.0). It takes period and eccentricity from a preliminary astrometric orbit, so it is not an independent confirmation, and compact triples can bias it.
- TYC 1336-1762-1 is one of the entry's previously listed stars. Its 458.8 d DR4 orbit already appears in `catalog.csv` (column `gaia_dr4_nss`) of [nss-tess-eclipses](https://skydex.org/nss-tess-eclipses).
- None of the other 17 stars has an outer orbit in these tables or the supplementary ones. TYC 8531-653-1 (new EA) has a 6.3 sigma acceleration, a possible third body.

## Limits
- Triples are candidates: no joint fit, and no epoch data were used.
- Why the DR3 phase differed was not tested.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
