---
parent: tic-424993817-heartbeat
id: third-star-seen-by-its-pull-and-its-light
title: "TYC 5927-537-1: the third body is an ordinary star, seen by its pull and by its own light"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Gaia DR4 spectra show the pull of the third body on the pair and about 6% of extra light at the right speed. It is an ordinary star of about 0.86 Suns. It passed closest in mid-December 2026, so spectra in early 2027 can test this."
reproduce:
  command: cd findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/tap.py
      label: "Gaia archive query"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/tpl.py
      label: "Template stars"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/tpl2.py
      label: "More template stars"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/sp.py
      label: "Reads the spectra"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/rv2.py
      label: "Speeds listed by Gaia"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/rv2.txt
      label: "Output"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/tri.py
      label: "Three-star model of the spectra"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/third.py
      label: "Choice of templates"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/third.txt
      label: "Output"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/final.py
      label: "Final fit and its controls"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/f_fit.txt
      label: "Output: fits and halves"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/f_scan.txt
      label: "Output: wrong speeds and dates"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/f_boot.txt
      label: "Output: redrawn sets"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/f_plant.txt
      label: "Output: made-up spectra"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/free.py
      label: "Third star with a free spectrum for the pair"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/free.txt
      label: "Output"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/mass.py
      label: "Mass of the third star"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/mass.txt
      label: "Output"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/visits.py
      label: "Speed of the centre for the chart"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/visits.txt
      label: "Output"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/next.py
      label: "Speeds expected in 2026 and 2027"
    - path: findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/next.txt
      label: "Output"
  data_inputs: "Gaia DR4 single spectra and speeds of TYC 5927-537-1 (69 visits) and of template stars (ESA); Gaia DR4 orbits; table of normal stars by E. Mamajek"
evidence:
  - label: "Swing of the centre of the pair"
    value: "6.0 km/s (5.4 to 6.9); none is worse by 33 in chi-squared"
  - label: "Light of the third star"
    value: "about 6% (4 to 8) in the spectra"
  - label: "Mass of the third star"
    value: "about 0.86 Suns (0.78 to 1.0)"
  - label: "Made-up spectra without a third star"
    value: "gain 5 at most; real spectra 59"
  - label: "Last closest approach"
    value: "about 14 December 2026, give or take 16 days"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-424993817-heartbeat/code/third-star-seen-by-its-pull-and-its-light/chart.csv", "x": "x", "y": ["s3"], "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Speed of the centre of the pair, relative (km/s)"
    series:
      - label: "Gaia, groups of visits"
        style: points
        points:
          [[2014.813, 3.44], [2014.981, 1.291], [2015.402, 1.696], [2015.584, 2.781], [2015.69, -0.436], [2015.78, -2.681], [2016.002, -0.014], [2016.046, 2.366],
           [2016.299, 0.855], [2016.622, -3.085], [2016.824, 2.986], [2016.875, -2.19], [2017.183, -2.378], [2017.283, -5.426], [2017.327, -8.483], [2017.751, 1.949],
           [2017.894, 0.343], [2018.062, 1.3], [2018.321, -0.989], [2018.5, 4.658], [2018.629, 2.264], [2018.7, 3.629], [2018.782, 4.14], [2019.17, 3.716],
           [2019.373, 1.768], [2019.6, -1.547], [2019.755, 5.686], [2019.883, 1.73], [2020.026, -1.318]]
      - label: "Fitted orbit"
        style: line
        points:
          [[2014.771, 1.31], [2014.815, 1.404], [2014.858, 1.482], [2014.902, 1.546], [2014.968, 1.621], [2015.077, 1.705], [2015.209, 1.758], [2015.296, 1.771],
           [2015.384, 1.771], [2015.537, 1.743], [2015.713, 1.674], [2015.888, 1.568], [2016.041, 1.443], [2016.129, 1.356], [2016.216, 1.256], [2016.326, 1.11],
           [2016.392, 1.009], [2016.457, 0.895], [2016.567, 0.673], [2016.611, 0.569], [2016.676, 0.396], [2016.72, 0.264], [2016.764, 0.119], [2016.83, -0.133],
           [2016.895, -0.437], [2016.917, -0.552], [2016.961, -0.811], [2016.983, -0.956], [2017.005, -1.114], [2017.027, -1.286], [2017.049, -1.474], [2017.092, -1.912],
           [2017.114, -2.168], [2017.136, -2.455], [2017.158, -2.78], [2017.18, -3.149], [2017.202, -3.572], [2017.224, -4.063], [2017.246, -4.636], [2017.268, -5.308],
           [2017.29, -6.101], [2017.311, -7.027], [2017.333, -8.075], [2017.355, -9.162], [2017.377, -10.054], [2017.399, -10.353], [2017.421, -9.755], [2017.443, -8.432],
           [2017.465, -6.869], [2017.487, -5.422], [2017.509, -4.215], [2017.53, -3.246], [2017.552, -2.473], [2017.574, -1.852], [2017.596, -1.349], [2017.618, -0.936],
           [2017.64, -0.593], [2017.662, -0.305], [2017.684, -0.06], [2017.706, 0.15], [2017.728, 0.331], [2017.749, 0.489], [2017.771, 0.627], [2017.793, 0.748],
           [2017.815, 0.856], [2017.859, 1.037], [2017.903, 1.182], [2017.947, 1.3], [2017.99, 1.396], [2018.034, 1.475], [2018.1, 1.568], [2018.166, 1.638],
           [2018.231, 1.689], [2018.297, 1.726], [2018.363, 1.751], [2018.45, 1.769], [2018.538, 1.772], [2018.648, 1.76], [2018.823, 1.706], [2018.954, 1.641],
           [2019.064, 1.571], [2019.151, 1.504], [2019.261, 1.405], [2019.414, 1.234], [2019.546, 1.05], [2019.633, 0.903], [2019.699, 0.776], [2019.765, 0.632],
           [2019.83, 0.468], [2019.874, 0.345], [2019.918, 0.208], [2019.962, 0.056], [2020.005, -0.115], [2020.049, -0.308], [2020.093, -0.529]]
      - label: "If the third body is dark"
        style: line
        points:
          [[2014.771, 0.777], [2014.815, 0.833], [2014.858, 0.879], [2014.924, 0.934], [2014.968, 0.962], [2015.077, 1.012], [2015.143, 1.031], [2015.231, 1.046],
           [2015.318, 1.052], [2015.406, 1.05], [2015.581, 1.026], [2015.713, 0.993], [2015.91, 0.921], [2016.063, 0.844], [2016.194, 0.761], [2016.326, 0.659],
           [2016.457, 0.531], [2016.501, 0.482], [2016.567, 0.399], [2016.611, 0.338], [2016.654, 0.271], [2016.698, 0.197], [2016.742, 0.115], [2016.786, 0.024],
           [2016.83, -0.079], [2016.895, -0.259], [2016.939, -0.401], [2016.983, -0.567], [2017.005, -0.661], [2017.027, -0.763], [2017.049, -0.875], [2017.092, -1.134],
           [2017.114, -1.286], [2017.136, -1.457], [2017.158, -1.649], [2017.18, -1.868], [2017.202, -2.12], [2017.224, -2.411], [2017.246, -2.751], [2017.268, -3.15],
           [2017.29, -3.62], [2017.311, -4.17], [2017.333, -4.792], [2017.355, -5.436], [2017.377, -5.966], [2017.399, -6.143], [2017.421, -5.788], [2017.443, -5.003],
           [2017.465, -4.076], [2017.487, -3.217], [2017.509, -2.501], [2017.53, -1.926], [2017.552, -1.467], [2017.574, -1.099], [2017.596, -0.801], [2017.618, -0.556],
           [2017.64, -0.352], [2017.662, -0.181], [2017.684, -0.036], [2017.706, 0.089], [2017.728, 0.196], [2017.749, 0.29], [2017.771, 0.372], [2017.793, 0.444],
           [2017.815, 0.508], [2017.859, 0.615], [2017.903, 0.701], [2017.947, 0.771], [2017.99, 0.828], [2018.056, 0.895], [2018.122, 0.946], [2018.166, 0.972],
           [2018.231, 1.002], [2018.319, 1.03], [2018.428, 1.048], [2018.516, 1.052], [2018.582, 1.05], [2018.713, 1.035], [2018.867, 1.001], [2018.954, 0.974],
           [2019.086, 0.923], [2019.283, 0.821], [2019.436, 0.716], [2019.567, 0.603], [2019.633, 0.536], [2019.699, 0.461], [2019.765, 0.375], [2019.83, 0.278],
           [2019.896, 0.165], [2019.94, 0.08], [2019.984, -0.016], [2020.027, -0.124], [2020.071, -0.246], [2020.093, -0.314]]
---

## Findings

**The third body is real, and it is an ordinary star. We see both the pull it has on the pair and its own light in Gaia's spectra. It has about 0.85 Suns. So TYC 5927-537-1 is a triple: two equal F stars that circle each other every 2.1 days, and a smaller star that swings past them every 1162 days.**

| | Entry | This check |
|---|---|---|
| Third body | likely, from Gaia's positions only | **confirmed by the speeds of the pair and by its own lines** |
| Its light | assumed dark | **about 6% (4 to 8) of the light in the spectra** |
| Its mass | 0.65 to 0.74 Suns, if dark | **about 0.86 Suns (0.78 to 1.0)** |
| Mass ratio of the two F stars | 0.99 | 1.01 ± 0.01: equal, as in the entry |
| Mass of each F star × sin³(tilt) | 0.92 and 0.91 Suns | 0.96 and 0.96 (± 0.02) |

The range for the third star covers 2.6 to 3.2 Suns for the pair, as in the entry.

### The pair slows down when the third star passes

The entry's 1162-day orbit comes from Gaia's positions. It is very stretched, so the speed of the pair's centre should change little for most of the time and drop for a few weeks around the closest approach. Gaia watched one such approach, in May 2017.

We fitted all 69 single Gaia spectra with real spectra of F stars. We took the period, shape, date and direction of the wide orbit from the positions. Only the size of the speed change was free.

| | km/s |
|---|---|
| Measured swing of the pair's centre | **6.0 (5.4 to 6.9)** |
| Expected if the third body is dark | 3.6 ± 0.4 |
| Expected with the light we find | 4.5 ± 0.6 |

Without this motion the fit is worse by 33 in chi-squared. It also explains why Gaia's own two-star orbit fits its speeds so badly (goodness of fit 22.6, where a good fit is near 0), at least in part. Some of Gaia's listed speeds are also simply wrong, for example 477 km/s in one visit.

### The light of the third star

A third star would show sharp lines close to the average speed of the system, while the lines of the two F stars move by up to 130 km/s to each side.

Here our first test was not good enough. With template stars for the pair, a third star improved the fit by 16 to 48. But then we made up spectra **without** a third star, from slightly different templates. They gave false improvements of up to 33, with negative light.

So we did it again with no template for the pair. Its two stars share one spectrum that is completely free. Then:

| | Improvement in chi-squared | Share of light |
|---|---|---|
| **Real spectra** | **59** | **+6.4 ± 0.8%** |
| 18 made-up sets without a third star | 5 at most | -2 to +2% |
| 6 made-up sets with a third star of 4% | 13 to 61 | 3 to 6.5% |

The best speed for the extra lines is the speed of the system, within about 12 km/s. That is where a third star has to be.

### The mass

A third star that shines pulls the centre of light towards itself. So the true orbit of the pair is larger than the orbit of the light, and the mass goes up from about 0.66 to 0.86 Suns. A normal star that gives this much light has 0.85 Suns (0.81 to 0.89). The two values agree, so nothing dark is needed.

## Controls

- **Wrong dates.** We moved the date of closest approach in 18 steps around the 1162 days. Gaia's date gives the best fit, 33. One step later (65 days) still gives 29 and one step earlier 20. The others give 9 at most.
- **Wrong speeds for the third star.** We tried -240 to +240 km/s. Apart from the peak at the system speed, the largest improvement is 18, and with negative light.
- **Halves.** Odd and even visits give 7.9 ± 1.2% and 5.1 ± 1.1% for the third star, and 5.6 and 7.0 km/s for the swing of the centre.
- **Other choices.** Three types of template for the third star, three brightness ratios of the pair and seven slightly changed orbits give 5.5 to 7.4%.
- **Made-up spectra for the swing.** Nine sets with no motion of the centre return 0.2 km/s, with a scatter of 0.9.

## Tests that did not settle anything

- **Is the swing larger than for a dark body?** It is, but only by about two times the error. The light is the stronger proof.
- **Motion of the third star itself.** It should move the other way by about 15 km/s. The spectra prefer 20, but anything from 0 to 40 fits almost as well.
- **Stretch of the 2.1-day orbit.** We get 0.248 ± 0.004. The entry has 0.261 ± 0.003 from TESS. The gap is 2.6 times the error. Our templates are not a perfect match, so we do not claim a difference.

## Limits

- Only five spectra fall close to the one approach that Gaia saw. The swing rests mostly on them.
- All the data, positions and speeds, come from Gaia.
- The share of light depends on the template. We used 6.0 ± 1.2% for the masses.
- We corrected Gaia's parallax by +0.053 mas, a value we measured earlier on giants.
- The improvements in chi-squared are after scaling, because Gaia's listed errors are about 13% too large here.

## Next steps

- **Take spectra now.** A closest approach fell on about 14 December 2026, give or take 16 days. The pair's centre should move at about 26 km/s on 3 January, 30 on 2 February and 32 in early March 2027. The errors are about 3, 2 and 1 km/s. A few spectra in January and again in March would test the orbit. The next chance is in early 2030.
- A spectrum with high resolution should show the sharp lines of the third star at any time.
- The pair's tidal signal in TESS can be fitted again with about 5% of extra light from the third star.
