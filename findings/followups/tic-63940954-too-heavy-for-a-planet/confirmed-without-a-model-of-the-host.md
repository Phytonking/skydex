---
parent: tic-63940954-too-heavy-for-a-planet
id: confirmed-without-a-model-of-the-host
title: "TIC 63940954: confirmed as too heavy for a planet, without a model of the host star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "Confirmed: not a planet. Own speeds from the same ESO spectra give the same swing, a third star finds no support, and weighing without a model of the host gives 0.085 (0.077 to 0.092) suns. Star or brown dwarf stays a little more open than stated."
reproduce:
  command: cd findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/eso.txt
      label: "The 14 ESO spectra"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/eso_velocities.csv
      label: "Speeds of the finding, for comparison"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/tm.csv
      label: "2MASS brightness"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/sunclock.py
      label: "Barycentric clock"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/rv.py
      label: "Orbit tools"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/spec.py
      label: "Speeds and line shapes"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/spec.txt
      label: "Output"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/orbit.py
      label: "Orbit from ESO and Gaia"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/orbit.txt
      label: "Output"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/third.py
      label: "Search for a standing star"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/third.txt
      label: "Output"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/dips.py
      label: "Dips in TESS"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/dips.txt
      label: "Output"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/fit.py
      label: "Shape of the dips and weights"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/fit.txt
      label: "Output"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/missing.py
      label: "The dips left out"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/missing.txt
      label: "Output"
    - path: findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/chart.py
      label: "Chart data"
  data_inputs: "ESO archive: 13 FEROS and 1 HARPS spectra; TESS full-frame cutouts, sectors 4, 30, 97, 107, 108 (MAST); Gaia DR4 epoch radial velocities; 2MASS"
evidence:
  - label: "Swing of the star, own measurement"
    value: "6.86 +- 0.05 km/s (finding 6.85 +- 0.06)"
  - label: "Light of a standing third star"
    value: "below 1.5% for sun-like lines"
  - label: "Change of the line slant"
    value: "0.03 km/s, not tied to the speed"
  - label: "Companion, host weighed from density and size"
    value: "0.085 (0.077 to 0.092) suns"
  - label: "Companion, from gravity and size"
    value: "0.081 (0.073 to 0.088) suns"
  - label: "Chance for less than 0.080 suns"
    value: "5% with the finding's host, 26% without a model"
  - label: "Period"
    value: "15.478627 +- 0.000011 d (finding 15.478645 +- 0.000017)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-63940954-too-heavy-for-a-planet/code/confirmed-without-a-model-of-the-host/chart.csv", "x": "x", "y": ["s2", "s3"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Share of the 15.48-day orbit after the dip"
    y_label: "Speed of the star against the mean (km/s)"
    series:
      - label: "Gaia DR4"
        style: points
        points:
          [[0.0424, -4.65], [0.0537, 1], [0.0698, -4.4], [0.0776, -2.9], [0.086, 33.08], [0.0908, -0.94], [0.1022, -2.77], [0.1345, -4.26],
           [0.1393, -3.68], [0.1506, -2.98], [0.1518, -3.77], [0.1668, -6.54], [0.183, -1.86], [0.1991, -7.79], [0.2039, -1.82], [0.2153, -3.22],
           [0.2315, -1.84], [0.2476, -4.02], [0.2799, -5.61], [0.2887, -4.96], [0.389, -44.66], [0.4198, -3.59], [0.428, -3.75], [0.4441, -2.75],
           [0.4474, -8], [0.4555, -3.7], [0.4642, -7.01], [0.4765, -4.76], [0.4879, -4.33], [0.5088, 3.52], [0.525, -3.91], [0.5873, 0.66],
           [0.597, 3.66], [0.6868, 7.5], [0.7729, 7.87], [0.8627, 8.25], [0.8782, 0.63], [0.8816, 5.56]]
      - label: "ESO spectra, own measurement"
        style: points
        points:
          [[0.046, -0.46], [0.2416, -4.47], [0.266, -4.83], [0.2747, -5.09], [0.337, -5.67], [0.3977, -5.9], [0.3981, -5.87], [0.4011, -5.85],
           [0.4559, -5.34], [0.4994, -4.26], [0.5257, -3.07], [0.53, -2.99], [0.5873, 0.73], [0.7144, 7.74]]
      - label: "Orbit"
        style: line
        points:
          [[0, 0.95], [0.03, 0.12], [0.06, -0.66], [0.08, -1.16], [0.1, -1.64], [0.13, -2.33], [0.16, -2.98], [0.19, -3.58],
           [0.22, -4.14], [0.24, -4.48], [0.27, -4.94], [0.29, -5.21], [0.31, -5.45], [0.33, -5.64], [0.35, -5.79], [0.37, -5.88],
           [0.38, -5.91], [0.39, -5.91], [0.4, -5.9], [0.41, -5.86], [0.42, -5.8], [0.43, -5.72], [0.44, -5.61], [0.45, -5.46],
           [0.46, -5.29], [0.47, -5.08], [0.48, -4.83], [0.49, -4.54], [0.5, -4.21], [0.51, -3.83], [0.52, -3.4], [0.53, -2.92],
           [0.54, -2.39], [0.55, -1.81], [0.56, -1.18], [0.57, -0.51], [0.58, 0.2], [0.59, 0.93], [0.62, 3.2], [0.63, 3.93],
           [0.64, 4.62], [0.65, 5.26], [0.66, 5.84], [0.67, 6.35], [0.68, 6.79], [0.69, 7.14], [0.7, 7.41], [0.71, 7.61],
           [0.72, 7.74], [0.73, 7.8], [0.74, 7.79], [0.75, 7.74], [0.76, 7.63], [0.77, 7.49], [0.78, 7.31], [0.79, 7.1],
           [0.8, 6.87], [0.81, 6.62], [0.82, 6.35], [0.84, 5.77], [0.86, 5.17], [0.93, 3], [0.97, 1.8], [1, 0.95]]
---

## Findings

**The finding holds. TIC 63940954 is not orbited by a planet. We measured the same spectra with our own method, added two newer TESS sectors, and weighed the companion without any model of the host star. It comes out at 0.085 suns again. The finding's main worry, a faint third star, finds no support in the spectra.**

**1. The speeds are right.** We made a line list from the star's own 14 spectra and corrected each FEROS night with the oxygen lines of the Earth's air.

| | This check | Finding |
|---|---|---|
| Swing of the star | 6.86 ± 0.05 km/s | 6.85 ± 0.06 km/s |
| Ovalness of the orbit | 0.277 | 0.280 ± 0.008 |
| Typical miss of a FEROS spectrum | 0.08 km/s | |
| Swing from Gaia alone | 7.2 ± 1.1 km/s | |

The correction for the air lines matters. Without it the miss doubles to 0.17 km/s.

**2. No sign of a third star.** A third star close to the line of sight would add lines that do not follow the orbit.

- **Its own lines.** We fitted a second set of lines that stands still. At the mean speed of the system (12 to 14 km/s) it gets -0.4 to +0.3% of the light. At other speeds it stays below 1.5%. Planted stars of 0.5 to 10% came back at the right size.
- **The shape of the lines.** A star blended in would bend the lines as they move. The slant of the lines changes by only 0.03 km/s from night to night and does not follow the speed (correlation 0.03). A planted star with 10% of the light would change it by 0.085 km/s.
- **Gaia's positions.** They fit a single star well (RUWE 1.04), and Gaia DR4 lists no second peak in its images.

**3. The weight without a model.** The finding takes 1.069 ± 0.055 suns for the host. We replaced this. The length of the dips and the orbit give the density of the host. Its color, brightness and distance give its size.

| | This check | Finding |
|---|---|---|
| Density of the host | 0.63 (0.54 to 0.69) of the Sun's | |
| Size of the host | 1.20 ± 0.03 suns | 1.153 |
| Weight of the host | 1.08 ± 0.16 suns | 1.069 ± 0.055 |
| Size of the companion | 0.110 ± 0.003 suns | 0.106 ± 0.004 |
| Log gravity of the companion | 5.27 (5.22 to 5.30) | 5.32 ± 0.04 |
| **Weight of the companion** | **0.085 (0.077 to 0.092) suns** | **0.085 ± 0.003** |

The gravity of the companion needs no weight of the host at all. With the size it gives a second value, 0.081 (0.073 to 0.088) suns, or 85 Jupiters. In no draw did it fall below 13 Jupiters, the usual limit for planets.

**4. The clock holds in new data.** Seven clean dips from 2018 to 2026 give 15.478627 ± 0.000011 days. The finding has 15.478645 ± 0.000017. Two of our dips are in sector 107, which is newer than the finding's data.

## Star or brown dwarf?

This stays open a little more than the finding says. With the finding's host we get a 5% chance for less than 0.080 suns, as it does (6%). Without a model of the host the chance is 26%, and 13% for less than 0.075 suns. So "most likely a tiny star" is fair. "Not a planet" is certain.

## Controls

- **Planted stars.** See point 2. We planted them in the real spectra at five speeds.
- **Eight separate chains** for the fit of the dips agree within 0.4 of the error.
- **A dip that seemed to be missing.** Sector 97 begins in the middle of a dip, with stray light that rises quickly. The dip is there, but it is not usable. We left it out, as well as the next one and one in sector 108, for the same reason.

## Limits

- The search for a third star uses lines like those of the host. A faint red dwarf has other lines and would be harder to see. But it would also change the result little.
- It works on the 13 FEROS spectra only. A third star that moves exactly like the host cannot be seen this way.
- The size of the host comes from one color relation. We assumed 2% error for it and a little dust.
- The dip in sector 4 fits worse than the others (misfit 2.4 per reading). Its images are 30 minutes long.
- We did not look for the second dip. For such a small, cool star it would be about 0.01% deep, too little for TESS here.
- One web search found no earlier report on this companion.

## Next steps

- High-resolution images, as the finding says, for the last doubt about a third star.
- A better weight of the host, for example from a full analysis of the summed ESO spectrum. This would decide between star and brown dwarf.
