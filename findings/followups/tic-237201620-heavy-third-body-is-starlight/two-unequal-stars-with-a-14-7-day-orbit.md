---
parent: tic-237201620-heavy-third-body-is-starlight
id: two-unequal-stars-with-a-14-7-day-orbit
title: "TIC 237201620: the third body is two unequal stars that circle each other every 14.67 days"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Gaia DR4 spectra show the light of both stars in the third body. They circle each other every 14.67 days, and one has about 0.65 of the mass of the other. Neither is dark. So the system has four stars."
reproduce:
  command: cd findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/tap.py
      label: "Gaia archive query"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/mast.py
      label: "MAST query"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/qlp.py
      label: "TESS light curves"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/tpl.py
      label: "Template stars"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/sp.py
      label: "Reads the spectra"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/per.py
      label: "Period search in the speeds"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/per.txt
      label: "Output"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/ecc.py
      label: "Same, stretched orbits"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/ecc.txt
      label: "Output"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/quad.py
      label: "Four-star model of the spectra"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/fit.py
      label: "First two-star fit"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/fit.txt
      label: "Output"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/pair.py
      label: "Adds the eclipsing pair"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/pair.txt
      label: "Output"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/joint.py
      label: "Final fit, halves, templates, redrawn sets"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/joint.txt
      label: "Output"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/blind.py
      label: "Blind search with shuffled dates"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/blind.txt
      label: "Output"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/test.py
      label: "Rival models"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/test.txt
      label: "Output"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/plant.py
      label: "Made-up spectra"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/plant.txt
      label: "Output"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/visits.py
      label: "Speeds for the chart"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/visits.txt
      label: "Output"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/speeds.csv
      label: "Speeds by visit"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/lc.py
      label: "TESS curve"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/ecl.py
      label: "Search for 14.67-day eclipses"
    - path: findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/ecl.txt
      label: "Output"
  data_inputs: "Gaia DR4 single spectra of TIC 237201620 (35 visits) and of template stars (ESA); eclipse times from the entry; TESS QLP light curves (MAST)"
evidence:
  - label: "Inner orbit"
    value: "14.674 +- 0.003 days, stretched by about 0.1"
  - label: "The two stars"
    value: "about 1.4 and 0.9 Suns (1.6 and 1.1 if the total is 2.7)"
  - label: "Share of the light in the spectral lines"
    value: "76% (71 to 81) for the third body"
  - label: "Blind period search"
    value: "gain 505; shuffled dates reach 370 to 413"
  - label: "Fainter star dark"
    value: "worse by 111 in chi-squared"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-237201620-heavy-third-body-is-starlight/code/two-unequal-stars-with-a-14-7-day-orbit/chart.csv", "x": "x", "y": ["s3", "s4"], "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Turn of the 14.67-day orbit"
    y_label: "Speed around the centre of the pair (km/s)"
    series:
      - label: "Brighter star, 25 visits"
        style: points
        points:
          [[0.431, 23.24], [0.824, -32.86], [0.055, 9.35], [0.868, -23.74], [0.616, -23.52], [0.922, -6.27], [0.58, -12.63], [0.682, -39.77],
           [0.043, 8.82], [0.048, -9.15], [0.943, 3.47], [0.19, 43.76], [0.664, -41.89], [0.174, 16.38], [0.745, -49.33], [0.741, -67.39],
           [0.948, -2.05], [0.953, -2.34], [0.001, 28.2], [0.434, 23.94], [0.453, 5.57], [0.168, 31.72], [0.255, 44.22], [0.474, 7.99],
           [0.821, -38.81]]
      - label: "Fainter star, 7 groups"
        style: points
        points:
          [[0.052, -5.1], [0.209, -73.8], [0.383, -53.1], [0.555, 21.7], [0.716, 73.6], [0.867, 40.7], [0.961, 7.2]]
      - label: "Orbit, brighter star"
        style: line
        points:
          [[0, 5.43], [0.03, 12.44], [0.05, 16.9], [0.07, 21.13], [0.08, 23.15], [0.1, 27], [0.12, 30.54], [0.14, 33.76],
           [0.15, 35.24], [0.16, 36.63], [0.17, 37.92], [0.18, 39.11], [0.19, 40.2], [0.2, 41.18], [0.21, 42.05], [0.22, 42.8],
           [0.23, 43.44], [0.24, 43.96], [0.25, 44.35], [0.26, 44.61], [0.27, 44.74], [0.28, 44.74], [0.29, 44.59], [0.3, 44.3],
           [0.31, 43.86], [0.32, 43.27], [0.33, 42.53], [0.34, 41.63], [0.35, 40.58], [0.36, 39.36], [0.37, 37.99], [0.38, 36.45],
           [0.39, 34.75], [0.4, 32.9], [0.41, 30.88], [0.42, 28.71], [0.43, 26.38], [0.44, 23.91], [0.45, 21.3], [0.46, 18.56],
           [0.47, 15.7], [0.48, 12.73], [0.49, 9.66], [0.51, 3.28], [0.55, -9.89], [0.57, -16.36], [0.58, -19.48], [0.59, -22.51],
           [0.6, -25.41], [0.61, -28.17], [0.62, -30.76], [0.63, -33.17], [0.64, -35.38], [0.65, -37.37], [0.66, -39.15], [0.67, -40.68],
           [0.68, -41.98], [0.69, -43.02], [0.7, -43.82], [0.71, -44.38], [0.72, -44.68], [0.73, -44.75], [0.74, -44.59], [0.75, -44.19],
           [0.76, -43.59], [0.77, -42.77], [0.78, -41.76], [0.79, -40.57], [0.8, -39.21], [0.81, -37.7], [0.82, -36.04], [0.83, -34.25],
           [0.84, -32.34], [0.85, -30.33], [0.86, -28.22], [0.87, -26.03], [0.89, -21.45], [0.92, -14.24], [0.97, -1.88], [1, 5.43]]
      - label: "Orbit, fainter star"
        style: line
        points:
          [[0, -8.25], [0.03, -18.91], [0.05, -25.68], [0.07, -32.12], [0.08, -35.2], [0.1, -41.04], [0.12, -46.43], [0.14, -51.32],
           [0.15, -53.57], [0.16, -55.68], [0.17, -57.64], [0.18, -59.45], [0.19, -61.1], [0.2, -62.59], [0.21, -63.92], [0.22, -65.06],
           [0.23, -66.04], [0.24, -66.82], [0.25, -67.42], [0.26, -67.81], [0.27, -68.01], [0.28, -68], [0.29, -67.78], [0.3, -67.33],
           [0.31, -66.67], [0.32, -65.77], [0.33, -64.65], [0.34, -63.28], [0.35, -61.68], [0.36, -59.84], [0.37, -57.74], [0.38, -55.41],
           [0.39, -52.83], [0.4, -50], [0.41, -46.94], [0.42, -43.63], [0.43, -40.1], [0.44, -36.35], [0.45, -32.38], [0.46, -28.21],
           [0.47, -23.86], [0.48, -19.34], [0.49, -14.68], [0.51, -4.99], [0.55, 15.03], [0.57, 24.86], [0.58, 29.62], [0.59, 34.21],
           [0.6, 38.62], [0.61, 42.81], [0.62, 46.75], [0.63, 50.42], [0.64, 53.77], [0.65, 56.81], [0.66, 59.5], [0.67, 61.84],
           [0.68, 63.8], [0.69, 65.4], [0.7, 66.61], [0.71, 67.45], [0.72, 67.92], [0.73, 68.02], [0.74, 67.77], [0.75, 67.17],
           [0.76, 66.25], [0.77, 65.01], [0.78, 63.48], [0.79, 61.67], [0.8, 59.61], [0.81, 57.3], [0.82, 54.78], [0.83, 52.06],
           [0.84, 49.16], [0.85, 46.1], [0.86, 42.9], [0.87, 39.57], [0.89, 32.61], [0.92, 21.64], [0.97, 2.85], [1, -8.25]]
---

## Findings

**The entry is right: the third body is two stars. We found them in Gaia's spectra. They circle each other every 14.67 days, and they are not equal: one is about one and a half times as heavy as the other. So TIC 237201620 holds four stars, two close pairs that circle each other every 4.7 years.**

| | Entry | This check |
|---|---|---|
| Mass of the third body | 2.7 Suns (2.4 to 2.9), for an eclipsing pair of 1.9 | 2.2 Suns (2.0 to 2.6), with no mass assumed |
| Its make-up | two stars of about 1.35 Suns, or 1.6 Suns and a dark 1.1 | **two shining stars; the fainter has 0.65 (0.59 to 0.71) of the mass of the brighter** |
| The two masses | not measured | about 1.4 and 0.9 Suns; 1.6 and 1.1 if the total is 2.7 |
| Its share of the light | 48 to 53%, or 65 to 72% | **76% (71 to 81) of the lines in the spectra: the higher value is the right one** |
| Inner orbit | not known | **14.674 ± 0.003 days**, stretched by about 0.1 |

Ranges hold 68% of the redrawn sets of spectra. They do not include errors from our choice of template spectra.

### How we found them

The entry saw clear lines that do not swing with the 10.6-hour eclipse period. It did not say that they move at all. But Gaia's own speeds for the 34 good visits run from -80 to +15 km/s, with errors of about 5. That is far more than the 4.7-year orbit can cause.

Those speeds alone already prefer 14.66 days. But that orbit fits them poorly (chi-squared 199 for 34 speeds), because Gaia fits one star to the mixed light of several. So we went back to the spectra. We fitted all 35 with real Gaia spectra of Sun-like stars. All 36 starting points ended at the same orbit.

| Star | Swing (km/s) | Share of the lines |
|---|---|---|
| Brighter star of the third body | 45 (44 to 47) | 55% |
| Fainter star of the third body | 70 (65 to 76) | 21% |
| Eclipsing pair, both stars | about 130 and 320 | 24% |

The swings of the two stars give at least 2.3 Suns (2.0 to 2.7) for both together. The 4.7-year orbit gives 2.2 (2.0 to 2.6). These are two separate measurements, and they agree if we see the 14.67-day orbit from fairly close to its edge.

### No dark star is needed

| Model | Worse by (chi-squared) |
|---|---|
| **Two stars in the third body, plus the eclipsing pair** | **0** |
| The fainter star is dark | 111 |
| No light from the eclipsing pair | 66 |
| The sharp lines belong to the eclipsing pair's side | 172 |
| The sharp lines do not take part in the 4.7-year orbit | 31 |

There are 27955 data points. Gaia's listed errors are too large here, so we scaled them down by 13%.

The fourth row settles a question the entry left open. It found that motion with the third body fits better, but shuffled dates did as well in 8% of cases. With the 14.67-day motion removed, the lines clearly go with the third body. They swing by 10 ± 2 km/s over the 4.7 years. The entry's masses predict 12.

## Controls

- **Blind search.** We tried all periods from 0.25 to 300 days with two stars. The best is 14.673 days, with a gain of 505. Seven sets with shuffled dates reach 370 to 413.
- **Other periods.** The second best, 27.5 days, gains 421. That is far behind.
- **Halves.** Odd visits, even visits, the first half and the second half give 14.675, 14.664, 14.677 and 14.678 days.
- **Made-up spectra.** We made 36 sets with this orbit and Gaia's noise, and fitted them with other templates. They return the planted values, with a scatter like the ranges above. In nine sets we put the lines on the other side of the wide orbit, and all nine were recognized.
- **The eclipsing pair's lines.** They gain 68 at the phase set by the TESS eclipses. At phases more than 0.15 away they gain 17 at most.
- **Templates.** Nine other choices of temperature and turning speed give 14.673 to 14.675 days and mass ratios from 0.63 to 0.68.

## Tests that did not settle anything

- **Eclipses every 14.67 days.** We removed the 10.6-hour curve from 40 TESS sectors and found no dip of 0.1% or more lasting about two hours, at any phase. So the orbit is probably not exactly edge-on.
- **The fainter star visit by visit.** One spectrum is too noisy for it. In the chart it is measured in seven groups of five spectra, as a shift from the fitted orbit. One of the seven is off by 2.2 times its error.
- **The mass of the eclipsing pair.** We get 1.2 Suns (0.9 to 1.7), which is lower than the entry's 1.5 to 2.2 but not in clear conflict.

## Limits

- All spectra come from Gaia, each with only about five times more signal than noise per point.
- The second half of the visits gives a wide swing of 18 km/s in place of 10. Half the data cover too little of the 4.7 years to measure it.
- The swings of the eclipsing pair were loosely held near the values its period suggests. We took the 4.7-year orbit from the published eclipse times.
- Shares are for lines in near-infrared light. They depend on how strong each star's lines really are.
- The brightest points in the chart are only the 25 visits where the brighter star's speed has an error below 15 km/s.

## Next steps

- A few spectra with high resolution would show both sets of sharp lines. They are farthest apart, by about 115 km/s, twice every 14.67 days.
- The eclipse times can be fitted again with four stars instead of three.
