---
parent: hd-39979-companion-mass-gaia-dr4
id: pulse-timing-to-2025-settles-the-eccentricity
title: "HD 39979: pulse timing up to 2025 agrees with Gaia, and the orbit is more stretched than published"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "New pulse timing with TESS data up to 2025 gives an eccentricity of 0.53 (0.47 to 0.61), as Gaia positions do. The published 0.42 comes from the first four years, where the true error is about 0.15. A joint orbit gives 0.55 and a companion of 0.35 to 0.46 Suns."
reproduce:
  command: cd findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/chart.csv
      label: The numbers in the chart
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/getlc.py
      label: "TESS light curves"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/tap.py
      label: "Gaia archive query"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/load.py
      label: "Cleans the light curves"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/modes.py
      label: "Pulsations and their delays"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/modes.txt
      label: "Output"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/orbit.py
      label: "Cleans the Gaia positions"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/joint.py
      label: "Orbit from delays, positions and both"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/joint.txt
      label: "Output"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/clean.py
      label: "Neighbour, halves, held shapes"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/clean.txt
      label: "Output"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/mass.py
      label: "Companion mass and light"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/mass.txt
      label: "Output"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/shuffle.py
      label: "Blind search, shuffles, chart data"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/shuffle.txt
      label: "Output"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/direct.py
      label: "Orbit fitted straight to the light curve"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/dfit.txt
      label: "Output, fit"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/dboot.txt
      label: "Output, redrawn sectors"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/dearly.txt
      label: "Output, first four years"
    - path: findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/dplant.txt
      label: "Output, parts and planted orbits"
  data_inputs: "TESS light curves of 35 sectors, 2018 to 2025 (MAST: SPOC, TESS-SPOC, QLP); Gaia DR4 positions (ESA); published orbit from arXiv:2410.19729"
evidence:
  - label: "Eccentricity, pulse timing with data up to 2025"
    value: "0.53 (0.47 to 0.61)"
  - label: "Eccentricity, same method, first four years only"
    value: "0.44 (0.22 to 0.53); best fit 0.42"
  - label: "Eccentricity, timing and positions together"
    value: "0.550 +- 0.016"
  - label: "Tilt of the orbit"
    value: "125.4 +- 1.2 degrees"
  - label: "Companion mass"
    value: "0.39 (0.35 to 0.42) or 0.42 (0.38 to 0.46) Suns, for a star of 1.58 or 1.79"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/hd-39979-companion-mass-gaia-dr4/code/pulse-timing-to-2025-settles-the-eccentricity/chart.csv", "x": "x", "y": ["s2"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Turn of the 398.3-day orbit, from closest approach"
    y_label: "Delay of the pulsations (seconds)"
    series:
      - label: "Measured, half a sector each"
        style: points
        points:
          [[0.117, 92], [0.153, 80.2], [0.264, 64], [0.292, 52.7], [0.328, 41.8], [0.365, 47.6], [0.399, 34.3], [0.433, 4.8],
           [0.472, 5.8], [0.501, 3.8], [0.533, -18.6], [0.566, -35.2], [0.598, -49.7], [0.636, -57.7], [0.665, -77.6], [0.698, -96.7],
           [0.733, -107.5], [0.768, -99.3], [0.804, -102.3], [0.84, -111.7], [0.948, -54.7], [0.981, -29.5], [0.901, -79], [0.933, -59.5],
           [0.962, -26.3], [0.996, -3], [0.1, 68.9], [0.136, 64.2], [0.173, 88.3], [0.208, 61.8], [0.317, 62.1], [0.351, 36.6],
           [0.385, 24.3], [0.418, 13.9], [0.451, -1.1], [0.488, -7.2], [0.517, -22.5], [0.55, -34.4], [0.583, -30.2], [0.617, -58],
           [0.649, -67.3], [0.683, -59], [0.72, -74.1], [0.756, -84.7], [0.229, 59.2], [0.261, 69.4], [0.294, 46.3], [0.327, 22.2],
           [0.358, 20.4], [0.391, 14.6], [0.426, 4.5], [0.46, -8], [0.489, -13.9], [0.524, -11.5], [0.634, -59.5], [0.67, -50.9],
           [0.777, -98.1], [0.81, -81], [0.991, 3.5], [0.025, 38.1], [0.06, 63.1], [0.093, 89], [0.127, 90.2], [0.163, 85.1],
           [0.471, 2.5], [0.504, -21.1], [0.602, -49.1], [0.635, -60.7], [0.688, -73.3], [0.756, -108.3]]
      - label: "Joint orbit, timing and positions"
        style: line
        points:
          [[0, 4.6], [0.008, 14.7], [0.017, 24.4], [0.025, 33.5], [0.033, 41.7], [0.05, 55.5], [0.058, 61.1], [0.067, 65.9],
           [0.075, 70], [0.083, 73.3], [0.092, 76.1], [0.1, 78.3], [0.108, 80.1], [0.117, 81.4], [0.125, 82.3], [0.133, 82.9],
           [0.142, 83.1], [0.15, 83.1], [0.158, 82.8], [0.167, 82.3], [0.175, 81.5], [0.183, 80.6], [0.192, 79.5], [0.2, 78.2],
           [0.217, 75.1], [0.242, 69.7], [0.267, 63.3], [0.283, 58.6], [0.292, 56.1], [0.308, 51.1], [0.317, 48.5], [0.333, 43.1],
           [0.342, 40.3], [0.358, 34.7], [0.367, 31.9], [0.383, 26.1], [0.392, 23.2], [0.408, 17.3], [0.417, 14.3], [0.433, 8.3],
           [0.442, 5.3], [0.458, -0.7], [0.467, -3.7], [0.483, -9.7], [0.492, -12.7], [0.508, -18.7], [0.517, -21.6], [0.533, -27.5],
           [0.542, -30.4], [0.558, -36.1], [0.567, -39], [0.583, -44.5], [0.592, -47.3], [0.608, -52.6], [0.617, -55.2], [0.633, -60.3],
           [0.642, -62.8], [0.658, -67.5], [0.667, -69.8], [0.683, -74.2], [0.708, -80.1], [0.733, -85.3], [0.75, -88.2], [0.758, -89.5],
           [0.775, -91.7], [0.783, -92.5], [0.8, -93.8], [0.808, -94.1], [0.817, -94.3], [0.825, -94.3], [0.833, -94], [0.842, -93.4],
           [0.85, -92.7], [0.867, -90.2], [0.875, -88.4], [0.892, -83.8], [0.9, -80.8], [0.917, -73.2], [0.925, -68.6], [0.942, -57.3],
           [0.95, -50.5], [0.967, -34.6], [0.975, -25.6], [0.983, -15.9], [0.992, -5.7], [1, 4.6]]
---

## Findings

**The entry holds up, and its open question is answered. It found a more stretched orbit in Gaia's positions (eccentricity 0.54) than the 2025 pulse-timing paper (0.42), and asked for a joint fit. We timed the pulsations again with three more years of TESS data. The timing now agrees with Gaia. The published value was not wrong, but its error was too small.**

| | Entry or 2025 paper | This check |
|---|---|---|
| Eccentricity, positions | 0.54 (0.46 to 0.62) | 0.56 ± 0.02 |
| Eccentricity, pulse timing | 0.42 ± 0.02 | **0.53 (0.47 to 0.61)** |
| Eccentricity, both together | asked for | **0.550 ± 0.016** |
| Period | 398.6 and 399.6 days | 398.3 ± 0.3 days |
| Delay of the pulses | 98 ± 1 s | 106 ± 3 s |
| Tilt | 126.6 (121.9 to 132.1) degrees | 125.4 (122.0 to 129.1) degrees |
| Companion, star of 1.58 Suns | 0.36 (0.34 to 0.39) Suns | 0.39 (0.35 to 0.42) Suns |
| Companion, star of 1.79 Suns | 0.39 (0.36 to 0.42) Suns | 0.42 (0.38 to 0.46) Suns |

Ranges for tilt and mass are at 3 sigma. Other errors are at 1 sigma.

### Why the 2025 paper found 0.42

The paper used the first four years of TESS. We fitted an orbit straight to the light curve, with 14 steady pulsations. We did it once with the same four years and once with everything up to sector 97, in 2025.

| TESS data | Best eccentricity | Range from redrawn sectors (1 sigma) |
|---|---|---|
| First four years (sectors 1 to 39) | **0.42** | 0.22 to 0.53 |
| All 35 sectors | **0.52** | 0.47 to 0.61 |

So we get the published number back from the same years. But those years allow a wide range of shapes. The published error of 0.02 is about eight times too small. The likely reason is that the leftover light is not pure noise: it holds many weaker pulsations.

### Two independent measurements of one orbit

The pulsations show the motion towards and away from us. Gaia shows the motion across the sky. Fitted apart, they agree not only on the period and the shape. They also agree on the direction of the long axis, within 7 ± 5 degrees. Chance would rarely do that.

The sizes agree as well. The star's own orbit, from the delays, is 0.261 au. The orbit of the light, from Gaia, is also 0.261 au. The ratio is 1.00 ± 0.04. So the companion gives at most about 1.7% of the light. That fits a red dwarf or a white dwarf.

## Controls

- **Blind search.** With no period put in, the delays give 396.6 days, with a gain of 1,465 in chi-squared. In 180 sets with the half sectors in random order the best gain was 501.
- **Made-up light curves.** We planted orbits with an eccentricity of 0.20, 0.42 and 0.55, using the real leftover light of other sectors as noise. The fit returned 0.20, 0.42 and 0.55, each with a scatter of 0.05. So the method does not push the shape up or down.
- **The neighbour.** A star 1.2 arcseconds away could disturb Gaia's positions, as the entry warns. We left out scans where it is less than 0.3, 0.5 or 0.7 arcseconds away along the scan. The eccentricity stayed at 0.55 to 0.57.
- **Parts of the positions.** Odd and even visits give 0.54 and 0.58.
- **The published shape in the joint fit.** Holding 0.415 is worse by 70 in chi-squared. The delays alone object only mildly (5.0), the positions strongly (66).

## Tests that did not settle anything

- **The newest sectors alone** (61 to 97) cannot fix the period, so they give no useful shape by themselves.
- **Odd and even sectors** give 0.55 and 0.43. That is within the errors, but it shows that timing alone is still rough.
- **What the companion is.** Both a red dwarf and a white dwarf fit.

## Limits

- Timing alone is less exact than it may look. With light curves in 10-minute points the best value is 0.56, and with 20-minute points 0.52. The ranges above use 20-minute points.
- The period from the light-curve fit, 396.0 (394.6 to 396.8) days, is about two sigma shorter than Gaia's 398.8 ± 0.4.
- Six of the 20 strongest pulsations change too much to be good clocks. We chose the 14 steady ones by their scatter around a first orbit. The delay fit used all but one of them, with larger errors for the unsteady ones, and gave 0.54 ± 0.06.
- We used 64 of Gaia's visits after our own cuts; the entry used 88. The data are the same.
- The masses depend on the mass of the star, which is not well known. We added 0.053 mas to Gaia's parallax, a correction from our earlier work.

## Next steps

- The mass of the star now limits the mass of the companion. A fit of its spectrum and brightness would help most.
- Other stars in the 2025 paper may also have errors that are too small. Redrawing whole sectors is a quick way to check them.
