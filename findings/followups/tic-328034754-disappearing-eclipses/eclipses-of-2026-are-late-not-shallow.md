---
parent: tic-328034754-disappearing-eclipses
id: eclipses-of-2026-are-late-not-shallow
title: "TIC 328034754: the eclipses of 2026 are late, not shallow, so their end in 2027 is less certain"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The eclipses vanished and came back, as stated. But they did not shrink to 10.5% in 2026: they run late, and a fixed time window caught only their edges. Fitted with free times they are about 27% deep. The end forecast for 2027 is less certain."
reproduce:
  command: cd findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/getall.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/stars.txt
      label: "Name and place of the star"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/sunclock.py
      label: "Barycentric clock"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/abs.py
      label: "Light in TESS, per sector"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/abs.txt
      label: "Output"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/geo.py
      label: "Shape of an eclipse for each tilt"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/season.py
      label: "Depth and time for every year and survey"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/season.txt
      label: "Output"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/y26.py
      label: "The year 2026 and the controls"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/y26.txt
      label: "Output"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/tesst.py
      label: "TESS eclipse times"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/tesst.txt
      label: "Output"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/turn.py
      label: "Forecast of the end of the eclipses"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/turn.txt
      label: "Output"
    - path: findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/chart.py
      label: "Chart data"
  data_inputs: "ATLAS forced photometry (the finding's table); ASAS-SN Sky Patrol V3; ZTF light curves (IRSA); TESS full-frame cutouts, sectors 16, 17, 56, 57, 76, 77, 83, 84 (MAST)"
evidence:
  - label: "Depth in the middle of an eclipse in 2026"
    value: "27% (23 to 35%), finding 10.5% in a fixed window"
  - label: "Eclipse B in 2026"
    value: "1.6 +- 0.6 hours late"
  - label: "Mean drop of the finding's five readings"
    value: "10.5% measured, 9.3% expected from late eclipses, 18.4% from punctual ones"
  - label: "Largest depth with 300 false clocks"
    value: "5.7%"
  - label: "Eclipses below 2%, our value for 2026"
    value: "2027.4 (2027.3 to 2029.4)"
  - label: "Eclipses below 2%, our halves of 2026"
    value: "2029.5 (2029.1 to 2029.9)"
  - label: "TESS eclipse times, ours against the finding"
    value: "scatter 2.3 min for 26"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-328034754-disappearing-eclipses/code/eclipses-of-2026-are-late-not-shallow/chart.csv", "x": "x", "y": ["s3", "s4"], "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Hours from the finding's predicted middle"
    y_label: "Light of the star (% of normal), ATLAS 2026"
    series:
      - label: "Readings, eclipse A"
        style: points
        points:
          [[-10.16, 101.64], [-9.66, 97.57], [-8.4, 103], [-7.91, 99.33], [-6.33, 105.85], [-5.86, 105.31], [-2.92, 86.38], [4.37, 90.93],
           [5.91, 88.02], [6.24, 99.17], [6.64, 100.47], [8.71, 97.39], [9.04, 102.22], [9.53, 103.18], [10.76, 98.43]]
      - label: "Readings, eclipse B"
        style: points
        points:
          [[-10.23, 100.91], [-9.25, 101.62], [-9.25, 101.57], [-8.56, 98.84], [-6.54, 97.72], [-6.17, 97.82], [-5.99, 98.29], [-5.79, 97.81],
           [-3.97, 100.55], [-3.59, 95.57], [-1.24, 88.11], [-0.73, 89.36], [4.55, 90.02], [6.47, 99.42], [6.9, 97.34], [7.64, 100.17],
           [8.35, 100.03], [9.25, 95.49]]
      - label: "Fit, eclipse A"
        style: line
        points:
          [[-10.8, 100], [-5.28, 100], [-5.04, 99.89], [-4.8, 99.37], [-4.56, 98.59], [-4.32, 97.62], [-4.08, 96.45], [-3.84, 95.17],
           [-3.6, 93.77], [-3.36, 92.27], [-3.12, 90.69], [-2.88, 89.05], [-2.16, 84.03], [-1.92, 82.39], [-1.68, 80.79], [-1.44, 79.29],
           [-1.2, 77.89], [-0.96, 76.64], [-0.72, 75.56], [-0.48, 74.67], [-0.24, 74.02], [0, 73.62], [0.24, 73.48], [0.48, 73.62],
           [0.72, 74.02], [0.96, 74.67], [1.2, 75.56], [1.44, 76.64], [1.68, 77.89], [1.92, 79.29], [2.16, 80.79], [2.4, 82.39],
           [2.64, 84.03], [3.36, 89.05], [3.6, 90.69], [3.84, 92.27], [4.08, 93.77], [4.32, 95.17], [4.56, 96.45], [4.8, 97.62],
           [5.04, 98.59], [5.28, 99.37], [5.52, 99.89], [5.76, 100], [10.8, 100]]
      - label: "Fit, eclipse B (late)"
        style: line
        points:
          [[-10.8, 100], [-3.6, 100], [-3.36, 99.89], [-3.12, 99.37], [-2.88, 98.59], [-2.64, 97.62], [-2.4, 96.45], [-2.16, 95.17],
           [-1.92, 93.77], [-1.68, 92.27], [-1.44, 90.69], [-1.2, 89.05], [-0.48, 84.03], [-0.24, 82.39], [0, 80.79], [0.24, 79.29],
           [0.48, 77.89], [0.72, 76.64], [0.96, 75.56], [1.2, 74.67], [1.44, 74.02], [1.68, 73.62], [1.92, 73.48], [2.16, 73.62],
           [2.4, 74.02], [2.64, 74.67], [2.88, 75.56], [3.12, 76.64], [3.36, 77.89], [3.6, 79.29], [3.84, 80.79], [4.08, 82.39],
           [4.32, 84.03], [5.04, 89.05], [5.28, 90.69], [5.52, 92.27], [5.76, 93.77], [6, 95.17], [6.24, 96.45], [6.48, 97.62],
           [6.72, 98.59], [6.96, 99.37], [7.2, 99.89], [7.44, 100], [10.8, 100]]
---

## Findings

**The main story holds: the eclipses were gone from 2017 to 2021 and came back in 2022. But they did not get shallower by half in 2026, as the finding says. They now run late, so the finding's fixed time window caught only their edges. In the middle they still take about 27% of the light. The forecast that they end in 2027.2 to 2027.6 leans on that year and is much less certain than it looks.**

**1. What happened in 2026.** The finding averages all ATLAS readings within 3.6 hours of its predicted times. For 2026 that is five readings on three nights, with a mean drop of 10.5%. But one day shows that something is off. On 2026 May 15 the star was 10 to 20% fainter at 5.7 to 5.9 hours after the predicted middle of an eclipse. By then an eclipse on time would be over.

We fitted the depth and the time of both eclipses together. We used all ATLAS readings of 2026 near an eclipse and the ASAS-SN data of 2026.

| | 2026 |
|---|---|
| Light lost in the middle of an eclipse | 27% (23 to 35%) |
| ATLAS alone | 25% |
| ASAS-SN alone | 32% |
| First kind of eclipse (A) against the finding's clock | 0.9 ± 1.2 hours late |
| Second kind (B) | 1.6 ± 0.6 hours late |

Our fit gives 9.3% as the mean drop of the finding's own five readings. They show 10.5%. So late eclipses explain the low number. No change of depth by half is needed. With eclipses on time, the same depth would have given 18.4%.

This also settles a puzzle the finding names itself: ASAS-SN does not show the decline of 2026.

**2. The second half of 2026 shows no fading.** January to June gives 27%, July to December 34%.

**3. The forecast.** We used the finding's own model of an evenly turning orbit and its own tilts from 2022 to 2025. Only the value for 2026 was changed. We allowed 0.6 degrees of extra error, as in one of its variants.

| Value for 2026 | Eclipses fall below 2% | Range (68%) | Chance before 2027.65 |
|---|---|---|---|
| The finding's 10.5%, read as the depth | 2026.9 or earlier | up to 2027.0 | 95% |
| None | 2028.0 | 2027.5 to 2028.7 | 24% |
| Ours, whole year | 2027.4 | 2027.3 to 2029.4 | 70% |
| Ours, two halves | 2029.5 | 2029.1 to 2029.9 | 3% |

The same model gives dates between 2027 and 2030, depending on small changes. So an end in 2027 is possible, but not secured.

**4. What we confirm.**

- **Gone and back.** Our fits of ZTF find at most 2% depth in each year from 2018 to 2021. Then 27% in 2022, 46% in 2023, 32% in 2024 and 34% in 2025.
- **TESS times.** We measured all 26 eclipse times again with our own light curves. They agree within 2.3 minutes (median difference 0.1). The strange last one is real: we find it 88 minutes late, the finding 85.
- **TESS depths.** Compared with sector 56, sectors 76, 83 and 84 lose 1.52, 1.35 and 1.28 times as much light (finding 1.50, 1.26 and 1.24).

## Controls

- **Planted eclipses.** We put eclipses into the ATLAS and ASAS-SN data of the quiet years 2018 to 2021. Depths of 13.5, 23.1 and 31.8% came back as 15.0, 24.8 and 33.5%. The times came back to 0.4 to 0.7 hours. So our depths may be about 2% of the light too high.
- **False clocks.** With 300 random clocks the 2026 data give at most 5.7%. The gain in the fit was at most 20, against 160 for the real clock.
- **Whole nights drawn again.** The depth stays above 20% in 95% of 160 tries.
- **Neighbour's light.** ASAS-SN sees the star together with a brighter one. We set its share at 16% from 2024 and 2025. With 12 to 24% the depth for 2026 stays at 23 to 27%.

## Tests that did not settle anything

- **ATLAS for January to June 2026 alone** gives only 14%, but with a shift of 4.8 hours for eclipse A. ASAS-SN gives 35% for the same months. There are few ATLAS nights.
- **TESS sector 77** lies between the finding's sectors, but the star fell off the detector.
- **The year 2016.** ATLAS has only one night in an eclipse. We could not test it better than the finding did.

## Limits

- The ATLAS readings are the finding's own cleaned table. We did not fetch them again.
- We used two equal stars and the finding's sum of sizes. The fits are not perfect (ATLAS 2026: misfit 93 for 43 groups of readings, against 198 without eclipses), because the eclipses also move from turn to turn.
- The two halves of 2026 are weak on their own.
- The even turning of the orbit is the finding's assumption. A close third star adds wobbles to it.
- One web search found no earlier report on this star.

## Next steps

- **Watch for the eclipses now, and start late.** For eclipse B we expect the middle near 2027 January 8, 04:00 and January 17, 21:00 UTC, about 1.6 hours after the finding's times. Observe for at least 6 hours on each side.
- One full eclipse in 2027 would settle the depth and remove most of the spread in the forecast.
