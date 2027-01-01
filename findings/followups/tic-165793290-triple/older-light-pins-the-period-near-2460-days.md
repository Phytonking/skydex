---
parent: tic-165793290-triple
id: older-light-pins-the-period-near-2460-days
title: "TIC 165793290: light from 2014 to 2025 pins the third star near 2,460 days"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "We added ZTF and Gaia brightness data to the eclipse clock. The third star holds up, and the clock alone gives 2,460 days (2,350 to 2,600). Periods above 3,000 days fit clearly worse. The eclipse of 3 January 2027 should come about 7.5 minutes late."
reproduce:
  command: cd findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/clock.py
      label: "Sun correction"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/times.py
      label: "Own eclipse times and eclipse shape"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/times.txt
      label: "Output"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/tess_times.csv
      label: "Own TESS eclipse times"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/seasons.py
      label: "Clock in ZTF and Gaia without any orbit"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/seasons.txt
      label: "Output"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/seasons.csv
      label: "Table of ZTF seasons"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/orbit.py
      label: "Third-star orbit from the clock"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/orbit.txt
      label: "Output"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/profile.csv
      label: "Fit quality for every period"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/robust.py
      label: "Data left out, larger errors"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/robust.txt
      label: "Output"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/checks.py
      label: "Speeds, forecast, draws, planted orbits"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/checks_rest.txt
      label: "Output, speeds and forecast"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/checks_draws.txt
      label: "Output, orbits of the entry"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/checks_plant.txt
      label: "Output, planted orbits"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/p_tess.csv
      label: "Plot: TESS sectors"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/p_ztf.csv
      label: "Plot: ZTF half-years"
    - path: findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/p_fit.csv
      label: "Plot: orbit"
  data_inputs: "TESS full-frame cutouts (MAST); ZTF light curves (IRSA); Gaia DR4 epoch photometry (ESA); tables of the entry"
evidence:
  - label: "Period of the third star"
    value: "2,460 days (2,350 to 2,600 at 2 sigma)"
  - label: "Cost of longer periods"
    value: "chi-square +13 at 3,000 days, +19 at 4,050"
  - label: "ZTF in spring 2018"
    value: "eclipses 12.7 ± 0.7 min early, as foretold by the short period"
  - label: "Gaia speeds, not used in the fit"
    value: "0.96 ± 0.13 times the foretold motion"
  - label: "Third star"
    value: "about 0.45 Suns, stretch 0.51"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-165793290-triple/code/older-light-pins-the-period-near-2460-days/chart.csv", "x": "x", "y": ["s2", "s3"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Eclipses late or early (minutes)"
    series:
      - label: "TESS, one point per sector"
        style: points
        points:
          [[2019.66, -4.09], [2019.731, -3.09], [2020.176, 1.25], [2020.252, 1.9], [2020.328, 2.31], [2022.197, 4.81], [2022.274, 4.61], [2022.345, 4.42],
           [2024.195, -3.3], [2024.269, -3.84], [2024.361, -4.17]]
      - label: "ZTF, one point per half-year"
        style: points
        points:
          [[2018.291, -11.83], [2018.302, -12.73], [2018.497, -14.56], [2018.538, -13.4], [2019.237, -8.79], [2019.477, -8.29], [2020.156, -0.3], [2020.241, 2.52],
           [2020.522, 3.45], [2020.56, 1.67], [2021.287, 4.65], [2021.536, 5.24], [2022.319, 6.36], [2022.583, 2.21]]
      - label: "Third star, 2,460 days"
        style: line
        points:
          [[2014.527, -0.23], [2014.664, -0.14], [2014.801, -0.11], [2015.006, -0.2], [2015.075, -0.26], [2015.211, -0.43], [2015.348, -0.65], [2015.554, -1.07],
           [2015.759, -1.6], [2015.964, -2.23], [2016.17, -2.95], [2016.375, -3.75], [2016.58, -4.63], [2016.786, -5.57], [2017.06, -6.91], [2017.196, -7.61],
           [2017.812, -10.86], [2017.881, -11.21], [2018.018, -11.89], [2018.223, -12.82], [2018.292, -13.09], [2018.36, -13.33], [2018.428, -13.55], [2018.497, -13.72],
           [2018.565, -13.85], [2018.634, -13.93], [2018.702, -13.93], [2018.771, -13.86], [2018.839, -13.69], [2018.908, -13.4], [2018.976, -13], [2019.044, -12.45],
           [2019.113, -11.78], [2019.181, -10.97], [2019.25, -10.06], [2019.318, -9.08], [2019.455, -7.03], [2019.592, -5.04], [2019.66, -4.12], [2019.729, -3.24],
           [2019.797, -2.42], [2019.866, -1.66], [2019.934, -0.94], [2020.003, -0.28], [2020.071, 0.33], [2020.14, 0.89], [2020.208, 1.42], [2020.277, 1.9],
           [2020.345, 2.34], [2020.413, 2.74], [2020.482, 3.11], [2020.55, 3.45], [2020.619, 3.76], [2020.756, 4.28], [2020.824, 4.5], [2020.893, 4.7],
           [2020.961, 4.87], [2021.098, 5.15], [2021.166, 5.25], [2021.303, 5.4], [2021.44, 5.47], [2021.577, 5.48], [2021.782, 5.36], [2021.919, 5.21],
           [2021.988, 5.11], [2022.056, 5], [2022.193, 4.74], [2022.33, 4.43], [2022.467, 4.07], [2022.604, 3.67], [2022.809, 2.99], [2022.946, 2.49],
           [2023.083, 1.95], [2023.22, 1.38], [2023.425, 0.47], [2023.562, -0.17], [2023.836, -1.52], [2024.52, -5.12], [2024.657, -5.82], [2024.794, -6.49],
           [2024.931, -7.11], [2024.999, -7.39], [2025.068, -7.64], [2025.136, -7.87], [2025.205, -8.06], [2025.273, -8.21], [2025.342, -8.31], [2025.41, -8.34],
           [2025.478, -8.3], [2025.547, -8.17], [2025.615, -7.94], [2025.684, -7.58], [2025.752, -7.09], [2025.821, -6.47], [2025.889, -5.71], [2025.958, -4.84],
           [2026.026, -3.88], [2026.231, -0.82], [2026.3, 0.17], [2026.368, 1.11], [2026.437, 2.01], [2026.505, 2.85], [2026.574, 3.64], [2026.642, 4.37],
           [2026.71, 5.05], [2026.779, 5.68], [2026.847, 6.27], [2026.916, 6.81], [2026.984, 7.31], [2027.121, 8.18], [2027.19, 8.57], [2027.258, 8.92],
           [2027.395, 9.52], [2027.463, 9.78], [2027.6, 10.22], [2027.737, 10.56], [2027.874, 10.81], [2028.011, 10.97], [2028.148, 11.06], [2028.285, 11.08],
           [2028.422, 11.03], [2028.49, 10.98], [2028.627, 10.84], [2028.764, 10.64], [2028.901, 10.39], [2029.038, 10.09], [2029.243, 9.55], [2029.448, 8.91],
           [2029.585, 8.44], [2029.791, 7.66], [2029.927, 7.09]]
---

## Findings

**The third star holds up, and its period is now much better known. We added brightness data that the entry did not use: ZTF (2018 to 2025) and Gaia DR4 (2014 to 2020). The eclipse clock alone now gives 2,460 days (2,350 to 2,600 at 2 sigma). Periods above 3,000 days fit clearly worse.**

| | Entry | This check, clock only |
|---|---|---|
| Period of the third star | about 2,400 days, tail to 4,850 | 2,460 days (2,350 to 2,600) |
| Stretch of the orbit | 0.53 | 0.51 |
| Mass of the third star | 0.44 Suns | 0.45 Suns |
| Data | TESS times + Gaia positions | TESS + ZTF + Gaia brightness |

We did not use the Gaia positions. So this is a separate way to the same orbit. Our mass assumes that the pair weighs 1.24 Suns, as in the entry, and that we see the orbit edge-on.

### How each data set narrows the period

| Data | Best period | 2 sigma range | Cost of 4,050 days (chi-square) |
|---|---|---|---|
| TESS alone | 2,740 d | 1,800 d to our limit of 6,000 d | 0 |
| TESS + ZTF | 2,400 d | 2,300 to 2,850 d | 6 |
| TESS + ZTF + Gaia brightness | 2,460 d | 2,350 to 2,600 d | 19 |

### ZTF saw the eclipses 13 minutes early in 2018

This was before the first TESS data. It is a fair test of the entry's model, which never saw these points. The entry's orbits near 2,400 days say 12.4 minutes early for April 2018. ZTF shows 12.7 ± 0.7 (red light) and 11.8 ± 1.5 minutes (green light). The entry's orbits above 3,000 days say only 8.9 minutes. When we weigh 450 of the entry's own orbits by all our clock data, we get 2,420 days (2,345 to 2,517 at 95%), though only about 11 of them carry the weight.

### Forecast

Minutes after the entry's straight clock:

| Primary eclipse | Entry, best draw | This check | 2 sigma |
|---|---|---|---|
| 3 January 2027 | +12.7 | +7.5 | 3.2 to 10.0 |
| 5 July 2027 | +13.9 | +9.9 | 7.3 to 11.6 |
| 4 January 2028 | +14.0 | +11.0 | 9.4 to 11.9 |
| 30 December 2028 | +12.0 | +10.2 | 9.9 to 10.3 |

The entry's "early" option for January 2027 (down to −12 minutes) is no longer likely.

## Controls

- **Own eclipse times.** We measured 196 eclipses in the raw TESS images. For the 156 that the entry also has, the difference scatters by 0.20 minutes, with no shift.
- **Gaia speeds, not used in our fit.** Our clock foretells how fast the pair moves toward or away from us. Gaia's 48 speeds show 0.96 ± 0.13 times that motion. Chi-square drops from 104 to 51. The entry did a similar test with its own orbit and also got 0.96.
- **No third star.** A straight clock misses the TESS times by 3.5 minutes, and a steadily changing clock by 0.8. Our orbit misses by 0.28.
- **Planted orbits.** We made up data with a true period of 2,460 days, 9 times, and always got 2,400 or 2,550 on a coarse grid. With a true period of 4,050 days, short periods never won by more than 4 in chi-square. In the real data they win by 13 or more.
- **Leaving data out.** Without ZTF, or with larger errors for Gaia's points, the best period stays at 2,400 to 2,500 days. With the larger errors, 2,300 to 2,700 days is the range within about 3 to 4 in chi-square.

## Tests that did not settle anything

- **ZTF after mid-2022** has too few points inside eclipses to give a time of its own.
- **ZTF green and red light** prefer slightly different periods (2,280 and 2,460 days). Each one alone still allows long periods at 2 sigma.
- **ZTF infrared light** is useless here, because the star is too bright for it. We left it out.

## Limits

- Only 12 Gaia points lie in or right beside an eclipse, and they carry much of the weight against long periods.
- We used the eclipse shape from TESS for the other colours, with the depth left free.
- Our model has only the light delay. It leaves out the small direct pull of the third star on the pair. So our errors on the period may be somewhat too small.
- We did not check the tilt between the two orbits. The clock says nothing about it.

## Next steps

- One good eclipse time in 2027 would narrow the period more. The clock should be 7 to 12 minutes late by July.
- The entry's full model, with positions, should be run again with the ZTF and Gaia brightness data. That may also cure its convergence problem.
