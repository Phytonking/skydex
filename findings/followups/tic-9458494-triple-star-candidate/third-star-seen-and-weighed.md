---
parent: tic-9458494-triple-star-candidate
id: third-star-seen-and-weighed
title: "TIC 9458494: the third star is real, it shines as brightly as the eclipsed one, and all three are weighed"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Confirmed: 37 Gaia spectra show two sets of lines. The third star gives half the light, weighs about 1.1 Suns and swings against the eclipsed star every 400 days. The eclipsing body has about 0.19 Suns. Eclipses should come about 21 min early in late 2027."
reproduce:
  command: cd findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/tap.py
      label: "Gaia archive query"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/tpl.py
      label: "Template stars"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/spectra.py
      label: "Reads the spectra"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/two.py
      label: "Two stars in the spectra"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/two.txt
      label: "Output"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/tpltest.py
      label: "Templates and blind wide period"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/tpltest.txt
      label: "Output"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/boot.py
      label: "Errors and controls"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/boot.txt
      label: "Output, redrawn spectra"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/bctrl.txt
      label: "Output, controls"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/one.py
      label: "One star against two; chart data"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/one.txt
      label: "Output"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/ecl.py
      label: "Eclipse times"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/ecl.txt
      label: "Output"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/sunclock.py
      label: "Sun correction of the TESS clock"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/shape.py
      label: "Length and depth of the eclipses"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/shape.txt
      label: "Output"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/orbit.py
      label: "Cleans the Gaia positions"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/joint3.py
      label: "One orbit for all data"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/joint3.txt
      label: "Output"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/dyn.py
      label: "Three-body simulation"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/outer.txt
      label: "Output, orbits from spectra and positions"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/dread.py
      label: "Angle between the orbits"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/dread.txt
      label: "Output, angle between the orbits"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/fore.py
      label: "Full model and forecast"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/fpull.txt
      label: "Output, with the pull"
    - path: findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/flight.txt
      label: "Output, light travel time only"
  data_inputs: "Gaia DR4 single spectra, speeds and positions (ESA); template stars (ESA); TESS full-frame images, sectors 5, 32, 98, 109 and 110 (MAST)"
evidence:
  - label: "Two moving stars against one in the spectra"
    value: "gain 221 in chi-squared; 12 at most in 18 made-up sets with one star"
  - label: "Wide period found blind in the spectra"
    value: "403 days; Gaia positions 402.5 +- 2.1"
  - label: "Third star"
    value: "1.1 (1.0 to 1.2) Suns, 52 +- 2% of the light"
  - label: "Eclipsing pair"
    value: "1.0 (0.9 to 1.1) and 0.19 (0.17 to 0.20) Suns"
  - label: "Eclipses in September 2027"
    value: "21 (18 to 25) min early"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-9458494-triple-star-candidate/code/third-star-seen-and-weighed/chart.csv", "x": "x", "y": ["s3", "s4"], "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Turn of the 402.5-day orbit"
    y_label: "Speed (km/s)"
    series:
      - label: "Eclipsed star, averages"
        style: points
        points:
          [[0.027, 21.73], [0.143, 16.09], [0.236, 7.13], [0.344, 2.87], [0.459, 0.28], [0.548, 6.12], [0.619, 11.93], [0.775, 32.24],
           [0.84, 35.25], [0.966, 30.18]]
      - label: "Third star, averages"
        style: points
        points:
          [[0.025, 5.34], [0.142, 19.96], [0.236, 26.32], [0.339, 35.81], [0.452, 25.47], [0.547, 32.52], [0.618, 20.18], [0.775, -3.5],
           [0.845, -5.12], [0.962, 2.84]]
      - label: "Eclipsed star, 6-day swing taken out: orbit"
        style: line
        points:
          [[0, 25.57], [0.05, 21.04], [0.08, 18.39], [0.11, 15.85], [0.13, 14.23], [0.15, 12.69], [0.16, 11.94], [0.18, 10.5],
           [0.2, 9.15], [0.21, 8.51], [0.23, 7.28], [0.24, 6.7], [0.26, 5.62], [0.28, 4.63], [0.3, 3.74], [0.32, 2.97],
           [0.33, 2.63], [0.35, 2.03], [0.36, 1.79], [0.37, 1.57], [0.38, 1.39], [0.39, 1.25], [0.4, 1.15], [0.41, 1.08],
           [0.42, 1.06], [0.43, 1.09], [0.44, 1.15], [0.45, 1.27], [0.46, 1.44], [0.47, 1.66], [0.48, 1.93], [0.49, 2.26],
           [0.5, 2.65], [0.51, 3.1], [0.52, 3.61], [0.53, 4.19], [0.54, 4.84], [0.55, 5.56], [0.56, 6.35], [0.57, 7.21],
           [0.58, 8.15], [0.59, 9.16], [0.6, 10.24], [0.61, 11.39], [0.62, 12.6], [0.63, 13.88], [0.64, 15.21], [0.65, 16.6],
           [0.66, 18.02], [0.7, 23.86], [0.71, 25.29], [0.72, 26.68], [0.73, 28.01], [0.74, 29.27], [0.75, 30.43], [0.76, 31.49],
           [0.77, 32.44], [0.78, 33.27], [0.79, 33.97], [0.8, 34.54], [0.81, 34.97], [0.82, 35.27], [0.83, 35.44], [0.84, 35.48],
           [0.85, 35.4], [0.86, 35.22], [0.87, 34.92], [0.88, 34.54], [0.89, 34.07], [0.9, 33.52], [0.91, 32.91], [0.92, 32.23],
           [0.93, 31.51], [0.94, 30.74], [0.95, 29.93], [0.97, 28.24], [1, 25.57]]
      - label: "Third star: orbit"
        style: line
        points:
          [[0, 5.2], [0.05, 10.43], [0.08, 13.48], [0.11, 16.41], [0.13, 18.27], [0.15, 20.06], [0.16, 20.92], [0.18, 22.57],
           [0.2, 24.14], [0.21, 24.88], [0.23, 26.29], [0.25, 27.6], [0.26, 28.21], [0.28, 29.35], [0.3, 30.37], [0.31, 30.84],
           [0.33, 31.66], [0.35, 32.34], [0.36, 32.63], [0.37, 32.88], [0.38, 33.08], [0.39, 33.25], [0.4, 33.37], [0.41, 33.44],
           [0.42, 33.46], [0.43, 33.44], [0.44, 33.36], [0.45, 33.23], [0.46, 33.03], [0.47, 32.78], [0.48, 32.47], [0.49, 32.09],
           [0.5, 31.64], [0.51, 31.12], [0.52, 30.52], [0.53, 29.85], [0.54, 29.11], [0.55, 28.27], [0.56, 27.36], [0.57, 26.37],
           [0.58, 25.29], [0.59, 24.13], [0.6, 22.88], [0.61, 21.55], [0.62, 20.15], [0.63, 18.68], [0.64, 17.14], [0.65, 15.55],
           [0.66, 13.91], [0.7, 7.17], [0.71, 5.52], [0.72, 3.92], [0.73, 2.38], [0.74, 0.94], [0.75, -0.41], [0.76, -1.63],
           [0.77, -2.73], [0.78, -3.69], [0.79, -4.49], [0.8, -5.14], [0.81, -5.64], [0.82, -5.99], [0.83, -6.18], [0.84, -6.23],
           [0.85, -6.14], [0.86, -5.93], [0.87, -5.59], [0.88, -5.15], [0.89, -4.6], [0.9, -3.97], [0.91, -3.26], [0.92, -2.48],
           [0.93, -1.65], [0.94, -0.76], [0.95, 0.17], [0.97, 2.12], [1, 5.2]]
---

## Findings

**The third star is real. The entry asked for a spectrum that could show it, and Gaia DR4 already holds 37. They show two sets of lines of about equal strength, which swing against each other every 400 days. So all three stars can now be weighed.**

| | Entry | This check |
|---|---|---|
| Third star | at least 0.8 Suns, not seen | **seen; 1.1 (1.0 to 1.2) Suns, 52 ± 2% of the light** |
| Eclipsed star | not given | **1.0 (0.9 to 1.1) Suns** |
| Eclipsing body | not given | **0.19 (0.17 to 0.20) Suns, a red dwarf** |
| Wide orbit | 402.5 ± 2.1 days, from Gaia's positions | **403 days from the spectra alone, in a blind search** |
| Eclipses in sectors 98 and 109 | 4.9 min late, 8.1 min early | 5.1 ± 0.5 min late, 7.0 ± 1.6 min early |
| Eclipses in late August 2027 | 15.7 (12.6 to 18.7) min early | 21 (17 to 25) min early |

Ranges are at 1 sigma. The masses in this table also use the brightness: two such stars should have about 1.1 ± 0.1 Suns each. Without that, spectra and positions give 1.00 ± 0.18, 0.186 ± 0.020 and 1.05 ± 0.16 Suns.

### Two stars in the spectra

Gaia's listed speeds for this star look erratic. On one day they changed from 28 to 0 km/s within two hours. The reason is that two stars share the spectrum, and the software picked one or the other.

We fitted both stars to all 37 spectra at once. One also follows the 6-day orbit, with its phase taken from the TESS eclipses. It swings by 19.7 ± 1.4 km/s, and the small body is in front of it at the TESS eclipses. Over the 400-day orbit this star swings by 17.2 ± 1.3 km/s, and the other star by 19.8 ± 1.5 km/s the opposite way.

The positions fit in as well. Two stars of nearly equal light and nearly equal mass almost cancel, so the light should hardly move. We expect 0.10 mas, and Gaia saw 0.12 ± 0.01.

### The eclipse clock

We timed 22 eclipses with our own code. They agree with the entry. A steady clock is ruled out: its chi-squared is 161 for 22 eclipses.

Two things shift the eclipses. The light has a longer or shorter way to us, and the third star pulls on the pair. The entry's model has both. We simulated the three stars step by step, with the masses from the spectra. With both effects the eclipses fit well (chi-squared 24). With light travel time only they leave 39 at the very best, and 49 in the best full model.

## Controls

- **One star or two.** Two stars fit better than one star that also moves every 402 days by 221 in chi-squared. In 18 made-up sets with only one star the gain was 12 at most.
- **Blind wide period.** We tried 160 periods from 60 to 900 days. The best was 403 days. The nearest other value we tried, 388 days, is worse by 11. All others are worse by 55 or more.
- **Wrong eclipse phase.** Moving the phase of the 6-day orbit by an eighth or a quarter of a turn makes the fit worse by 93 and 196.
- **Made-up pairs.** In eight sets with two equal stars, made from other templates, the two 400-day swings came back about 2 km/s too large. That is about the size of our errors.
- **Halves.** Odd and even spectra, and the first and second half, all show both stars. The third star swings by 19.5 to 20.9 km/s in each.
- **Neighbour and trend.** With a stiffer trend the eclipse times change by 0.3 min at most. The neighbour 43 arcseconds away must be modelled, as the entry says. Without that our times are useless.

## Tests that did not settle anything

- **The angle between the two orbits.** The eclipse times fit equally well for small angles and for a pair that runs the opposite way. Right angles fit much worse. Large angles in between would tip the 6-day orbit by 5 to 8 degrees in nine years. The eclipses would then change a lot or stop, but their depth stayed at 1.6%. So we assumed angles below about 10 degrees.

## Limits

- The forecast is the weakest part. A first version, without a sensible mass for the stars, gave 28 minutes. We dropped it because it relied on a star of 0.66 Suns, which would be too faint. That choice was made after seeing the result.
- With light travel time only, we would expect 8 minutes early in late August 2027. So the 2027 test also shows the pull of the third star.
- The single spectra are weak. The result rests on fitting all of them together.
- The TESS times in the image files are corrected for the middle of the chip, not for the star. We redid this. It changes the times by 11 to 19 seconds, which does not matter here.

## Next steps

- Time eclipses from August to October 2027. The entry's forecast and ours overlap. About 21 minutes early is our best value.
- One high-resolution spectrum would show both stars clearly. Around turn 0.3 or 0.8 of the chart their lines are about 35 km/s apart on average; the 6-day swing adds or takes up to 20.
- The status can move from candidate to confirmed triple star.
