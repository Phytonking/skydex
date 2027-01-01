---
parent: tic-77799457
id: eclipses-do-not-keep-steady-time
title: "The eclipses of TIC 77799457 drift by minutes: perhaps a third star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Both eclipses run 3 minutes late in 2019, 2 early in 2021 to 2023 and 2 late in 2026. Neighbouring stars show that the satellite clock is not the cause. A third star may be. The orbit has an eccentricity of 0.175."
reproduce:
  command: cd findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/getc.sh
      label: "Fetches the control stars"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/tap.py
      label: "Asks the Gaia archive"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/lc.py
      label: "Light curves from raw images"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/clock.py
      label: "Sun correction for the star itself"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/clock.txt
      label: "Its output"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/times.py
      label: "Time of every eclipse"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/times.txt
      label: "Its output"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/ap.py
      label: "Other pixel masks"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/ap.txt
      label: "Its output"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/times_ap0.txt
      label: "Times, 1 pixel"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/times_ap2.txt
      label: "Times, 25 pixels"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/ctl.py
      label: "Clock control with 24 stars"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/ctl.txt
      label: "Its output"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/drift.py
      label: "Tests of the drift"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/drift.txt
      label: "Its output"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/ltt.py
      label: "Steady, bent and swinging clocks, coming eclipses"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/ltt.txt
      label: "Its output"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/phot.py
      label: "Fits the shape of all eclipses"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/phot.txt
      label: "Its output"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/pboot.py
      label: "Ranges"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/pboot.txt
      label: "Its output"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/mass.py
      label: "Mass attempt"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/mass.txt
      label: "Its output"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/plot.py
      label: "Plot data"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/p_a.csv
      label: "Plot: eclipse A"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/p_b.csv
      label: "Plot: eclipse B"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/p_bend.csv
      label: "Plot: bent clock"
    - path: findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/p_line.csv
      label: "Plot: steady clock"
  data_inputs: "TESS cutouts (MAST), Gaia DR4 epoch photometry and Gaia DR3 eclipsing stars (ESA), tables of the entry, 2MASS"
evidence:
  - label: "Late by sector"
    value: "+3.1, -1.7, -2.5, +2.2 minutes, each +- 0.5 to 0.6"
  - label: "Misfit of 27 times"
    value: "115 with a steady clock, 23 with one bend"
  - label: "Best control stars"
    value: "within 0.3 minutes in the same sectors"
  - label: "Turning ellipse"
    value: "excluded: gap changes 0.03 +- 0.46 minutes per year"
  - label: "Eccentricity"
    value: "0.175 (0.174 to 0.176)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-77799457/code/eclipses-do-not-keep-steady-time/chart.csv", "x": "x", "y": ["s1", "s2"], "line": ["s3", "s4"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Minutes late"
    series:
      - label: "Eclipse A"
        style: points
        points:
          [[2019.396, 3.759], [2019.417, 3.858], [2019.438, 2.127], [2021.42, -0.578], [2021.441, 0.615], [2021.462, -2.325], [2023.338, -2.582], [2023.359, -3.419],
           [2023.38, -0.254], [2023.401, -0.919], [2026.31, 2.515], [2026.331, 2.743], [2026.352, -1.622]]
      - label: "Eclipse B"
        style: points
        points:
          [[2019.388, 0.591], [2019.409, 4.693], [2019.43, 1.047], [2019.451, 2.686], [2021.411, -1.442], [2021.432, -4.656], [2021.453, -1.404], [2021.475, -2.155],
           [2023.351, -3.16], [2023.372, -3.479], [2023.393, -4.231], [2026.323, 1.26], [2026.344, 1.517], [2026.365, 3.228]]
      - label: "Clock with one bend"
        style: line
        points:
          [[2019.248, 3.651], [2019.372, 3.235], [2019.495, 2.833], [2019.618, 2.444], [2019.741, 2.07], [2019.865, 1.71], [2019.988, 1.363], [2020.111, 1.03],
           [2020.234, 0.711], [2020.358, 0.406], [2020.481, 0.115], [2020.604, -0.162], [2020.727, -0.425], [2020.851, -0.675], [2020.974, -0.911], [2021.097, -1.133],
           [2021.221, -1.341], [2021.344, -1.535], [2021.467, -1.715], [2021.59, -1.882], [2021.714, -2.034], [2021.837, -2.173], [2021.96, -2.298], [2022.083, -2.409],
           [2022.207, -2.506], [2022.33, -2.589], [2022.453, -2.659], [2022.576, -2.714], [2022.7, -2.756], [2022.823, -2.784], [2022.946, -2.798], [2023.07, -2.798],
           [2023.193, -2.784], [2023.316, -2.757], [2023.439, -2.716], [2023.563, -2.66], [2023.686, -2.591], [2023.809, -2.508], [2023.932, -2.411], [2024.056, -2.301],
           [2024.179, -2.176], [2024.302, -2.038], [2024.426, -1.885], [2024.549, -1.719], [2024.672, -1.539], [2024.795, -1.345], [2024.919, -1.138], [2025.042, -0.916],
           [2025.165, -0.681], [2025.288, -0.431], [2025.412, -0.168], [2025.535, 0.109], [2025.658, 0.399], [2025.781, 0.704], [2025.905, 1.023], [2026.028, 1.355],
           [2026.151, 1.701], [2026.275, 2.062], [2026.398, 2.436], [2026.521, 2.823]]
      - label: "Steady clock"
        style: line
        points:
          [[2019.248, 0], [2026.521, 0]]
---

## Findings

**The eclipses of this star do not keep steady time. Over seven years they run up to 3 minutes late, then 2.5 minutes early, then late again. Both kinds of eclipse do this together, and other stars in the same images do not. A third star that swings the pair back and forth would explain it, but four groups of dates are too few to prove that.**

**We also measured the shape of the orbit: an ellipse with eccentricity 0.175.**

### The drift

The entry fitted one steady period and found a typical timing error of 3.6 minutes. We measured the same 27 eclipses again in our own light curves, by sliding the mean eclipse shape over each one. We also corrected the times for the star's own place in the sky. The archive corrects them for the middle of the camera chip (here at most 0.2 minutes of difference).

| TESS sector | Year | Late compared with a steady clock |
|---|---|---|
| 12 | 2019 | +3.1 ± 0.6 min |
| 39 | 2021 | −1.7 ± 0.5 min |
| 65 | 2023 | −2.5 ± 0.5 min |
| 103 | 2026 | +2.2 ± 0.5 min |

| Data | Misfit, steady clock | Misfit, one bend added |
|---|---|---|
| Our 27 times | 115 | 23 |
| Only eclipse A (13) | 55 | 12 |
| Only eclipse B (14) | 61 | 9 |
| The entry's own 27 times | 53 | 23 |

With 23 free values left, a misfit of 23 is what we expect. So the steady clock fails, also with the entry's own times. (For the entry's times we set the error so that the bent clock fits. That test shows only the difference.)

### Is it the clock of the satellite?

No. We tested 24 eclipsing stars within 3 degrees in the same four sectors.

- The two best ones (errors of about 0.2 minutes) stay within 0.3 minutes of a steady clock in all four sectors.
- 12 stars were good enough to use. Their middle value is within 0.2 minutes of zero in each sector.
- Some of them do change their times, by up to 12 minutes, but each in its own way. Many close pairs do this.

We also used masks of 1, 9 and 25 pixels for our star. All three show the same pattern, with sector means from 1.7 to 3.1 minutes. With the smallest mask the bent clock fits less well (47 instead of 23), but still much better than the steady one (146).

### What could it be?

| Idea | Result |
|---|---|
| The ellipse turns | No. A and B would then move apart. Their gap changes by only 0.03 ± 0.46 minutes per year |
| The period slowly gets longer | Fits TESS (21.9), less well with Gaia's seven light points added (36.5) |
| A third star swings the pair | Fits both (25.6), but has two more free numbers |

In Gaia's light from 2017 and 2019 the eclipses are close to the steady clock. A simple bend would make them about 9 minutes late in 2017.

For the third star, periods from about 300 to 4500 days are possible, and longer ones too if we leave out Gaia. The best one is about 7 years, with a swing of 3 minutes to each side. Such a star could be a small red dwarf of about 0.2 to 0.4 Suns. This is an example, not a measurement.

The misfits in this table use slightly larger errors than the ones above.

### The orbit of the pair

We fitted two round stars to all eclipses at once: TESS, Gaia DR4, and the entry's ASAS-SN table. The drift was taken out of the TESS data first. This made the fit better (1709 to 1648).

| Quantity | Value | 95% range |
|---|---|---|
| Period (mean) | 7.69971 days | |
| Eccentricity | 0.175 | 0.174 to 0.176 |
| Direction of the ellipse (star 1) | −4° | −7 to −1 |
| Tilt | 89.9° | 89.7 to 90 |
| Radius of star 1 / distance between the stars | 0.0639 | 0.0628 to 0.0646 |
| Radius of star 2 / distance between the stars | 0.0617 | 0.0608 to 0.0630 |
| Light of star 2 / star 1 in TESS | 0.76 | 0.73 to 0.80 |

Star 1 is the one hidden in eclipse A. The two stars have nearly the same size, but star 2 is fainter for its size, so it is cooler. The next best solution has a misfit of 2034.

## Tests that did not settle anything

- **Masses.** We tried to get them from the brightness and Gaia's distance (about 2300 parsecs). The total came out between 4.8 and 7.9 Suns, and two normal dwarf stars fit badly. We do not trust this result.
- **Gaia's spectra.** All 25 passes are marked as not valid, so there are no speeds.
- **ASAS-SN times.** They are good to about 7 to 10 minutes, too rough to see the drift.

## Limits

- All the evidence for the drift comes from four TESS visits. With four groups of dates, many curves fit.
- The Gaia comparison rests on a few light points and on our eclipse shape.
- The sun correction uses the centre of the Earth, which adds less than 2 seconds of error.
- We saw the drift by accident when we fitted the times. We did not plan to look for it. The control stars and the masks were chosen afterwards.
- The ranges of the orbit come from 63 fits with redrawn data. The third star's light, if there is one, is not in the model.

## Next steps

- New eclipse times will decide. Eclipse A on 29 June 2027 is due at 20:40 (sun's frame) with a steady clock. A slow bend makes it 6 minutes late, a 1.6-year swing 12 minutes late, and a 7-year swing less than 1 minute late.
- By June 2029 the ideas are far apart: 15 minutes late for the bend, 4 minutes early for the 7-year swing.
- The star is faint (G 15.0), but the eclipses are deep (52% and about 41%). A small telescope can time them to about a minute.
