---
parent: tic-250367029-tiny-star-not-warm-jupiter
id: fifth-dip-confirms-the-27-day-orbit
title: "TIC 250367029: a fifth dip and new speeds confirm the tiny star on a 27-day orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "TESS sector 102 shows a fifth dip one orbit before the last known one, which rules out the listed 22.3 days. Our own speeds give the same 88 Jupiters, and the dips fit the size of the star."
reproduce:
  command: cd findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/clock.py
      label: "Sun correction"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/lc.py
      label: "Own TESS light"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/lc.txt
      label: "Its output"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/stars.csv
      label: "Gaia DR4 stars in the field"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/share.py
      label: "Light of each star"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/share.txt
      label: "Its output"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/share.csv
      label: "Its table"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/peek.py
      label: "Start of sector 102, with the rule"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/peek.txt
      label: "Its output"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/comp.py
      label: "The same for ten other stars"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/comp.csv
      label: "The ten stars"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/comp.txt
      label: "Its output"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/sp.py
      label: "Own speeds"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/sp.txt
      label: "Its output"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/sp.csv
      label: "The speeds, also in three colours"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/orb.py
      label: "Orbit, Gaia check, mass"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/orb.txt
      label: "Its output"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/star.py
      label: "Width of the star"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/star.txt
      label: "Its output"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/fit.py
      label: "Joint fit of the dips"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/fit_a.txt
      label: "Output: dips alone and variants"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/fit_star.txt
      label: "Output: star density used"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/where.py
      label: "Which star dims"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/where.txt
      label: "Its output"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/drift.py
      label: "Planted dips for the picture test"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/drift.txt
      label: "Its output"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/drift65.py
      label: "Sector 65 after a gap"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/drift65.txt
      label: "Its output"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/checks.py
      label: "Planted dips, clock, second dip, next dips"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/checks.txt
      label: "Its output"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/final.py
      label: "Mass and radius"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/final.txt
      label: "Its output"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/p_our.csv
      label: "Plot: our speeds"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/p_entry.csv
      label: "Plot: speeds of the entry"
    - path: findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/p_orbit.csv
      label: "Plot: orbit"
  data_inputs: "HARPS spectra (ESO Science Archive), TESS full-frame cutouts of sectors 11, 38, 65, 102 and 103 (MAST), Gaia DR4 and DR3, speeds of the entry"
evidence:
  - label: "Period from the dips"
    value: "27.26831 +- 0.00008 days"
  - label: "Fifth dip"
    value: "BJD 2461127.206, 27.26 days before the next one"
  - label: "Mass"
    value: "88 +- 5 Jupiters for a star of 1.20 +- 0.10 Suns"
  - label: "Radius"
    value: "1.13 +- 0.04 Jupiters"
  - label: "Star density"
    value: "dips 0.16 (0.10 to 0.21) Suns, star itself 0.14 +- 0.02"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-250367029-tiny-star-not-warm-jupiter/code/fifth-dip-confirms-the-27-day-orbit/chart.csv", "x": "x", "y": ["s1", "s2"], "line": ["s3"]}
    mode: "scatter"
    x_label: "Place in the 27.268-day orbit (0 = dip)"
    y_label: "Speed of the star (km/s)"
    series:
      - label: "Our speeds"
        style: points
        points:
          [[0.011, -3.773], [0.087, -8.797], [0.161, -4.532], [0.281, 1.66], [0.3034, 2.022], [0.3547, 2.519], [0.4505, 2.85], [0.5009, 2.851],
           [0.5208, 2.813], [0.5744, 2.54], [0.6197, 2.559], [0.675, 2.26], [0.6845, 2.183], [0.7453, 1.778], [0.768, 1.551], [0.8672, 0.383]]
      - label: "Speeds of the entry"
        style: points
        points:
          [[0.011, -3.781], [0.087, -8.799], [0.161, -4.544], [0.281, 1.663], [0.3034, 2.034], [0.3547, 2.511], [0.4505, 2.855], [0.5009, 2.846],
           [0.5208, 2.804], [0.5744, 2.629], [0.6197, 2.556], [0.675, 2.262], [0.6845, 2.14], [0.7453, 1.779], [0.768, 1.568], [0.8672, 0.389]]
      - label: "Our orbit"
        style: line
        points:
          [[0, -3.245], [0.0084, -3.645], [0.0168, -4.079], [0.0252, -4.55], [0.0336, -5.06], [0.042, -5.609], [0.0504, -6.195], [0.0756, -8.06],
           [0.084, -8.622], [0.0924, -9.067], [0.1008, -9.319], [0.1092, -9.309], [0.1176, -8.998], [0.1261, -8.398], [0.1345, -7.576], [0.1429, -6.627],
           [0.1513, -5.639], [0.1597, -4.681], [0.1681, -3.792], [0.1765, -2.99], [0.1849, -2.279], [0.1933, -1.655], [0.2017, -1.108], [0.2101, -0.631],
           [0.2185, -0.214], [0.2269, 0.152], [0.2353, 0.472], [0.2437, 0.754], [0.2521, 1.003], [0.2605, 1.223], [0.2689, 1.418], [0.2773, 1.591],
           [0.2857, 1.746], [0.2941, 1.883], [0.3025, 2.006], [0.3109, 2.116], [0.3277, 2.301], [0.3445, 2.45], [0.3613, 2.567], [0.3782, 2.66],
           [0.395, 2.731], [0.4118, 2.784], [0.4286, 2.822], [0.4454, 2.846], [0.4706, 2.86], [0.4874, 2.856], [0.5126, 2.833], [0.5378, 2.791],
           [0.563, 2.731], [0.5882, 2.654], [0.6134, 2.56], [0.6303, 2.489], [0.6555, 2.367], [0.6723, 2.276], [0.6975, 2.123], [0.7227, 1.95],
           [0.7395, 1.821], [0.7563, 1.682], [0.7815, 1.448], [0.7983, 1.275], [0.8151, 1.086], [0.8319, 0.878], [0.8487, 0.649], [0.8655, 0.396],
           [0.8739, 0.259], [0.8824, 0.115], [0.8992, -0.199], [0.916, -0.551], [0.9244, -0.745], [0.9328, -0.95], [0.9412, -1.17], [0.9496, -1.405],
           [0.958, -1.658], [0.9664, -1.929], [0.9748, -2.22], [0.9832, -2.535], [0.9916, -2.876], [1, -3.245]]
---

## Findings

**TIC 250367029.01 holds up as a tiny star on a 27.268-day orbit. We measured the speeds and the dips again with our own code. We also found a fifth dip that the entry does not mention. It comes one orbit before the last known dip, so the listed period of 22.3 days is ruled out by TESS alone.**

| | Our result | The entry |
|---|---|---|
| Period from the speeds alone | 27.275 ± 0.019 days | the same orbit |
| Period from the dips | 27.26831 ± 0.00008 days | 27.26823 ± 0.00008 |
| Star's swing, K | 6.105 ± 0.008 km/s | 6.091 ± 0.008 |
| Stretch of the orbit | 0.560 ± 0.001 | 0.558 ± 0.001 |
| Mass | 88 ± 5 Jupiters (0.084 Suns) | 88 ± 5 |
| Radius | 1.13 ± 0.04 Jupiters | 1.1 ± 0.1 |

### New: a fifth dip

TESS sector 102 starts at BJD 2461127.02, in the middle of a predicted dip. So only the second half can be seen. Before we looked, we wrote down that the light must be 0.2% to 0.5% low until about 2461127.43 (± 0.03) and flat afterwards.

- The star is 0.25% low at the start. The light then returns to normal at 2461127.39, as planned.
- The jump is 0.30% within a few hours. At 380 other times in the same sector the largest drop is 0.19%, and the typical size is 0.06%.
- Ten other stars show no such jump (typical size 0.08%, largest 0.18%). Over a longer time of 8 hours, one of them drifts by 0.43%, so the sharp jump is the better evidence.
- With a full fit, the middle of this dip is 12 ± 10 minutes after the time given by the other four.

The next dip, in sector 103, comes 27.26 days later.

### The speeds

- We compared each of the 16 HARPS spectra with the mean of the others. No published speed went in. Our speeds agree with the entry's to 8 m/s.
- Our orbit leaves 11 m/s over. The best orbit at 22.31 days fails completely.
- The orbit from the speeds alone predicts all five dips within its errors.
- Blue, middle and red light give the same swing (6.112 ± 0.013, 6.098 ± 0.010 and 6.107 ± 0.015 km/s). A hidden second star would often spoil this.
- Planted speeds come back with an error below 0.1%.
- Gaia's 25 speeds from other years fit our orbit (chi-square 29, against 154 for a steady star). They see 0.97 ± 0.09 of our swing. None of 500 orbits moved to a wrong time does better than 54.

### Dips and speeds agree

The length and shape of the dips, with the orbit from the speeds, tell how dense the star is: 0.16 (0.10 to 0.21) Suns. The star's brightness, colour and Gaia distance give 0.14 ± 0.02. So the same star makes both signals. This test is new.

## Controls

- **Which star dims.** In sectors 11, 38 and 103 the lost light fits TIC 250367029 far better than any other Gaia star. Sector 65 is not clear, see below.
- **Light of other stars** in the aperture is 2% to 3%. We corrected for it.
- **Planted dips** come back with the right depth (within 2%) and with time errors of 4 to 6 minutes.
- **Other apertures, trends, or no sector 102** change the size ratio only from 0.0554 to 0.0571.

## Tests that did not settle anything

- **Sector 65.** Here the lost light is centred about 0.5 pixel (11″) beside the star, and faint stars near it fit better (which one depends on the method). This dip comes only 8 hours after a gap in the data, when the light had not settled. Planted dips right after a gap are also pushed away, by up to 0.6 pixel, but this depends on the trend we use. We therefore do not trust this picture, and we cannot fully explain it. The time and depth of this dip match the other four.
- **Steady clock.** The dip in sector 65 is also 12 minutes early. The five times give a chi-square of 6.6 for 3, so we made the errors larger.
- **A second dip**, when the tiny star goes behind, is not seen. The four values run from −248 to 276 parts per million. The expected dip is far smaller than that.

## Limits

- The mass uses a star of 1.20 ± 0.10 Suns, as in the entry. Gaia DR3 also gives 1.20. Like the entry, we find a 17% chance that the object is below 0.080 Suns.
- The spectra are the same as the entry's. Our method is different, but the data are not.
- Our first explanation for sector 65 was a brightness jump across the gap. A test showed that this was wrong, because our fit did not use the light before the gap.

## Next steps

- The next dip should be centred on 21 January 2027 at 15:39 UTC as seen from Earth, ± 6 minutes. The entry gives 15:32 ± 6 minutes, so both agree.
- After that: 17 February 22:02, 17 March 04:26 and 13 April 10:49 UTC.
