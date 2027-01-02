---
parent: tic-333868181-triple
id: gaia-speeds-of-both-stars-confirm-the-triple
title: "Gaia speeds of both stars confirm the third star in NEV402, weigh all three and rule out the mirror orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "Gaia DR4 lists speeds of both stars on 19 visits, which the finding did not use. They fit its triple: the pair drifts as a third star requires. The mirror orbit is ruled out, and the three stars weigh about 0.69, 0.75 and 0.21 Suns."
reproduce:
  command: cd findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/spoc.txt
      label: "TESS file stamps"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/three.c
      label: "Three-body motion"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/nb.py
      label: "Model set-up"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/speeds.py
      label: "Loads the speeds of both stars, two-star orbit"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/ap.py
      label: "Loads the Gaia positions"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/sp.py
      label: "Loads the raw spectra"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/times.py
      label: "Eclipse times measured again"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/times.txt
      label: "Output"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/predict.py
      label: "The finding against the speeds"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/predict.txt
      label: "Output"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/joint.py
      label: "Fit of times, speeds and positions"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/joint.txt
      label: "Output"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/spec.py
      label: "Speeds from the raw spectra"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/spec.txt
      label: "Output"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/centre.py
      label: "Motion of the centre of the pair"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/centre.txt
      label: "Output"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/third.py
      label: "Search for the light of the third star"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/third.txt
      label: "Output"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/c_again.csv
      label: "Swings, spectra drawn again"
    - path: findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/c_joint.csv
      label: "Best joint solution"
  data_inputs: "Gaia DR4 epoch speeds, RVS spectra and epoch positions (ESA); TESS 2-minute light curves (SPOC); eclipse times and posterior draws attached to the finding"
evidence:
  - label: "Speeds the finding did not use"
    value: "19 visits with both stars, 14 of them clean"
  - label: "Best solutions of the finding against 28 speeds"
    value: "misfit 29"
  - label: "Masses without assumed values"
    value: "0.69 +- 0.02, 0.75 +- 0.02 and 0.213 +- 0.004 Suns"
  - label: "Drift of the pair, 2015 to 2018-19"
    value: "from -29.0 +- 0.9 to -35.6 +- 0.7 km/s"
  - label: "Lines of a third star, 1 = as strong as star A or B"
    value: "0.01 +- 0.05; the mirror orbit needs 0.69"
  - label: "e sin w from speeds alone"
    value: "0.149 +- 0.013"
  - label: "TESS eclipse times measured again"
    value: "34, scatter 5 to 7 s against the finding"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-333868181-triple/code/gaia-speeds-of-both-stars-confirm-the-triple/chart.csv", "x": "x", "y": ["s2"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Speed of the centre of the pair (km/s)"
    series:
      - label: "Gaia, both stars combined"
        style: points
        points:
          [[2015.265, -29.917], [2015.351, -28.995], [2015.54, -27.599], [2016.12, -30.639], [2016.483, -31.254], [2016.756, -30.761], [2017.077, -32.765], [2017.077, -32.201],
           [2017.79, -32.558], [2018.016, -34.378], [2018.192, -34.577], [2018.983, -35.258], [2018.983, -36.619], [2019.05, -36.9]]
      - label: "Predicted from the third star"
        style: line
        points:
          [[2014.634, -31.782], [2014.757, -31.566], [2015.044, -31.048], [2015.25, -30.685], [2015.332, -30.547], [2015.414, -30.416], [2015.455, -30.354], [2015.537, -30.239],
           [2015.578, -30.186], [2015.619, -30.138], [2015.661, -30.094], [2015.702, -30.055], [2015.743, -30.022], [2015.784, -29.994], [2015.825, -29.973], [2015.866, -29.959],
           [2015.907, -29.953], [2015.948, -29.954], [2015.989, -29.964], [2016.03, -29.982], [2016.071, -30.01], [2016.112, -30.047], [2016.153, -30.093], [2016.194, -30.148],
           [2016.235, -30.214], [2016.277, -30.288], [2016.318, -30.372], [2016.359, -30.464], [2016.4, -30.565], [2016.441, -30.673], [2016.482, -30.788], [2016.523, -30.91],
           [2016.605, -31.168], [2016.687, -31.442], [2016.851, -32.006], [2016.934, -32.284], [2017.016, -32.552], [2017.098, -32.807], [2017.18, -33.045], [2017.221, -33.158],
           [2017.262, -33.266], [2017.344, -33.468], [2017.385, -33.562], [2017.426, -33.651], [2017.467, -33.735], [2017.509, -33.815], [2017.591, -33.961], [2017.632, -34.028],
           [2017.714, -34.148], [2017.755, -34.202], [2017.837, -34.299], [2017.919, -34.382], [2018.001, -34.451], [2018.042, -34.481], [2018.125, -34.533], [2018.248, -34.59],
           [2018.33, -34.616], [2018.453, -34.638], [2018.576, -34.643], [2018.7, -34.631], [2018.782, -34.616], [2018.864, -34.595], [2018.987, -34.552], [2019.151, -34.478],
           [2019.274, -34.41], [2019.398, -34.332], [2019.521, -34.246], [2019.685, -34.117], [2019.849, -33.973], [2020.014, -33.816]]
---

## Findings

**The finding says it has no velocity check, because only one of Gaia's 20 speeds is valid. But Gaia DR4 has a second table for this star, with the speeds of both eclipsing stars on 19 other visits. They confirm the triple. The pair drifts as a third star requires, the masses can now be measured without assumed values, and the mirror orbit is ruled out.**

Gaia often swaps the two stars in that table, so we let each visit choose its own order. Of the 19 visits, 14 are clean. Two have overlapping lines and three are weak.

**1. The finding predicted these speeds**

We wrote our own three-body code and ran all 1,272 published solutions of the finding through it. It gives the same eclipse times as the finding's code (scatter 11.8 seconds). We then compared each solution with the 28 clean speeds, which the finding had never used. Only the speed of the whole system was free.

The best solutions have a misfit of 29 for 28 speeds, which is as good as it can get. Half of all solutions are worse than 100. The heavier the stars in a solution, the worse it tends to fit.

**2. The pair drifts**

A third star must pull the centre of the pair back and forth. The speeds of both stars together give the speed of that centre:

| Time | Visits | Measured (km/s) | Predicted (km/s) |
|---|---|---|---|
| 2015 | 3 | −29.0 ± 0.9 | −30.5 |
| 2016 to 2017 | 6 | −31.6 ± 0.6 | −31.8 |
| 2018 to early 2019 | 5 | −35.6 ± 0.7 | −34.5 |

With a centre that stands still, the misfit is 67. With the predicted motion it is 30, with no extra free number.

**3. Masses**

The finding had to lean on typical masses for dwarf stars. With speeds this is no longer needed.

| | Finding (68% range) | Times, positions and listed speeds | Times, positions and raw spectra |
|---|---|---|---|
| Star A, hidden at the deeper eclipse | 0.84 (0.74 to 0.96) | 0.69 ± 0.02 | 0.67 ± 0.03 |
| Star B | 0.85 (0.73 to 0.97) | 0.75 ± 0.02 | 0.72 ± 0.03 |
| Third star | 0.254 (0.229 to 0.282) | 0.213 ± 0.004 | 0.208 ± 0.007 |

Masses are in Suns. All three are about 10 to 20% lower than the finding's middle values. The outer period is 2,505 ± 6 days and the outer eccentricity 0.26, as in the finding. The two orbits are tilted by about 20 degrees.

**4. The mirror orbit is ruled out**

The finding had two mirrored orbits on the sky and could not choose from the data. In the mirror orbit the third star must give about a quarter of the light. Then Gaia's spectra should show a third set of lines, moving from −19 to +13 km/s.

We searched all 39 raw spectra for it. On a scale where 1 is as strong as star A or B, we find 0.01 ± 0.05. The mirror orbit needs 0.69. When we planted such a star, we got 0.69 ± 0.03 back.

**5. The shape of the inner orbit**

The finding's eclipse times gave e sin ω = 0.098 ± 0.007, while [Tang et al. (2025)](https://doi.org/10.3847/1538-3881/ae18c4) had 0.031 from eclipse shapes. The speeds alone give 0.149 ± 0.013, and the raw spectra 0.146 ± 0.026. So they speak against the low value. The joint fit gives 0.117 ± 0.007.

**6. Next eclipses**

| Deep eclipse (TDB) | BJD − 2457000 | Later than the finding's forecast |
|---|---|---|
| 11 January 2027, 16:16 | 4417.1779 ± 0.0002 | 16 s |
| 2 July 2027, 10:45 | 4588.9483 ± 0.0002 | 20 s |
| 5 January 2028, 20:01 | 4776.3343 ± 0.0002 | 26 s |
| 14 January 2029, 14:32 | 5151.1058 ± 0.0002 | 34 s |

The finding's forecast holds to about half a minute. Our times fall at or just past the late edge of its 68% range.

## Controls

- **Eclipse times.** We measured 34 of the 58 eclipses again from the official 2-minute TESS light, with a different method. The scatter against the finding's times is 5 seconds for the deep and 7 seconds for the shallow eclipses. No average shift is larger than 2 seconds.
- **Raw spectra.** We also measured the swings from all 39 spectra, without Gaia's own speeds and without model spectra. They are 49.8 ± 1.5 and 49.0 ± 1.4 km/s. The motion of the centre comes out at 1.2 ± 0.2 times the prediction.
- **Shuffled drift.** We gave the predicted drift to the visits in random order, 400 times. The best gain in misfit was 36. The real order gains 41, with the size of the drift free.
- **No third star.** Without it, no orbit comes close: the eclipse times alone miss by more than 3 minutes.
- **Leave out the speeds.** Times and positions alone, without assumed masses, give 0.66 ± 0.05, 0.71 ± 0.05 and 0.21 ± 0.01. That agrees with the fit that uses the speeds.

## Tests that did not settle anything

- Times and speeds without Gaia's positions give the same masses but fix the outer orbit only loosely.
- In the raw spectra, the drift is also fitted about as well when its dates are shifted one way by up to an eighth of an outer orbit. They show the drift, but do not time it sharply.

## Limits

- The two ways to read the spectra differ by about 3 km/s in the swing of star A. The mass errors in the table do not include this, so 0.03 to 0.04 is safer for stars A and B.
- We added 1.5 km/s to Gaia's speed errors in the joint fit, and 2 km/s in the test of the finding's solutions. Gaia's errors alone are too small for these speeds.
- The search for the third star used lines like those of stars A and B. A cool star has somewhat different lines, but a star that gives a quarter of the light cannot be a 0.2-Sun dwarf in any case.
- The joint fit uses the finding's eclipse times and not our own. For the positions we assume that the third star is dark, and that light follows mass for stars A and B.
- We did not fit the shapes of the eclipses, so there are still no radii.

## Next steps

- Two or three good spectra of this star (magnitude 11.9) at its largest speeds would settle the masses to 1%.
- A fit of the eclipse shapes with these masses and this orbit would give the radii, and would show why the shapes gave a low e sin ω.
