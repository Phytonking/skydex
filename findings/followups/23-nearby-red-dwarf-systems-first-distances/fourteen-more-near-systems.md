---
parent: 23-nearby-red-dwarf-systems-first-distances
id: fourteen-more-near-systems
title: "Fourteen more near systems, filed in SIMBAD as something else or without a distance"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "The first search set aside stars that SIMBAD lists without a parallax. Fourteen of them deserve a place beside the 23: red dwarf systems 26 to 41 pc away, each with a first usable parallax from Gaia DR4. At least nine are double. CatWISE motions support 13."
reproduce:
  files:
    - path: findings/followups/23-nearby-red-dwarf-systems-first-distances/code/fourteen-more-near-systems/fourteen.csv
      label: The fourteen systems with measured values
    - path: findings/followups/23-nearby-red-dwarf-systems-first-distances/code/fourteen-more-near-systems/a.py
      label: Gets DR4 partners, CatWISE motions and 2MASS magnitudes
    - path: findings/followups/23-nearby-red-dwarf-systems-first-distances/code/fourteen-more-near-systems/mk.py
      label: Builds the table
    - path: findings/followups/23-nearby-red-dwarf-systems-first-distances/code/fourteen-more-near-systems/known_check.py
      label: Checks lists of known objects
  data_inputs: "Gaia DR4 (Gaia@AIP); CatWISE2020 and 2MASS (VizieR); SIMBAD"
evidence:
- label: Systems
  value: "14, at 26 to 41 pc"
- label: Nearest to us with no earlier notice found
  value: "J0908-6453, 27.7 pc, moving 0.27 arcsec a year"
- label: Independent motion
  value: "13 of 14 agree with CatWISE"
---

## Findings
The main page removed every star with a SIMBAD entry at its place. That was too strict. SIMBAD often has only an X-ray source there, a spectrum without a distance, or a different star behind. We went back to those entries and kept the ones where SIMBAD gives no parallax above 20 mas and no matching motion.

| Name | Gaia DR4 number | Distance (pc) | Parallax (mas) | G | Separation (arcsec) | Motion, Gaia (mas/yr) | Motion, CatWISE (mas/yr) | What SIMBAD has there |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| J1509+1502 | 1183962474501861632 | 25.7 | 35.21 ± 0.30, 38.91 ± 0.21 | 15.72, 15.95 | 0.19 | -33, -114 | -38, -100 | LAMOST M7 dwarf, no distance |
| J0908-6453 | 5296436025987000704 | 27.7 | 36.13 ± 0.29 | 13.29 | not split | -138, -235 | -142, -240 | bare UCAC4 star |
| J0131-0631 | 2478731596250663680 | 32.1 | 31.19 ± 0.02, 31.10 ± 0.03 | 13.51, 14.06 | 0.24 | -98, -112 | -106, -142 | GR* 96, with another motion |
| J1319-7317 | 5839427163308007936 | 32.8 | 30.43 ± 0.01, 30.48 ± 0.01 | 12.35, 12.70 | 0.27 | -115, 96 | -109, 100 | parallax of a background star |
| J0442+2610 | 148300620823307648 | 32.9 | 30.36 ± 0.90 | 15.81 | not split | -74, -31 | -86, -48 | M4 dwarf, no distance |
| J1006+4126 | 803881095991390848 | 32.9 | 30.35 ± 0.24, 30.33 ± 0.24 | 14.93, 14.99 | 0.22 | 24, 15 | 30, 24 | LAMOST M6 dwarf, no distance |
| J1843-3509 | 6735206261492855168 | 33.1 | 30.17 ± 0.03, 29.48 ± 0.27 | 13.71, 13.87 | 0.21 | 78, -114 | 58, -130 | background star only |
| J0928-8610 | 5189981997375238784 | 34.0 | 29.40 ± 0.17 | 13.80 | not split | -60, 117 | -73, 127 | 2MASS star, no distance |
| J0536-0006 | 3220821783729309312 | 35.3 | 28.31 ± 0.03, 28.34 ± 0.07 | 14.24, 14.77 | 0.66 | 198, -63 | 218, -70 | X-ray star, M4.5, no distance |
| J1731+1429 | 4542773822218920832 | 36.9 | 27.08 ± 0.22 | 14.58 | not split | -6, 44 | -8, 43 | LAMOST M3 dwarf, no distance |
| J1347-2134 | 6288602093017673859 | 29 to 37 | 29.99 ± 0.61, 34.39 ± 0.17, 26.97 ± 0.10 | 16.97, 17.09, 17.16 | 0.39 | 50, -68 | 28, -83 | X-ray source only |
| J1308+1052 | 3735968957305096064 | 37.1 | 26.92 ± 0.81 | 16.25 | not split | 57, -2 | 57, 7 | LAMOST M7 dwarf, no distance |
| J0106+1053 | 2583147302097818496 | 37.4 | 27.15 ± 0.18, 26.74 ± 0.04 | 12.92, 13.70 | 0.19 | 80, -29 | 61, -22 | X-ray source only |
| J0211+4545 | 353027933568284416 | 40.8 | 24.48 ± 0.06, 25.59 ± 0.14 | 15.36, 15.72 | 0.26 | -277, -110 | none | bright star 4 arcsec away only |

- **J0908-6453** is the least known. SIMBAD has a bare UCAC4 number, and no list of moving or near stars that we checked has it. Its fit is poor (RUWE 24), so it is probably a close double, and its distance may shift by a few percent.
- **J1319-7317** was a victim of a mix-up. Lépine & Gaidos (2011) had it as a near red dwarf. Gaia DR2 then measured a star 1.9 arcsec away, far in the background, and SIMBAD gives that parallax (0.54 mas) to the red dwarf. DR4 puts it at 32.8 pc, as two stars 0.27 arcsec apart.
- **J0211+4545** lies 4 arcsec from the A-type star BD+45 563, which is about 230 pc away. They are not related.
- **J1347-2134** and **J0106+1053** are at the places of ROSAT X-ray sources. An active red dwarf is a likely source of the X-rays.

## What was known
Cook et al. (2016) list seven of the fourteen as red dwarf candidates (J1509+1502, J0131-0631, J0442+2610, J1006+4126, J0536-0006, J0106+1053 and J1308+1052). LAMOST or Kirkpatrick et al. (2016) have spectra of six. Kirkpatrick et al. (2014) have the motions of J0536-0006, J0928-8610 and J1319-7317. What is new is the parallax, and for most the second star. A Skydex table of DR4 pair orbits has J1006+4126, J1843-3509 and J0211+4545.

## Limits
- The parallaxes of the two stars in a close pair can differ by more than their errors. J1509+1502 has 35.2 and 38.9 mas, so its distance is between 25.7 and 28.4 pc.
- Gaia has three entries for J1347-2134, from 27.0 to 34.4 mas. It is probably one pair counted twice. Its distance is not settled.
- J0211+4545 has no CatWISE or 2MASS entry of its own because of the bright star. Only Gaia supports it.
- We left out J1144+6043, an M dwarf on the UltracoolSheet with an estimated distance of 26 pc (Sebastian et al. 2021). DR4 gives 36.5 pc.
