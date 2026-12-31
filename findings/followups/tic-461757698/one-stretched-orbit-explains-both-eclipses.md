---
parent: tic-461757698
id: one-stretched-orbit-explains-both-eclipses
title: "The 6-hour and 20-hour eclipses of TIC 461757698 fit one orbit with eccentricity 0.563"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "All eclipses fit one orbit with eccentricity 0.563, seen almost from the side. All five TESS eclipses are on time. With the Gaia distance the pair fits two normal stars of about 1.5 to 1.8 solar masses. Gaia spectra are too weak to weigh them."
reproduce:
  command: cd findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/tap.py
      label: "Asks the Gaia archive"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/lc.py
      label: "Light curves from raw images"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/lc.txt
      label: "Its output"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/s12.py
      label: "Long eclipse in sector 12"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/s12.txt
      label: "Its output"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/phot.py
      label: "Fits all eclipses"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/phot.txt
      label: "Its output"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/pboot.py
      label: "Ranges"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/pboot.txt
      label: "Its output"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/var.py
      label: "Parts left out, single times, next eclipses"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/var.txt
      label: "Its output"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/mass.py
      label: "Mass from light and distance"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/mass.txt
      label: "Its output"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/tess.py
      label: "Clock"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/lines.py
      label: "Reads the spectra, orbit shape"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/sb.py
      label: "Stacked spectra"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/sb.txt
      label: "Its output"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/rv.py
      label: "Fits two moving stars to the spectra"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/rv.txt
      label: "Its output"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/rvboot.txt
      label: "Ranges of the speeds"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/rvctl.txt
      label: "Shuffled dates and made-up spectra"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/fixk.py
      label: "Fixed speeds"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/fixk.txt
      label: "Its output"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/plot.py
      label: "Plot data"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/p_short.csv
      label: "Plot: short eclipse"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/p_long.csv
      label: "Plot: long eclipse"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/p_ms.csv
      label: "Plot: model, short"
    - path: findings/followups/tic-461757698/code/one-stretched-orbit-explains-both-eclipses/p_ml.csv
      label: "Plot: model, long"
  data_inputs: "TESS cutouts (MAST), Gaia DR4 epoch photometry and RVS spectra (ESA), ASAS-SN table of the entry, 2MASS"
plot:
  mode: scatter
  x_label: "Hours from the middle of the eclipse"
  y_label: "Change of light (%)"
  series:
    - label: "Short eclipse"
      color: "#2563EB"
      style: points
      points:
        - [-7.9, 0.16]
        - [-7.83, -0.05]
        - [-7.5, 0.19]
        - [-7.4, -0.03]
        - [-7.33, 0.19]
        - [-7.0, 0.17]
        - [-6.9, -0.02]
        - [-6.83, -0.23]
        - [-6.5, 0.07]
        - [-6.4, -0.22]
        - [-6.33, -0.2]
        - [-6.0, -0.0]
        - [-5.9, -0.25]
        - [-5.83, -0.05]
        - [-5.5, 0.04]
        - [-5.4, -0.25]
        - [-5.33, -0.57]
        - [-5.0, -0.1]
        - [-4.9, 0.01]
        - [-4.83, -0.07]
        - [-4.5, -0.17]
        - [-4.4, 0.09]
        - [-4.33, 0.38]
        - [-4.0, -0.03]
        - [-3.9, 0.42]
        - [-3.83, -0.12]
        - [-3.5, -0.31]
        - [-3.4, 0.18]
        - [-3.33, -0.79]
        - [-3.0, -2.66]
        - [-2.9, -3.44]
        - [-2.83, -4.58]
        - [-2.5, -7.47]
        - [-2.4, -9.06]
        - [-2.33, -9.78]
        - [-2.0, -14.1]
        - [-1.9, -15.55]
        - [-1.83, -17.14]
        - [-1.5, -21.78]
        - [-1.4, -23.25]
        - [-1.33, -24.69]
        - [-1.0, -29.68]
        - [-0.9, -31.45]
        - [-0.83, -32.42]
        - [-0.5, -37.42]
        - [-0.4, -38.82]
        - [-0.33, -39.91]
        - [-0.0, -42.12]
        - [0.1, -41.88]
        - [0.17, -41.56]
        - [0.5, -37.41]
        - [0.6, -35.76]
        - [0.67, -34.68]
        - [1.0, -29.86]
        - [1.1, -27.82]
        - [1.17, -27.02]
        - [1.5, -21.99]
        - [1.6, -20.63]
        - [1.67, -19.11]
        - [2.0, -14.14]
        - [2.1, -13.13]
        - [2.17, -12.0]
        - [2.41, -8.46]
        - [2.6, -6.56]
        - [2.67, -6.06]
        - [3.1, -1.76]
        - [3.17, -1.79]
        - [3.5, -0.35]
        - [3.6, -0.11]
        - [3.67, 0.24]
        - [4.0, 0.3]
        - [4.1, 0.62]
        - [4.17, -0.13]
        - [4.5, 0.3]
        - [4.6, 0.11]
        - [4.67, -0.09]
        - [5.0, 0.14]
        - [5.1, -0.18]
        - [5.17, -0.14]
        - [5.5, 0.05]
        - [5.6, 0.59]
        - [5.67, -0.07]
        - [6.0, -0.18]
        - [6.1, -0.39]
        - [6.17, 0.3]
        - [6.5, -0.05]
        - [6.6, -0.45]
        - [6.67, -0.05]
        - [7.0, -0.23]
        - [7.1, -0.32]
        - [7.17, -0.09]
        - [7.5, 0.17]
        - [7.6, -0.99]
        - [7.67, 0.17]
        - [8.0, 0.02]
    - label: "Long eclipse"
      color: "#D97706"
      style: points
      points:
        - [-8.76, -6.66]
        - [-8.26, -8.21]
        - [-7.76, -10.39]
        - [-6.26, -16.18]
        - [-5.76, -18.1]
        - [-5.26, -19.65]
        - [-4.76, -22.29]
        - [-3.76, -26.76]
        - [-3.26, -28.53]
        - [-2.76, -30.12]
        - [-2.26, -31.92]
        - [-0.76, -35.98]
        - [-0.26, -36.1]
        - [0.24, -36.3]
        - [0.74, -35.58]
        - [1.24, -34.86]
        - [2.74, -30.04]
        - [3.24, -28.11]
        - [3.74, -26.26]
        - [4.24, -24.35]
        - [4.74, -21.99]
        - [4.83, -22.33]
        - [5.24, -20.37]
        - [5.33, -19.98]
        - [5.74, -17.97]
        - [5.83, -17.63]
        - [6.24, -15.31]
        - [6.33, -15.74]
        - [6.74, -14.47]
        - [6.83, -13.83]
        - [7.24, -12.8]
        - [7.33, -12.1]
        - [7.74, -10.63]
        - [7.83, -9.64]
        - [8.24, -9.17]
        - [8.33, -7.19]
        - [8.74, -6.8]
        - [8.83, -6.19]
        - [9.24, -5.7]
        - [9.33, -4.41]
        - [9.74, -4.47]
        - [9.83, -2.91]
        - [10.24, -3.06]
        - [10.33, -2.05]
        - [10.74, -2.09]
        - [10.83, -0.9]
        - [11.24, -1.34]
        - [11.33, -0.45]
        - [11.74, -1.04]
        - [11.83, -0.51]
        - [12.24, -1.04]
        - [12.33, 0.19]
        - [12.83, -0.16]
        - [13.33, 0.04]
        - [13.83, -0.12]
        - [14.33, 0.22]
        - [14.83, 0.05]
        - [15.33, -0.15]
        - [15.83, 0.15]
    - label: "Model, short"
      color: "#2563EB"
      style: line
      points:
        - [-7.5, -0.0]
        - [-7.0, -0.0]
        - [-6.5, -0.0]
        - [-6.0, -0.0]
        - [-5.5, -0.0]
        - [-5.0, -0.0]
        - [-4.5, -0.0]
        - [-4.0, -0.0]
        - [-3.5, -0.03]
        - [-3.0, -2.65]
        - [-2.5, -7.67]
        - [-2.0, -14.27]
        - [-1.5, -21.87]
        - [-1.0, -29.88]
        - [-0.5, -37.48]
        - [0.0, -41.87]
        - [0.5, -37.48]
        - [1.0, -29.89]
        - [1.5, -21.88]
        - [2.0, -14.28]
        - [2.5, -7.67]
        - [3.0, -2.65]
        - [3.5, -0.03]
        - [4.0, -0.0]
        - [4.5, -0.0]
        - [5.0, -0.0]
        - [5.5, -0.0]
        - [6.0, -0.0]
        - [6.5, -0.0]
        - [7.0, -0.0]
        - [7.5, -0.0]
    - label: "Model, long"
      color: "#D97706"
      style: line
      points:
        - [-14.0, -0.0]
        - [-13.5, -0.0]
        - [-13.0, -0.0]
        - [-12.5, -0.0]
        - [-12.0, -0.0]
        - [-11.5, -0.13]
        - [-11.0, -0.71]
        - [-10.5, -1.6]
        - [-10.0, -2.72]
        - [-9.5, -4.05]
        - [-9.0, -5.57]
        - [-8.5, -7.24]
        - [-8.0, -9.04]
        - [-7.5, -10.96]
        - [-7.0, -12.97]
        - [-6.5, -15.05]
        - [-6.0, -17.18]
        - [-5.5, -19.34]
        - [-5.0, -21.5]
        - [-4.5, -23.64]
        - [-4.0, -25.72]
        - [-3.5, -27.71]
        - [-3.0, -29.58]
        - [-2.5, -31.29]
        - [-2.0, -32.78]
        - [-1.5, -34.01]
        - [-1.0, -34.94]
        - [-0.5, -35.51]
        - [0.0, -35.71]
        - [0.5, -35.51]
        - [1.0, -34.94]
        - [1.5, -34.01]
        - [2.0, -32.78]
        - [2.5, -31.29]
        - [3.0, -29.59]
        - [3.5, -27.72]
        - [4.0, -25.72]
        - [4.5, -23.64]
        - [5.0, -21.51]
        - [5.5, -19.35]
        - [6.0, -17.19]
        - [6.5, -15.06]
        - [7.0, -12.97]
        - [7.5, -10.96]
        - [8.0, -9.05]
        - [8.5, -7.24]
        - [9.0, -5.57]
        - [9.5, -4.06]
        - [10.0, -2.72]
        - [10.5, -1.6]
        - [11.0, -0.71]
        - [11.5, -0.13]
        - [12.0, -0.0]
        - [12.5, -0.0]
        - [13.0, -0.0]
        - [13.5, -0.0]
        - [14.0, -0.0]
evidence:
  - label: "Eccentricity"
    value: "0.563 (0.558 to 0.569)"
  - label: "Best orbit of another kind"
    value: "misfit 4542 against 1748"
  - label: "Times of the short eclipses"
    value: "within 0.3 minutes, 2021 to 2025"
  - label: "Masses, if normal dwarfs"
    value: "about 1.5 to 1.8 Suns each"
  - label: "Speeds from Gaia spectra"
    value: "not measured; 1 of 36 shuffled orders is as good"
---

## Findings

**The two eclipses of this star fit one clear orbit: a strong ellipse with eccentricity 0.563, seen almost exactly from the side. The entry said that the different lengths alone cannot give the eccentricity. With the shape, depth and timing of all eclipses together, it can be measured. Gaia's distance then suggests two similar stars of about 1.5 to 1.8 Suns each.**

### The orbit

We made new light curves from the raw TESS images of all five sectors. We fitted them together with Gaia DR4 and the entry's ASAS-SN table, using two round stars.

| Quantity | Value | 95% range |
|---|---|---|
| Eccentricity | 0.563 | 0.558 to 0.569 |
| Direction of the ellipse (star 1) | 100.8° | 100.6 to 100.9 |
| Tilt | 89.4° | 89.3 to 89.4 |
| Radius of star 1 / distance between the stars | 0.0269 | 0.0261 to 0.0281 |
| Radius of star 2 / distance between the stars | 0.0260 | 0.0254 to 0.0267 |
| Period | 33.05279 days | 33.05276 to 33.05281 |

Star 1 is the one hidden in the short eclipse. The best misfit is 1748. The best orbit of any other kind has 4542. The ranges come from 63 fits with redrawn data.

The picture is simple. In the short eclipse the stars are near their closest point and move fast. In the long eclipse they are near their farthest point and move slowly. From first to last touch, the model gives 6.9 and 23.1 hours. The entry's 6.0 and 20.2 hours come from a simpler shape that leaves out the faint edges, so there is no conflict.

### Does the result hold?

| Test | Eccentricity | Sum of the two radii |
|---|---|---|
| Everything | 0.563 | 0.0526 |
| Without ASAS-SN | 0.562 | 0.0526 |
| Without Gaia | 0.563 | 0.0526 |
| Without the long eclipse in sector 12 | 0.560 | 0.0524 |
| Without the long eclipse in sector 103 | 0.565 | 0.0528 |
| Without both (long eclipse only from ASAS-SN and Gaia) | 0.547 | 0.0514 |
| Without the short eclipse in sector 102 | 0.564 | 0.0527 |
| Star edges less dark, or darker | 0.562, 0.564 | 0.0521, 0.0532 |

All five TESS eclipses are on time. The three short ones agree within 0.3 minutes. The long ones are 1.4 ± 1.8 minutes late (2019) and 0.9 ± 1.5 minutes early (2025). So there is no sign that the ellipse turns or that a third star pulls on the pair.

### How heavy are the stars?

The eclipses give sizes only in units of the orbit. A heavier pair has a wider orbit, larger stars and more light. We compared this light with Gaia's distance (about 1475 parsecs) and five brightness and colour values from Gaia and 2MASS.

| | Total mass (Suns) | Temperature of star 1 | Dust (A_V) | Misfit |
|---|---|---|---|---|
| Any mass allowed | 3.7 (3.1 to 4.3) | 6300 (5800 to 7000) | 0.6 | 4.2 |
| Both must be normal dwarfs | 3.3 | 7100 (6800 to 7400) | 1.1 | 6.1 |

Both versions fit about equally well. In the second one the stars have about 1.5 to 1.8 Suns each and radii of 1.73 and 1.68 Suns. A normal star of this temperature has 1.70, so it all fits together. We prefer this version, but slightly older and cooler stars are also possible.

### Gaia's spectra are too weak

Gaia DR4 has 17 spectra of this star, with a signal of only about 3 times the noise per point. We searched them for two stars that move in opposite directions.

- Moving stars fit better than stars at rest (10270.7 against 10284.4). The best speeds are near 75 to 80 km/s for each star.
- The normal-dwarf version needs a sum of about 120 km/s, or about 60 for each. This is a little worse than the best fit, but still allowed.
- With shuffled dates, 1 of 36 orders does as well as the real one at 60 km/s.
- Redrawn data give anything from 52 to 118 km/s for star 1 and 33 to 113 for star 2.

This is a hint of motion, not a measurement. We do not use it for the masses.

## Limits

- The masses depend on Gaia's distance, on a table of normal stars and on a standard dust law. They are not a direct weighing.
- Star 2 looks brighter per area than star 1: 1.21 times in TESS and 1.40 in Gaia. So it is probably a little hotter. But Gaia has only two points inside an eclipse, both in the long one, so its value is weak.
- Each sector may have its own brightness scale in our fit. Sector 103 needs 9% less light than the average, more than we expected (3%). It has only the end of a long eclipse.
- The start of the long eclipse in sector 12 is missing, and in sector 103 all but the last third. The sky was bright there. In sector 12 we took the sky off in three ways, which agree within about 10 of 330 electrons per second.
- Our first try at sector 12 failed: it used the same sky model as the other sectors and gave nonsense. We saw this before the fit and changed the method.

## Next steps

- Sharp spectra at a few dates would weigh the stars directly. The lines should be farthest apart, about 130 km/s, 2.4 days after each short eclipse.
- The next eclipses are on 11 January 2027 at 08:34 (long), 30 January at 13:02 (short) and 13 February at 09:50 (long). These are the middle times in the sun's frame.
