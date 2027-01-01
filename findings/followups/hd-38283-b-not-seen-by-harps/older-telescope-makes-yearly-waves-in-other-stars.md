---
parent: hd-38283-b-not-seen-by-harps
id: older-telescope-makes-yearly-waves-in-other-stars
title: "HD 38283 b: not in our HARPS speeds, and the older telescope makes yearly waves in other stars"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Our own HARPS speeds show no planet, and no one-year orbit on our grid can hide in the gap of the data. Five other stars show yearly waves of 2 to 5 m/s with the older telescope, but HARPS shows nothing in four of them. This wave is twice as big."
reproduce:
  command: cd findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/chart.csv
      label: The numbers in the chart
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/dl.sh
      label: "Fetches the spectra"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/base.py
      label: "Shared tools: Earth speed, air mass, fits"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/own.py
      label: "Own speeds from the spectra"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/own_h.csv
      label: "Own HARPS speeds"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/own_h.txt
      label: "Output"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/year.py
      label: "Yearly waves in other AAT stars"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/year.txt
      label: "Output"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/year.csv
      label: "Table of all stars"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/hide.py
      label: "HARPS against every one-year orbit"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/hide.txt
      label: "Output"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/p_aat.csv
      label: "Plot: AAT speeds"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/p_wave.csv
      label: "Plot: yearly wave"
    - path: findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/p_harps.csv
      label: "Plot: HARPS speeds"
  data_inputs: "HARPS spectra (ESO Science Archive); AAT speeds of Wittenmyer et al. 2013 (from the entry) and Laliotis et al. 2023 (VizieR)"
evidence:
  - label: "Swing at the AAT orbit, HARPS"
    value: "−0.6 ± 1.0 m/s (AAT: 9.6 ± 0.9)"
  - label: "Orbits that fit AAT"
    value: "all disagree with HARPS by 4.9 sigma or more"
  - label: "Other AAT stars with a clear yearly wave"
    value: "5 of 25, 2.1 to 5.3 m/s"
  - label: "Same stars in HARPS"
    value: "0.3 m/s in four, 1.2 ± 0.9 in one"
  - label: "Cause of the wave in HD 38283"
    value: "not proven"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/hd-38283-b-not-seen-by-harps/code/older-telescope-makes-yearly-waves-in-other-stars/chart.csv", "x": "x", "y": ["s1", "s3"], "line": ["s2"]}
    mode: "scatter"
    x_label: "Day of the year"
    y_label: "Speed of the star (m/s)"
    series:
      - label: "AAT, 1998 to 2012"
        style: points
        points:
          [[4.1, -6.4], [8, 4], [11.4, 7], [13.8, 7.7], [16, -3.1], [17.1, 0.7], [17.7, 1.1], [28.3, 5.5],
           [33.8, 4.1], [35.5, 16.8], [36.5, 2.4], [37.5, -2.5], [38.6, 0], [40.8, 9.8], [41.5, 6.5], [42.6, 1.8],
           [55.9, 11.7], [68.2, -0.3], [79.5, 5.5], [103.6, 11.8], [106.9, 7.8], [111.6, 5.2], [112.9, 12.9], [113.1, 11.2],
           [114.1, 5.2], [115.9, 16.3], [116.1, 5.1], [117.1, 4.9], [118.9, 9.7], [120.6, 6.8], [129.6, 24.2], [139.3, 7.7],
           [179.3, 0.4], [180.3, 2.8], [201.3, -7.5], [204.3, -8.2], [208.8, -1.8], [260.3, -3.9], [265.3, -4.7], [270, -0.9],
           [273.5, -9.2], [275.3, -3.6], [277.8, -5.4], [278.5, -3.4], [282.3, -9.8], [301.2, -5.8], [302.2, -17.4], [304.2, -15.3],
           [310.7, -17.1], [312, -11.4], [313.7, -6.9], [319.2, -7.1], [322.2, -1.7], [327.1, 1.4], [330.9, -10.7], [335.9, -1.5],
           [339.4, -4.7], [343.1, -21.1], [346.8, -15.5], [350.9, -6.4], [363.8, -5.7]]
      - label: "HARPS, 2016 to 2019"
        style: points
        points:
          [[24.6, -0.48], [25.6, -2.22], [26.6, -1.55], [53.5, 0.39], [54.5, 7.32], [55.6, 3.07], [56.6, 4.29], [57.4, 7.4],
           [64.4, 0.99], [75.5, 0], [77.6, -4.97], [103.8, -5.59], [104.5, -4.87], [221.4, 7.46], [250.2, -0.57], [264.8, 1.24],
           [265.8, 3.22], [266.8, -1.37], [267.8, -2.24], [286.9, -0.25], [317.8, 9.58], [331, -1.34], [332.1, -1.02], [333.9, 3.98],
           [356.7, 6.17]]
      - label: "Yearly wave in AAT"
        style: line
        points:
          [[0, -1.96], [10, -0.37], [25, 2.04], [30, 2.82], [35, 3.58], [40, 4.32], [45, 5.03], [50, 5.7],
           [55, 6.34], [60, 6.92], [65, 7.46], [70, 7.94], [75, 8.37], [80, 8.74], [85, 9.04], [90, 9.28],
           [95, 9.45], [100, 9.55], [105, 9.59], [110, 9.55], [115, 9.45], [120, 9.27], [125, 9.04], [130, 8.73],
           [135, 8.36], [140, 7.93], [145, 7.45], [150, 6.91], [155, 6.32], [160, 5.69], [165, 5.02], [170, 4.31],
           [175, 3.57], [185, 2.02], [205, -1.19], [210, -1.98], [215, -2.75], [220, -3.51], [225, -4.23], [230, -4.92],
           [235, -5.58], [240, -6.19], [245, -6.75], [250, -7.27], [255, -7.72], [260, -8.12], [265, -8.46], [270, -8.73],
           [275, -8.94], [280, -9.08], [285, -9.15], [290, -9.15], [295, -9.08], [300, -8.94], [305, -8.74], [310, -8.47],
           [315, -8.13], [320, -7.74], [325, -7.28], [330, -6.77], [335, -6.21], [340, -5.6], [345, -4.94], [350, -4.25],
           [355, -3.53], [360, -2.78], [365, -2]]
---

## Findings

**HARPS does not see the planet in our check either. New: the older telescope (AAT) does make yearly waves. We find clear ones in five other stars, and HARPS shows nothing in four of them (the fifth has too few HARPS nights to tell). So a yearly error is a real option for HD 38283, but its wave is about twice as big as any of those five.**

### The planet is not in the HARPS data

We measured our own speeds from the 71 public HARPS spectra (25 nights). We fitted orbits to the AAT speeds alone, then asked how much of each orbit HARPS sees.

| Orbit, from AAT alone | Swing in AAT | Same orbit in HARPS |
|---|---|---|
| Round, 363 days | 9.6 ± 0.9 m/s | −0.6 ± 1.0 m/s |
| Stretched (0.4), 362 days | 10.1 ± 1.0 m/s | 0.2 ± 1.1 m/s |
| Best of all, 362 days | 9.8 ± 1.0 m/s | 0.0 ± 1.1 m/s |

The entry found 0.6 ± 0.9 m/s at the published orbit. Blue, middle and red light agree with each other.

### Can a stretched orbit hide in the gap?

The entry names this as a weak point, because HARPS has no data from the same 117 days of every year. We tried all orbits on a grid: 336 to 389 days, any timing, any angle, stretch from 0 to 0.9.

- 587 of them fit the AAT speeds well. At all of these, HARPS and AAT disagree by at least 4.9 sigma, and HARPS sees at most 8% of the swing.
- The best single orbit for both telescopes fits worse than "a wave in AAT only" by 26 in chi-square. That is a natural log of 13, in line with the entry's 10 to 17.

So on this grid, no such orbit hides in the gap.

### New: yearly waves in other AAT stars

The entry says the discovery team saw no yearly signal in their other stars. We looked at 25 AAT stars with speeds published by Laliotis et al. (2023), after taking out their known planets.

| Star | Yearly wave, AAT | Same star, HARPS |
|---|---|---|
| **HD 38283** | **9.6 ± 1.8 m/s** | **not seen** |
| HD 26965 | 5.3 ± 0.8 | 0.3 ± 0.4 |
| HD 190248 | 3.4 ± 0.5 | 0.3 ± 0.2 |
| HD 115617 | 3.4 ± 0.5 | 0.3 ± 0.2 |
| HD 1581 | 2.4 ± 0.5 | 0.3 ± 0.3 |
| HD 2151 | 2.1 ± 0.4 | 1.2 ± 0.9 |

These five are the stars above 4 sigma. Laliotis et al. had already marked signals near one year in HD 26965 and HD 190248 as false. The middle value for all 25 stars is 1.9 m/s.

### The link with the Earth's speed is not a general AAT error

We confirm the entry's slope: 2.5 ± 0.25 m/s for every km/s of the Earth's motion. But in the other 25 stars the slope is never above 0.25, and its middle value is 0.01. HD 38283 sits near the pole of the Earth's orbit, so the Earth moves toward it by only ±4 km/s. Any yearly wave there gives a steep slope. If this is an error, it belongs to this star, not to all AAT data.

## Controls

- **Planted planets.** We added the round and the stretched AAT orbit to shuffled HARPS speeds, 4,000 times each. The lowest swings we got back were 5.8 and 6.6 m/s. With no planet, the highest were 3.4 and 3.6.
- **Neighbour star.** HD 39091, 7 degrees away, shows 1.5 ± 0.8 m/s in AAT. So the wave is not shared by that part of the sky.
- **Height in the sky.** AAT looks at this star lower down in winter. The speeds do follow the height (4 sigma), but this vanishes once the Earth's speed is in the fit. So low height is not the better explanation.

## Tests that did not settle anything

- **The cause.** We show that AAT can make yearly waves, not that it made this one. A wave of 9.6 m/s is still unusual for that telescope.
- **Other periods.** For HD 190248, HD 115617 and HD 2151, 4 to 8% of other periods between 150 and 900 days do as well as one year. Only HD 26965 and HD 1581 stand out cleanly.
- **A smaller planet.** HARPS alone gives 2.1 ± 1.5 m/s for a round one-year orbit with any timing. So a planet with a swing of a few m/s is still possible. It would not explain the AAT wave.

## Limits

- The HARPS spectra and the AAT speeds of HD 38283 are the same as in the entry. Only the 25 comparison stars are new.
- Our HARPS speeds differ from the entry's by 2.4 m/s from night to night (correlation 0.80). They lack the nightly corrections of that catalogue. The star itself also jitters, so we use an extra error of 4.1 m/s.
- We assumed one planet. We did not repeat the entry's two-planet model.
- The comparison speeds of 2023 may come from a newer AAT reduction than the speeds of 2011 and 2013.
- We left out HD 13445, where our planet fit failed, and stars with fewer than 25 nights.

## Next steps

- The raw AAT spectra of HD 38283 could be measured again with newer code. If the wave shrinks, the case is closed.
- HARPS nights between mid-April and early August would fill the gap.
