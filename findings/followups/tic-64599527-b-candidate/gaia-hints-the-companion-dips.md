---
parent: tic-64599527-b-candidate
id: gaia-hints-the-companion-dips
title: "TIC 64599527: the dip returns in two new sectors, and one Gaia pass hints that the faint companion is the star that dips"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The dip is real: it came back on time in two new TESS sectors. One Gaia pass near mid-dip finds the faint companion 3 to 4% fainter, as expected if the companion is eclipsed and not the bright star. This is a hint (2.0 to 2.6 sigma), not proof."
reproduce:
  command: cd findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/pas.py
      label: "Gaia passes of the companion with scan angles"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/pas.txt
      label: "Output"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/ccd.py
      label: "Nine detector readings of each pass"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/ccd.txt
      label: "Output"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/pairs.py
      label: "Passes one spin apart"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/pairs.txt
      label: "Output"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/gaiab.py
      label: "Clean passes compared at like angles"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/gaiab.txt
      label: "Output"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/sunclock.py
      label: "TESS clock"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/cen.py
      label: "Place of the dip in TESS pictures, with planted dips"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/cen.txt
      label: "Output"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/depth.py
      label: "Depth in each sector, with quiet times"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/depth.txt
      label: "Output"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/odds.py
      label: "Common clock, mean depth, odds and controls"
    - path: findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/odds.txt
      label: "Output"
  data_inputs: "Gaia DR4 epoch photometry, per-detector photometry and epoch astrometry of sources 5611405700286465024 and 5611405700298272512 (ESA); TESS full-frame cutouts, sectors 7, 33, 34, 87, 88, 109, 110, 111 (MAST); ephemeris from the entry"
evidence:
  - label: "New sectors 110 and 111"
    value: "dip at the right time, 477 +- 138 and 625 +- 151 ppm"
  - label: "Companion 0.19 h after mid-dip (Gaia)"
    value: "3.1 to 4.0% fainter; 3.0% expected if it is the star that dips"
  - label: "Odds from Gaia alone"
    value: "13 to 37 to 1 for the companion, seven ways of comparing"
  - label: "Other Gaia passes given the same test"
    value: "0 of 55, 0 of 47 and 1 of 51 do as well"
  - label: "Place of the dip in TESS pictures"
    value: "-0.4 +- 1.9 arcsec towards the companion at 1.6; cannot decide"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-64599527-b-candidate/code/gaia-hints-the-companion-dips/chart.csv", "x": "x", "y": ["s1", "s2"], "line": ["s3"]}
    mode: "scatter"
    x_label: "Hours from mid-dip"
    y_label: "Brightness of companion B against passes at a like angle (%)"
    series:
      - label: "Other clean Gaia passes"
        style: points
        points:
          [[-11.25, 0.492], [-10, -2.327], [-7.04, -0.34], [-5.77, 1.274], [0.84, 3.775], [2.62, -1.145], [3.56, 0.701], [5.33, -0.732],
           [6.84, 1.035], [8.79, -0.364], [9.56, -0.292], [10.74, -0.584], [11, 2.199], [11.34, -1.601]]
      - label: "The two passes in the dip"
        style: points
        points:
          [[0.19, -3.484], [-0.38, -2.115]]
      - label: "Expected if B is the star that dips"
        style: line
        points:
          [[-12, 0], [-0.52, 0], [-0.48, -0.002], [-0.46, -0.006], [-0.44, -0.023], [-0.42, -0.069], [-0.4, -0.167], [-0.38, -0.339],
           [-0.36, -0.578], [-0.34, -0.923], [-0.32, -1.367], [-0.3, -1.858], [-0.28, -2.285], [-0.26, -2.549], [-0.24, -2.744], [-0.22, -2.927],
           [-0.2, -3.049], [-0.18, -3.068], [0, -3.092], [0.18, -3.068], [0.2, -3.049], [0.22, -2.927], [0.24, -2.744], [0.26, -2.549],
           [0.28, -2.285], [0.3, -1.858], [0.32, -1.367], [0.34, -0.923], [0.36, -0.578], [0.38, -0.339], [0.4, -0.167], [0.42, -0.069],
           [0.44, -0.023], [0.46, -0.006], [0.48, -0.002], [0.52, 0], [12, 0]]
---

## Findings

**The dip is real and came back on time in two new TESS sectors. One Gaia pass hints that it happens on the faint companion B and not on the bright star A. That would make it an eclipse of a red dwarf and not a planet of the Sun-like star. The hint is 2.0 to 2.6 sigma, depending on the comparison, so it is not proof.**

The entry leaves open which star dips. B is only 1.6" from A, and TESS sees both as one. Gaia measures B by itself. If B is the star that dips, it must lose about 4% at mid-dip by the entry's figures. If A dips, B stays constant.

| | Entry | This check |
|---|---|---|
| Dip in sectors 7, 33, 34, 87, 88, 109 | yes | **yes, in each one** |
| Dip in sectors 110 and 111 (not in the entry) | – | **yes, 477 ± 138 and 625 ± 151 ppm, at the right time** |
| Mean depth | 996 ± 48 ppm | 791 ± 49 ppm (another dip shape and trend) |
| Period | 3.2320803 d | shorter by 0.0000022 ± 0.0000029 d, so the same |
| Gaia pass 0.19 ± 0.07 h after mid-dip | not used | **B is 3.1 to 4.0% fainter; 3.0% expected if B dips, 0 if A dips** |
| Gaia pass 0.38 ± 0.04 h before mid-dip | not used | B is 1.8 to 2.3% fainter; 0.2% expected (0 to 1%) |
| Place of the dip in the TESS pictures | on the pair | −0.4 ± 1.9" from A towards B; B is at 1.6", so no answer |

The first pass (BTJD 394.29) is the one that counts. All nine detectors saw B low, between 0.942 and 0.966 of its usual light. Six hours before, the same telescope crossed at nearly the same angle and saw B at 1.001.

Gaia's brightness of B is not steady, because light of A leaks in. We kept the 58 of 97 passes without clear leaks and compared each with others at a like scan angle. Those differ by 1.5 to 1.8% from one pass to the next. So a drop of 3.5% is rare but not impossible.

In numbers, the two passes together favour B by 13 to 37 to 1, for seven ways of comparing. These are the odds from Gaia alone. They must be set against the entry's shape fit, which prefers A if orbits are circular but allows B on an eccentric orbit.

## Controls

- **Other passes in place of the real one.** We gave every other clean pass the same test. With two ways of comparing, none of 55 and none of 47 reached the odds of the real pass. In the third way, which leaves out passes within 3 days, 1 of 51 did.
- **Planted dips.** We took 3% from B in the other passes. The middle odds were then 5 to 9, so the real pass is stronger than usual but not odd.
- **Star A at the same passes.** It was at 1.003 both times. That is no help, as a dip of 0.1% is below its scatter of 0.5%.
- **Quiet times.** The errors of the TESS depths are the scatter of 150 false dips per sector at other phases. The formal errors were up to 2.2 times too small.
- **Planted dips in TESS pictures.** Dips put on A and on B came back with a scatter of 3.6" or more in each sector. This is why the place of the dip cannot decide.

## Tests that did not settle anything

- **Depth over the years.** Sectors 110 and 111 together give 544 ± 102 ppm, less than the mean. One constant depth still fits all eight sectors (chi-squared 12.3 for 7). With a smaller aperture sector 111 gives 810 ppm. We do not claim a change.
- **The second Gaia pass.** It falls at the edge of the dip, and it is a little low. Of the other passes, 5 to 7 of about 50 are as low.

## Limits

- The hint rests on one pass of Gaia. B could also have been low for another reason, such as a spot or a small change in the leak.
- We chose the rule for clean passes after looking at the list of brightnesses. Both passes in the dip meet it.
- The odds assume a dark body in front of B and the entry's 2.54% for B's share of the light.
- We did not check the spectra, the brown dwarf orbit or the false-alarm odds of the entry.

## Next steps

- The entry's plan is the right one: a telescope that splits the pair, on 1 February 2027 near 02:32 UTC from Chile. If B dips by 3 to 4%, one night will show it.
- Until then the object should not be counted as a planet of the bright star.
