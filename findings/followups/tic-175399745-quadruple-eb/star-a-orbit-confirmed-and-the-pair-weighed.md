---
parent: tic-175399745-quadruple-eb
id: star-a-orbit-confirmed-and-the-pair-weighed
title: "TIC 175399745: positions confirm the 280-day orbit of star A, and the eclipsing pair is weighed"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Gaia positions alone show the 280-day orbit of star A. The lines of both stars in the eclipsing pair are found, which gives about 1.2 and 0.76 Suns. The blended star C could be separated because its lines shift with the scan direction."
reproduce:
  command: cd findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/tap.py
      label: "Gaia archive query"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/tpl.py
      label: "Template stars"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/orbit.py
      label: "Cleans the Gaia positions"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/starA.py
      label: "Star A: blind period searches"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/jointA.py
      label: "Star A: joint orbit"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/orbA_cut10.txt
      label: "Output, limit 1.0 arcsec"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/orbA_cut18.txt
      label: "Output, limit 1.8 arcsec"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/orbA_cut24.txt
      label: "Output, limit 2.4 arcsec"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/bc.py
      label: "Three stars in the B and C spectra"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/bc.txt
      label: "Output"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/bctest.py
      label: "Controls"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/bctest.txt
      label: "Output"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/visits.py
      label: "Speeds for the chart"
    - path: findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/visits.txt
      label: "Output"
  data_inputs: "Gaia DR4 positions, speeds and single spectra of stars A, B and C (ESA); template stars (ESA); TESS eclipse times from the entry"
evidence:
  - label: "Star A, positions alone"
    value: "282 days in a blind search; with speeds 283 (279 to 286)"
  - label: "Masses of the eclipsing pair"
    value: "about 1.2 (0.9 to 1.5) and 0.76 (0.66 to 0.86) Suns"
  - label: "Shift of star C with scan direction"
    value: "52.5 +- 1.9 km/s; 53 expected"
  - label: "Faint star of the pair"
    value: "gain 24 to 59; made-up sets without it 3.6 at most"
  - label: "Speed of the pair and of star C"
    value: "both -24.3 km/s"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-175399745-quadruple-eb/code/star-a-orbit-confirmed-and-the-pair-weighed/chart.csv", "x": "x", "y": ["s3", "s4"], "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Turn of the 3.88-day orbit, from the eclipse of the brighter star"
    y_label: "Speed (km/s)"
    series:
      - label: "Brighter star, each spectrum"
        style: points
        points:
          [[0.42, -58.5], [0.439, -44.4], [0.617, 22.6], [0.636, 18.1], [0.682, 40.3], [0.701, 39.8], [0.746, 42.5], [0.811, 42],
           [0.875, 22.8], [0.087, -54.9], [0.94, -5.6], [0.386, -71], [0.943, -2.2], [0.962, -12.4], [0.701, 38], [0.72, 38.7],
           [0.765, 46.4], [0.554, -4], [0.308, -87.1], [0.622, 20.8], [0.05, -44.5], [0.376, -67.4], [0.169, -89.5], [0.84, 27.2],
           [0.289, -81.6], [0.634, 10.6]]
      - label: "Star C, each spectrum"
        style: points
        points:
          [[0.42, -32.1], [0.439, -27.3], [0.617, -18.4], [0.636, -21.8], [0.682, -27.8], [0.701, -34.4], [0.746, -25.2], [0.811, -20.4],
           [0.875, -29.5], [0.087, -19.7], [0.94, -28.9], [0.386, -27.6], [0.943, -26.2], [0.962, -21.4], [0.701, -24.6], [0.72, -24.6],
           [0.765, -16.6], [0.554, -22.5], [0.308, -16.2], [0.622, -20.6], [0.05, -24.8], [0.376, -22.6], [0.169, -19.4], [0.84, -24.9],
           [0.289, -30.6], [0.634, -41.2]]
      - label: "Orbit, brighter star"
        style: line
        points:
          [[0, -24.2], [0.013, -29.4], [0.025, -34.5], [0.038, -39.6], [0.062, -49.4], [0.075, -54.1], [0.088, -58.6], [0.1, -62.9],
           [0.125, -70.7], [0.15, -77.4], [0.175, -82.8], [0.188, -85], [0.2, -86.8], [0.213, -88.2], [0.225, -89.2], [0.238, -89.8],
           [0.25, -90], [0.263, -89.8], [0.275, -89.2], [0.288, -88.2], [0.3, -86.8], [0.312, -85], [0.325, -82.8], [0.338, -80.3],
           [0.363, -74.2], [0.388, -66.9], [0.413, -58.6], [0.425, -54.1], [0.438, -49.4], [0.45, -44.6], [0.463, -39.6], [0.475, -34.5],
           [0.488, -29.4], [0.5, -24.2], [0.513, -19.1], [0.537, -8.9], [0.55, -3.9], [0.562, 0.9], [0.575, 5.6], [0.588, 10.1],
           [0.6, 14.4], [0.625, 22.2], [0.65, 28.9], [0.675, 34.3], [0.688, 36.5], [0.7, 38.3], [0.713, 39.7], [0.725, 40.7],
           [0.738, 41.3], [0.75, 41.5], [0.763, 41.3], [0.775, 40.7], [0.788, 39.7], [0.8, 38.3], [0.812, 36.5], [0.825, 34.3],
           [0.838, 31.8], [0.863, 25.7], [0.888, 18.4], [0.913, 10.1], [0.925, 5.6], [0.938, 0.9], [0.95, -3.9], [0.963, -8.9],
           [0.975, -14], [0.988, -19.1], [1, -24.2]]
      - label: "Orbit, fainter star"
        style: line
        points:
          [[0, -24.2], [0.013, -16.1], [0.025, -7.9], [0.038, 0.1], [0.062, 15.6], [0.075, 23.1], [0.088, 30.2], [0.1, 37],
           [0.125, 49.5], [0.15, 60.1], [0.175, 68.6], [0.188, 72.1], [0.2, 74.9], [0.213, 77.1], [0.225, 78.7], [0.238, 79.7],
           [0.25, 80], [0.263, 79.7], [0.275, 78.7], [0.288, 77.1], [0.3, 74.9], [0.312, 72.1], [0.325, 68.6], [0.338, 64.6],
           [0.363, 55], [0.388, 43.4], [0.413, 30.2], [0.425, 23.1], [0.438, 15.6], [0.45, 8], [0.463, 0.1], [0.475, -7.9],
           [0.488, -16.1], [0.5, -24.2], [0.513, -32.4], [0.537, -48.6], [0.55, -56.5], [0.562, -64.1], [0.575, -71.6], [0.588, -78.7],
           [0.6, -85.5], [0.625, -98], [0.65, -108.6], [0.675, -117.1], [0.688, -120.5], [0.7, -123.4], [0.713, -125.6], [0.725, -127.2],
           [0.738, -128.2], [0.75, -128.5], [0.763, -128.2], [0.775, -127.2], [0.788, -125.6], [0.8, -123.4], [0.812, -120.5], [0.825, -117.1],
           [0.838, -113.1], [0.863, -103.5], [0.888, -91.9], [0.913, -78.7], [0.925, -71.6], [0.938, -64.1], [0.95, -56.5], [0.963, -48.6],
           [0.975, -40.6], [0.988, -32.4], [1, -24.2]]
---

## Findings

**The five-star system holds up, and two parts of it are now firmer. Star A really has a companion: Gaia's positions show the same orbit of about 280 days as its speeds. And the eclipsing pair can be weighed: we found the lines of both of its stars, and they have about 1.2 and 0.76 Suns.**

| | Entry | This check |
|---|---|---|
| Star A: orbit | 277.2 days, from speeds | **confirmed by positions alone: 282 days. Both together: 283 (279 to 286) days** |
| Star A: companion | at least about 0.36 Suns | 0.4 to 0.7 Suns |
| Star A: shape of the orbit | poorly known | clearly stretched, but still poorly known (0.4 to 0.9) |
| Eclipsing pair: speed of the brighter star | "effective" 40 ± 9 km/s | **65.5 ± 1.6 km/s** |
| Eclipsing pair: speed of the fainter star | not separable | **104 ± 13 km/s** |
| Eclipsing pair: masses | not measured | **1.2 (0.9 to 1.5) and 0.76 (0.66 to 0.86) Suns** |
| Speed of pair B and of star C | C at -20.3 km/s | both at -24.3 km/s, equal within 1.9 |

### The pair B and star C: three stars in one spectrum

Star C is only 0.37 arcseconds from the pair. The entry says that Gaia's spectra cannot separate the three stars. With one extra idea they can.

Gaia's spectrograph has no slit. A star that is off-centre has its lines at the wrong place. So the lines of star C must move as Gaia scans the pair from different directions. For 0.37 arcseconds the shift should reach 53 km/s. We left its size free and fitted all 26 single spectra with three real template stars.

| | Expected | Found |
|---|---|---|
| Largest shift of star C's lines | 53 km/s | **52.5 ± 1.9 km/s** |
| Direction of star C from the pair | 243 degrees, from Gaia's positions | **240 degrees**, in steps of 20 |

All 30 starting points ended at this answer, even those with no shift or a shift to the wrong side. Without the shift the fit is worse by 502 in chi-squared. The shift also explains why Gaia's own speeds for star C seem to run from -6 to -47 km/s. Star C itself shows no sign of changing speed.

Once star C is in its place, both stars of the pair appear. The phase comes from the entry's TESS eclipses. The fainter star gives about 5% of the light in the spectra.

### Star A: the positions agree

Gaia DR4 lists no orbit for star A. We searched its positions for any period from 11 days to 8 years, without using the speeds. The best period was 282 days. It reaches a chi-squared of 107. The next best, 15.5 days, has 193, and no orbit at all has 1080.

The positions have a trap. Pair B with star C lies 3.4 arcseconds away. In some scans it runs almost side by side with star A, and then the position of A is wrong by up to 0.9 mas. We left out scans where the two are less than 1.8 arcseconds apart along the scan. The unexplained noise then falls from 0.29 to 0.07 mas. We chose this limit after seeing the bad points. With limits of 1.0 and 2.4 arcseconds the joint period is 285 and 283 days.

## Controls

- **Shuffled speeds of star A.** The real speeds reach a chi-squared of 23. Three shuffled sets reach 120 to 136 at best.
- **Halves of star A's data.** Odd and even positions, early and late positions, and odd and even speeds give 277 to 286 days.
- **Wrong eclipse phase.** Moving the phase of the pair by 0.1 to 0.9 of a turn makes the fit worse by 501 to 941. At half a turn, where the two stars swap roles, it is worse by 74.
- **The faint star without template stars.** Templates can fool such a test. So we let the brighter star and star C share one completely free spectrum. The faint star then improves the fit by 24 to 59, always at a speed of 90 to 110 km/s. Twelve made-up sets without it reach 3.6 at most.
- **Made-up spectra with the faint star.** In 27 sets the fit returned 105 km/s for a planted 104, with a scatter of 13. Its light came back too low, 3.1% for 4.5%.

## Tests that did not settle anything

- **What star A's companion is.** If it is dark, it has 0.38 to 0.66 Suns. A red or orange dwarf and a white dwarf both fit.
- **Light from that companion.** The orbit of the light seems smaller than the orbit from the speeds, 0.17 against 0.28 au. That would mean some light from the companion. But a dark companion fits almost as well, worse by 3 in chi-squared.

## Limits

- The speed of the faint star is the weak point. Odd spectra give 89 km/s and even ones 111. Other templates give 93 to 116. The mass of the brighter star changes from 0.9 to 1.6 Suns with it.
- We assumed a round orbit seen edge-on for the pair. The eclipses support both.
- Star A was not watched well near its closest approach. That is why the shape of the orbit is uncertain.
- All spectra, speeds and positions come from Gaia. Only the eclipse times come from TESS.

## Next steps

- Two spectra of pair B with high resolution, a quarter turn before and after an eclipse, would fix both masses. The lines are then 170 km/s apart.
- Spectra of star A near its closest approach would fix the shape of its orbit and the companion's mass.
- The scan-direction trick should work for other close doubles in Gaia DR4. Their listed speeds should be used with care.
