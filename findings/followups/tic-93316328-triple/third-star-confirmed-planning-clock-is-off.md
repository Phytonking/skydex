---
parent: tic-93316328-triple
id: third-star-confirmed-planning-clock-is-off
title: "V1355 Aql: twelve years of ground data confirm the 420-day third star, but the planning clock is already off"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "Ground surveys alone show the 420-day delay of the third star, with the size and angle the finding gives, and rule out 200 and 132 days. But the clock recommended for planning is already 4.7 minutes off in 2026. The slow drift is not a steady one."
reproduce:
  command: cd findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/tap.py
      label: "Gaia archive query"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/seas.py
      label: "Clock of the eclipses, season by season"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/seas.txt
      label: "Output"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/cmp.py
      label: "Against the curves of the finding"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/cmp.txt
      label: "Output"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/old.py
      label: "ASAS-3 and the Harvard plates"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/old.txt
      label: "Output"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/wave.py
      label: "Search for the outer period"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/wave.txt
      label: "Output"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/orbit.py
      label: "Size and angle of the delay"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/orbit.txt
      label: "Output"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/null.py
      label: "Invented data"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/null.txt
      label: "Output"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/ahead.py
      label: "Forecast and look-back test"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/ahead.txt
      label: "Output"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/long.py
      label: "The clock since 1890"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/long.txt
      label: "Output"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/extra.py
      label: "Cameras, and the steady drift carried back"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/extra.txt
      label: "Output"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/ctl.py
      label: "Eight comparison stars"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/ctl.txt
      label: "Output"
    - path: findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/chart.py
      label: "Chart data"
  data_inputs: "ASAS-SN Sky Patrol V3; ZTF (IRSA); ASAS-3; Harvard plates (DASCH DR7); Gaia DR4 epoch photometry and DR3 eclipsing binaries; tables of the finding (TESS eclipse times, old minima)"
evidence:
  - label: "Outer period from ground eclipses alone"
    value: "419.9 +- 3.9 d, finding 422.2 d"
  - label: "Size and angle of the delay, ground alone"
    value: "103 +- 12 s and 301 +- 28 deg, finding 118.9 s and 299 deg"
  - label: "Gain of a wave in the fit"
    value: "67, best of 160 sets without a wave 24"
  - label: "200-day and 132-day periods"
    value: "worse than 420 d by 43 and 60 in chi2"
  - label: "ASAS-SN in 2026 against the clock recommended for planning"
    value: "4.7 +- 0.4 min late"
  - label: "ASAS-SN in 2026 against the best draw"
    value: "1.8 +- 0.4 min early"
  - label: "Harvard plates around 1984 against a steady drift"
    value: "28 +- 4 min late, 89 min expected"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-93316328-triple/code/third-star-confirmed-planning-clock-is-off/chart.csv", "x": "x", "y": ["s3", "s4"], "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Eclipses late against the finding's linear clock (minutes)"
    series:
      - label: "ASAS-SN, each half season"
        style: points
        points:
          [[2018.49, 1.39], [2018.755, -0.48], [2019.361, 1.74], [2019.684, 0.07], [2020.374, 0.16], [2020.69, 1.94], [2021.344, -1.56], [2021.672, 0.87],
           [2022.313, -1.52], [2022.637, 1.16], [2022.868, 3.71], [2023.357, 1.08], [2023.666, 0.02], [2024.36, 3.02], [2024.625, 0.52], [2025.335, 5.01],
           [2025.613, 6.36], [2026.32, 7.99], [2026.633, 8]]
      - label: "TESS, sector means"
        style: points
        points:
          [[2019.583, 1.03], [2021.524, -0.43], [2022.559, -1.02], [2024.578, 1.09]]
      - label: "Best draw of the finding"
        style: line
        points:
          [[2019.55, 1.27], [2019.601, 1], [2019.651, 0.67], [2019.702, 0.27], [2019.753, -0.18], [2019.804, -0.68], [2019.956, -2.27], [2020.007, -2.71],
           [2020.058, -2.96], [2020.109, -2.91], [2020.16, -2.53], [2020.211, -1.95], [2020.261, -1.32], [2020.312, -0.75], [2020.363, -0.26], [2020.414, 0.12],
           [2020.465, 0.39], [2020.516, 0.55], [2020.566, 0.62], [2020.617, 0.6], [2020.668, 0.5], [2020.719, 0.32], [2020.77, 0.07], [2020.821, -0.25],
           [2020.871, -0.63], [2020.922, -1.05], [2020.973, -1.52], [2021.075, -2.51], [2021.126, -2.97], [2021.176, -3.31], [2021.227, -3.42], [2021.278, -3.2],
           [2021.329, -2.68], [2021.431, -1.37], [2021.482, -0.78], [2021.532, -0.29], [2021.583, 0.09], [2021.634, 0.36], [2021.685, 0.53], [2021.736, 0.61],
           [2021.787, 0.6], [2021.837, 0.51], [2021.888, 0.34], [2021.939, 0.1], [2021.99, -0.2], [2022.041, -0.55], [2022.092, -0.95], [2022.244, -2.3],
           [2022.295, -2.68], [2022.346, -2.9], [2022.397, -2.86], [2022.447, -2.46], [2022.498, -1.83], [2022.549, -1.12], [2022.6, -0.44], [2022.651, 0.15],
           [2022.702, 0.64], [2022.752, 1.02], [2022.803, 1.29], [2022.854, 1.47], [2022.905, 1.55], [2022.956, 1.55], [2023.007, 1.48], [2023.057, 1.32],
           [2023.108, 1.1], [2023.159, 0.83], [2023.21, 0.49], [2023.261, 0.11], [2023.312, -0.29], [2023.362, -0.71], [2023.413, -1.09], [2023.464, -1.39],
           [2023.515, -1.48], [2023.566, -1.26], [2023.617, -0.72], [2023.668, 0], [2023.718, 0.75], [2023.769, 1.44], [2023.82, 2.04], [2023.871, 2.53],
           [2023.922, 2.91], [2023.973, 3.19], [2024.023, 3.37], [2024.074, 3.47], [2024.125, 3.48], [2024.176, 3.41], [2024.227, 3.27], [2024.278, 3.07],
           [2024.328, 2.81], [2024.379, 2.5], [2024.43, 2.16], [2024.481, 1.78], [2024.532, 1.42], [2024.583, 1.1], [2024.633, 0.91], [2024.684, 0.96],
           [2024.735, 1.36], [2024.786, 2.03], [2024.837, 2.82], [2024.888, 3.59], [2024.938, 4.29], [2024.989, 4.89], [2025.04, 5.38], [2025.091, 5.76],
           [2025.142, 6.05], [2025.193, 6.24], [2025.243, 6.34], [2025.294, 6.36], [2025.345, 6.31], [2025.396, 6.19], [2025.447, 6.01], [2025.498, 5.77],
           [2025.549, 5.49], [2025.701, 4.52], [2025.752, 4.28], [2025.803, 4.21], [2025.854, 4.43], [2025.904, 4.99], [2025.955, 5.77], [2026.006, 6.6],
           [2026.057, 7.4], [2026.108, 8.1], [2026.159, 8.7], [2026.209, 9.19], [2026.26, 9.58], [2026.311, 9.87], [2026.362, 10.06], [2026.413, 10.18],
           [2026.464, 10.21], [2026.514, 10.18], [2026.565, 10.08], [2026.616, 9.91], [2026.667, 9.7], [2026.718, 9.44], [2026.769, 9.16], [2026.819, 8.87],
           [2026.87, 8.62], [2026.921, 8.47], [2026.972, 8.53], [2027.023, 8.93], [2027.074, 9.63]]
      - label: "Clock recommended for planning"
        style: line
        points:
          [[2019.55, 1.46], [2019.601, 1.24], [2019.651, 0.96], [2019.702, 0.61], [2019.753, 0.21], [2019.804, -0.24], [2019.855, -0.71], [2019.906, -1.19],
           [2019.956, -1.65], [2020.007, -2.02], [2020.058, -2.22], [2020.109, -2.15], [2020.16, -1.78], [2020.211, -1.19], [2020.261, -0.54], [2020.312, 0.07],
           [2020.363, 0.6], [2020.414, 1.01], [2020.465, 1.32], [2020.516, 1.52], [2020.566, 1.62], [2020.617, 1.63], [2020.668, 1.55], [2020.719, 1.39],
           [2020.77, 1.16], [2020.821, 0.86], [2020.871, 0.5], [2020.922, 0.09], [2020.973, -0.36], [2021.075, -1.3], [2021.126, -1.73], [2021.176, -2.05],
           [2021.227, -2.17], [2021.278, -2], [2021.329, -1.54], [2021.38, -0.91], [2021.431, -0.25], [2021.482, 0.34], [2021.532, 0.84], [2021.583, 1.23],
           [2021.634, 1.51], [2021.685, 1.69], [2021.736, 1.76], [2021.787, 1.75], [2021.837, 1.65], [2021.888, 1.48], [2021.939, 1.23], [2021.99, 0.92],
           [2022.041, 0.56], [2022.092, 0.14], [2022.142, -0.31], [2022.193, -0.78], [2022.244, -1.23], [2022.295, -1.63], [2022.346, -1.89], [2022.397, -1.92],
           [2022.447, -1.65], [2022.498, -1.11], [2022.549, -0.45], [2022.6, 0.2], [2022.651, 0.77], [2022.702, 1.25], [2022.752, 1.61], [2022.803, 1.86],
           [2022.854, 2.02], [2022.905, 2.07], [2022.956, 2.04], [2023.007, 1.93], [2023.057, 1.74], [2023.108, 1.48], [2023.159, 1.16], [2023.21, 0.78],
           [2023.261, 0.36], [2023.312, -0.09], [2023.362, -0.55], [2023.413, -0.98], [2023.464, -1.34], [2023.515, -1.54], [2023.566, -1.47], [2023.617, -1.1],
           [2023.668, -0.5], [2023.718, 0.17], [2023.769, 0.81], [2023.82, 1.36], [2023.871, 1.81], [2023.922, 2.15], [2023.973, 2.38], [2024.023, 2.51],
           [2024.074, 2.54], [2024.125, 2.49], [2024.176, 2.36], [2024.227, 2.16], [2024.278, 1.89], [2024.328, 1.55], [2024.379, 1.17], [2024.43, 0.75],
           [2024.532, -0.15], [2024.583, -0.56], [2024.633, -0.87], [2024.684, -0.99], [2024.735, -0.82], [2024.786, -0.36], [2024.837, 0.29], [2024.888, 0.96],
           [2024.938, 1.59], [2024.989, 2.12], [2025.04, 2.54], [2025.091, 2.85], [2025.142, 3.05], [2025.193, 3.16], [2025.243, 3.18], [2025.294, 3.11],
           [2025.345, 2.96], [2025.396, 2.74], [2025.447, 2.46], [2025.498, 2.12], [2025.549, 1.73], [2025.65, 0.86], [2025.701, 0.43], [2025.752, 0.04],
           [2025.803, -0.21], [2025.854, -0.24], [2025.904, 0.03], [2025.955, 0.57], [2026.006, 1.25], [2026.057, 1.92], [2026.108, 2.53], [2026.159, 3.03],
           [2026.209, 3.43], [2026.26, 3.71], [2026.311, 3.89], [2026.362, 3.98], [2026.413, 3.98], [2026.464, 3.89], [2026.514, 3.73], [2026.565, 3.5],
           [2026.616, 3.2], [2026.667, 2.85], [2026.718, 2.46], [2026.769, 2.03], [2026.819, 1.59], [2026.87, 1.18], [2026.921, 0.83], [2026.972, 0.64],
           [2027.023, 0.7], [2027.074, 1.08]]
---

## Findings

**The third star is real, and its 422-day period no longer rests on Gaia alone. Ground surveys saw the eclipses of V1355 Aql for twelve years. Their times alone give 420 days, with the size and angle of delay that the finding predicts. The 200-day and 132-day periods are out. But the forecast column the finding recommends for planning is already 4.7 minutes off in 2026, and the slow drift behind it is not steady.**

The finding had four TESS sectors, with gaps of years between them. It listed three weak points: other outer periods fit the eclipses too, the drift term clashes with old minima, and one new eclipse time would help. Both eclipses are about 50% deep, so survey data can time them well. We used 8,011 ASAS-SN readings in g and 1,492 in V, plus ZTF and Gaia photometry. Each survey got one curve shape and a free time shift per half season.

**1. The outer period.** We searched 60 to 1,500 days, with a free smooth drift (fifth order) under the wave.

| Data | Best period | Misfit at best | near 200 d | near 132 d | no wave |
|---|---|---|---|---|---|
| Ground only, 199 stretches of 20 days | 419 d | 186.0 | 229.2 | 246.0 | 253.6 |
| TESS only, 39 points | 199 d | 6.3 | 6.3 | 7.7 | 308.4 |
| Both | 419 d | 224.6 | 278.9 | 309.7 | 316.0 |

TESS alone indeed cannot choose (near 422 d its misfit is 8.0), as the finding says. The ground data can. Drifts of order 3, 4 and 6 give the same answer.

**2. Size and angle.** Only the eccentricity was taken from the finding.

| | Ground only | Finding |
|---|---|---|
| Outer period | 419.9 ± 3.9 d | 422.2 d (median), 420.0 d (best draw) |
| Size of the delay | 103 ± 12 s | 118.9 s |
| Angle of the pair's orbit | 301 ± 28° | 299.1° |

So the angle fits without the finding's steady drift term. That removes the worry that the term was added to make it fit.

**3. The clock of 2025 and 2026.** The eclipses now run about 8 minutes behind the finding's linear clock.

| Curve of the finding | ASAS-SN in 2026 minus the curve | Misfit since August 2019 (109 points) |
|---|---|---|
| Linear | +7.7 ± 0.4 min | 577 |
| Quadratic | +2.7 min | 229 |
| Best draw (Mode 0) | −1.8 min | 156 |
| Refit with the old minima, recommended for planning | +4.7 min | 295 |

None is right, but the best draw comes closest. The recommended column is the worst after the linear clock.

**4. The drift since 1890.** We also timed the eclipses in ASAS-3 (2003 to 2009) and on 1,149 readings from Harvard plates (1890 to 1989). Times are against a steady period of 0.51579012 d.

| Years (middle) | Source | Late (+) or early (−), min |
|---|---|---|
| 1899 | plates | −42 ± 4 |
| 1927 | plates | −37 ± 4 |
| 1938 | plates | −29 ± 3 |
| 1948 | plates | −33 ± 4 |
| 1974 | plates | +8 ± 8 |
| 1984 | plates | +28 ± 4 |
| 2004 | ASAS-3 | +16 ± 3 |
| 2006 | ASAS-3 | +16 ± 3 |
| 2008 | ASAS-3 | +5 ± 2 |

Four more groups of plates (1911, 1932, 1942, 1951) lie between −47 and −31 minutes, with larger errors or an unclear count (`old.txt`).

From 1995 to 2026, with the finding's old minima included, a steady period change of 2.1 × 10⁻¹⁰ days per cycle fits well (misfit 37 for 52 points). That is close to the 1.7 × 10⁻¹⁰ of the finding's refit. But carried back it asks for +89 minutes in 1984 and +151 in 1974, where the plates show +28 and +8. So the period has gone up and down. It was longer than today between about 1950 and 1990 and shorter between 1995 and 2015. Since 2024 it looks longer again, though part of that is the 420-day wave. A steady term is a local patch, as the finding suspected, and it should not be used to forecast far ahead.

**5. Eclipses of 2027.** We carried the recent drift forward in five ways and added the wave.

| Date | Minutes after the finding's linear clock | Finding: recommended, best draw |
|---|---|---|
| 11 January 2027 | +6.4 to +8.1 | +0.8, +9.0 |
| 25 April | +9.9 to +12.3 | +4.0, +13.3 |
| 6 August | +11.0 to +14.2 | +4.9, +15.0 |

## Controls

- **Data without a wave.** We mixed the scatter between dates in 160 sets. The best wave anywhere gained 8 to 24 in misfit. The real one gains 67.
- **Planted waves.** With 422, 200.2 or 131.6 days planted at random angles, the search found the right period in 40 of 40 sets each.
- **Wrong dates.** The finding's own orbit, with nothing about it fitted, has a misfit of 203 for 199 ground points, against 258 with no wave. Moved by more than 60 days it is never better than 237.
- **Is it the survey's clock?** In 2026 all 14 ASAS-SN cameras with enough data show between +5.9 and +8.8 minutes. We timed eight other eclipsing pairs within 5 degrees the same way. Two stay within 0.8 minutes of a steady clock in 2026. The others are off by +1.3 to +4.9, −8.6 and −18 ± 7 minutes, in both directions. So there is no common error, but wandering by minutes is normal for such close pairs.
- **Zero point.** ASAS-SN g runs 0.4 minutes early against TESS in the joint fit. We corrected for it in sections 3 and 5. With a free zero point the four curves keep their order.
- **Look-back test.** We ran the five forecast recipes as if in late 2022, late 2023, late 2024 and early 2026. They missed the next year by up to 1.4, 3.0, 3.7 and 1.1 minutes. The best single recipe missed by at most 1.2, but we know that only afterwards. The wave was held fixed from all data, so the test flatters them a little.

## Tests that did not settle anything

- ZTF has only 91 useful readings in g and none in r. Gaia photometry has 76. Both agree but add little.
- SuperWASP and KELT have no data of this star in the NASA archive.
- VarAstro lists times of minima for this star, but its table needs a login. We did not use it.
- On several groups of plates the two eclipses cannot be told apart. We then took the count nearest to the neighbouring years.

## Limits

- The scatter of the ground stretches is larger than the formal errors. We added 1.6 minutes, chosen so that the 422-day model fits as well as it should. TESS points got 0.25 minutes in the joint orbit fit. Starspots are the likely cause.
- The plates have no points between about 1951 and 1970 that we could time well. We assumed no lost half cycle there.
- We did not fit masses. The third star's 0.34 suns still leans on the finding's assumed masses for the pair.
- We do not know why the period wanders. Magnetic cycles, gas flow or a fourth, distant body are all open. The eclipse times cannot tell.

## Next steps

- Plan with about +7 minutes in January 2027 and +11 to +14 in August, not with the recommended column.
- Refit the three stars with the ASAS-SN times included and a flexible drift in place of the steady term. That should also help the sampler, which had not converged.
- Time a few eclipses in mid-2027. The late peak of the wave then falls in season.
