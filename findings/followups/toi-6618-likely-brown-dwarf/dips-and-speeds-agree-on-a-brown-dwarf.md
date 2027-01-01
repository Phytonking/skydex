---
parent: toi-6618-likely-brown-dwarf
id: dips-and-speeds-agree-on-a-brown-dwarf
title: "TOI-6618.01 holds up: 27 dips and new speeds agree on a brown dwarf of 39 Jupiters"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Our own speeds give 38.9 Jupiters, and 27 TESS dips give 0.89 Jupiters wide. The shape of the dips fits the stretched orbit from the speeds. A hidden star is not excluded, but it would make the real mass larger, not smaller."
reproduce:
  command: cd findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/chart.csv
      label: The numbers in the chart
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/run.sh
      label: "Runs every test"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/cfg.py
      label: "Settings"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/clock.py
      label: "Sun correction"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/star.py
      label: "Width of the star"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/star.txt
      label: "Its output"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/lc.py
      label: "Own TESS light"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/lc.txt
      label: "Its output"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/stars.csv
      label: "Gaia DR4 stars in the field"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/share.py
      label: "Light of each star"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/share6618.csv
      label: "Its table"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/fit.py
      label: "Joint fit of the dips"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/fit_free.txt
      label: "Output: dips alone"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/fit_star.txt
      label: "Output: star density used"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/fit_wide.txt
      label: "Output: wider aperture"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/checks.py
      label: "Planted dips, which star, shuffles"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/checks.txt
      label: "Its output"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/fer.py
      label: "Own speeds from the spectra"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/fer.txt
      label: "Its output"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/fer.csv
      label: "The speeds, also in three colours"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/gaia_rv.csv
      label: "Gaia DR4 speeds"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/orb.py
      label: "Orbit"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/orb.txt
      label: "Its output"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/blend.py
      label: "Hidden star test"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/blend.txt
      label: "Its output"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/final.py
      label: "Mass, radius, next dip"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/final.txt
      label: "Its output"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/p_our.csv
      label: "Plot: our speeds"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/p_entry.csv
      label: "Plot: speeds of the entry"
    - path: findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/p_orbit.csv
      label: "Plot: orbit"
  data_inputs: "FEROS spectra (ESO Science Archive), TESS full-frame cutouts (MAST), Gaia DR4 and DR3, speeds of the entry"
evidence:
  - label: "Mass"
    value: "38.9 (36.8 to 40.9) Jupiters"
  - label: "Radius"
    value: "0.89 +- 0.04 Jupiters"
  - label: "Swing in blue, middle, red"
    value: "2.06 +- 0.08, 2.12 +- 0.03, 2.01 +- 0.04 km/s"
  - label: "Star density from the dips"
    value: "0.30 (0.20 to 0.35) Suns; the orbit predicts 0.22 to 0.29"
  - label: "Star 30 arcsec away"
    value: "does not dim: -49 +- 91 ppm"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/toi-6618-likely-brown-dwarf/code/dips-and-speeds-agree-on-a-brown-dwarf/chart.csv", "x": "x", "y": ["s1", "s2"], "line": ["s3"]}
    mode: "scatter"
    x_label: "Place in the 35.788-day orbit (0 = dip)"
    y_label: "Speed of the star (km/s)"
    series:
      - label: "Our speeds"
        style: points
        points:
          [[-0.4829, -0.729], [-0.3842, -0.136], [-0.3612, 0.102], [-0.3143, 0.671], [-0.1772, 2.538], [-0.1663, 2.608], [-0.0686, 1.773], [-0.0131, 0.824],
           [0.081, -0.512], [0.1548, -1.006], [0.1705, -1.075], [0.2979, -1.568]]
      - label: "Speeds of the entry"
        style: points
        points:
          [[-0.4829, -0.953], [-0.3842, -0.001], [-0.3612, 0.125], [-0.3143, 0.724], [-0.1772, 2.654], [-0.1663, 2.781], [-0.0686, 1.759], [-0.0131, 0.685],
           [0.081, -0.425], [0.1548, -1.003], [0.1705, -1.109], [0.2979, -1.755]]
      - label: "Our orbit"
        style: line
        points:
          [[-0.5, -1.023], [-0.4833, -0.93], [-0.4667, -0.826], [-0.4583, -0.77], [-0.4417, -0.65], [-0.425, -0.517], [-0.4083, -0.372], [-0.4, -0.294],
           [-0.3833, -0.129], [-0.375, -0.04], [-0.3583, 0.147], [-0.3417, 0.35], [-0.3333, 0.457], [-0.325, 0.567], [-0.3083, 0.799], [-0.2917, 1.044],
           [-0.2833, 1.17], [-0.2417, 1.813], [-0.2333, 1.937], [-0.225, 2.057], [-0.2167, 2.17], [-0.2083, 2.276], [-0.2, 2.371], [-0.1917, 2.454],
           [-0.1833, 2.524], [-0.175, 2.577], [-0.1667, 2.614], [-0.1583, 2.632], [-0.15, 2.631], [-0.1417, 2.611], [-0.1333, 2.572], [-0.125, 2.513],
           [-0.1167, 2.438], [-0.1083, 2.346], [-0.1, 2.241], [-0.0917, 2.123], [-0.0833, 1.995], [-0.075, 1.86], [-0.0583, 1.574], [-0.0417, 1.28],
           [-0.025, 0.989], [-0.0167, 0.847], [0, 0.575], [0.0083, 0.446], [0.0167, 0.321], [0.025, 0.201], [0.0333, 0.086], [0.05, -0.127],
           [0.0583, -0.227], [0.075, -0.41], [0.0833, -0.495], [0.1, -0.651], [0.1083, -0.722], [0.1167, -0.789], [0.1333, -0.912], [0.1417, -0.968],
           [0.1583, -1.069], [0.175, -1.157], [0.1833, -1.196], [0.2, -1.266], [0.2083, -1.297], [0.225, -1.351], [0.2417, -1.395], [0.2583, -1.43],
           [0.2833, -1.466], [0.3, -1.479], [0.325, -1.484], [0.3333, -1.482], [0.35, -1.471], [0.3667, -1.453], [0.3833, -1.428], [0.3917, -1.412],
           [0.4, -1.395], [0.4167, -1.354], [0.4333, -1.305], [0.4583, -1.216], [0.475, -1.146], [0.4917, -1.067], [0.5, -1.023]]
---

## Findings

**TOI-6618.01 holds up as a likely brown dwarf. We measured the speeds again from the 12 ESO spectra, and used 27 TESS dips instead of eight. The object weighs 39 Jupiters and is 0.89 Jupiters wide. A new test also works: the shape of the dips fits the stretched orbit that the speeds give.**

| | Our result | The entry |
|---|---|---|
| Star's swing, K | 2.06 ± 0.03 km/s | 2.16 ± 0.09 |
| Stretch of the orbit | 0.282 ± 0.009 | 0.27 ± 0.02 |
| Mass | 38.9 (36.8 to 40.9) Jupiters | 38.8 ± 3.6 |
| Radius | 0.89 ± 0.04 Jupiters | 0.95 ± 0.05 |
| Period | 35.78847 ± 0.00006 days | 35.789 |

We used a star 1.30 ± 0.10 Suns heavy and 1.79 ± 0.07 Suns wide. The entry used 1.2 and 1.90 from the TESS catalogue. With the entry's star, our mass is 36.9 (33.9 to 39.7) and our radius 0.94 (0.90 to 0.99) Jupiters. Most of the differences come from the star, not from the new data.

### The speeds

- We compared each spectrum with the mean of the others. The oxygen lines of the Earth's air gave the zero point.
- Our speeds scatter by 0.07 km/s around the orbit (entry: 0.09).
- Planted speeds come back with an error below 0.2%.
- The swing is the same in all colours: 2.06 ± 0.08 km/s in blue, 2.12 ± 0.03 in the middle and 2.01 ± 0.04 in red.
- None of 1,000 shuffled orders of the speeds comes close to the real fit (best chi-square 364, real 12.8).

### The dips

- **More dips.** TESS covers this star in 45 sectors. We kept 27 dips. Our rule, set before any fit, was that the sky light must stay calm.
- **Size ratio.** The object is 0.0510 ± 0.0010 times as wide as the star. Other trends, windows and apertures give 0.0502 to 0.0513.
- **Planted dips.** A ratio of 0.0514 came back as 0.0515 ± 0.0005 at 16 empty places.
- **Right star.** A star 30″ away gives 10% to 15% of the light in our small aperture. It does not dim: we find −49 ± 91 parts per million there, and 2,779 ± 89 at TOI-6618.
- **Even and odd dips** are equal (2,646 ± 58 and 2,602 ± 58 parts per million), and there is no second dip half an orbit later (−20 ± 45).

### Dips and speeds agree

On a stretched orbit the dips are shorter or longer than on a round one. Our orbit says that the star should look 1.27 times denser in the dips than it is. So we expect 0.22 to 0.29 Suns, depending on the star used. The dips alone give 0.30 (0.20 to 0.35). This is a check that the same star makes both signals.

## Tests that did not settle anything

- **A hidden star in the spectra.** The entry names this as the main way it could be wrong. A star that stays still would widen the lines when the main star moves. We see no widening (−0.009 ± 0.032). But planted stars show that this test is weak: even 30% of the light is not clearly seen.
- The same planted stars show something more useful. A hidden star makes the swing look **smaller**, not bigger. With 10% of the light from a hidden star, the real mass would be about 46 Jupiters. With 30%, it would be about 64. That is still below the limit for a star (near 75 to 80).
- **Gaia's own speeds** are too rough to add much: 2.4 (1.8 to 3.0) km/s. They agree with ours.
- **Single dips** scatter more than their errors (chi-square 51 for 26). We made our error on the size 1.4 times larger for this.

## Limits

- The speeds come from the same 12 spectra as the entry's. Our method is different, but the data are not.
- The star is the largest source of error. Different catalogues give widths from 1.75 to 1.99 Suns. The dips cannot tell these apart.
- The size ratio above uses the star density expected from the orbit. The dips alone give 0.0514 (0.0505 to 0.0528).

## Next steps

- High-resolution imaging would still be the best test for a hidden star.
- The next dip should be centred on 23 January 2027 at 11:59 UTC (± 4 minutes, time as seen from the Sun). The TESS list gives a time 35 minutes later, with an error of about 70 minutes.
