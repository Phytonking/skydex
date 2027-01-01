---
parent: toi-3185-toi-2526-two-giants-weighed
id: new-gaia-distance-makes-toi-3185-bigger
title: "The new Gaia distance makes TOI-3185 and its planet bigger; TOI-2526.01 holds up"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Gaia DR4 puts TOI-3185 at 641 parsecs, not 555, so its planet is about 17.6 Earths wide, not 15.4. The dips lean the same way. TOI-2526.01 is confirmed at 12.0 Earths, and TESS rules out the 0.888-day period."
reproduce:
  command: cd findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/chart.csv
      label: The numbers in the chart
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/run.sh
      label: "Runs every test"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/cfg.py
      label: "Settings of both stars"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/clock.py
      label: "Sun correction"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/star.py
      label: "Width of the stars"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/star.txt
      label: "Its output"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/lc.py
      label: "Own TESS light"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/share.py
      label: "Light of each star"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/stars3185.csv
      label: "Gaia stars near TOI-3185"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/stars2526.csv
      label: "Gaia stars near TOI-2526"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/share3185.csv
      label: "Light shares, TOI-3185"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/share2526.csv
      label: "Light shares, TOI-2526"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/fit.py
      label: "Joint fit of the dips"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/fit_3185_star.txt
      label: "Output, TOI-3185"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/fit_2526_star.txt
      label: "Output, TOI-2526"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/fit_2526_free.txt
      label: "Output, TOI-2526, density free"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/grid.py
      label: "Star density from the dips"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/grid3185.txt
      label: "Output, TOI-3185"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/grid2526.txt
      label: "Output, TOI-2526"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/robust.py
      label: "Planted dips and other choices"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/robust3185.txt
      label: "Output, TOI-3185"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/robust2526.txt
      label: "Output, TOI-2526"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/checks.py
      label: "Odd and even, times, 0.888-day copy, place"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/checks3185.txt
      label: "Output, TOI-3185"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/checks2526.txt
      label: "Output, TOI-2526"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/own.py
      label: "Own speeds from the spectra"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/own3185.csv
      label: "Speeds, TOI-3185"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/own2526.csv
      label: "Speeds, TOI-2526"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/plant.py
      label: "Test of our speed method"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/plant3185.txt
      label: "Output, TOI-3185"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/plant2526.txt
      label: "Output, TOI-2526"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/rv.py
      label: "Tests of the speeds"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/rv3185.txt
      label: "Output, TOI-3185"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/rv2526.txt
      label: "Output, TOI-2526"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/mass.py
      label: "Radius, mass, density, levels"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/mass3185.txt
      label: "Output, TOI-3185"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/mass2526.txt
      label: "Output, TOI-2526"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/fold.py
      label: "Plot data and next dips"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/p_fold3185.csv
      label: "Plot: TOI-3185 light"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/p_fold2526.csv
      label: "Plot: TOI-2526 light"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/p_fit3185.csv
      label: "Plot: TOI-3185 fit"
    - path: findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/p_fit2526.csv
      label: "Plot: TOI-2526 fit"
  data_inputs: "TESS full-frame cutouts (MAST), HARPS spectra (ESO Science Archive), Gaia DR4, TESS Input Catalog, speeds of the entry"
evidence:
  - label: "TOI-3185.01 radius"
    value: "17.6 (16.9 to 18.2) Earths; star 2.20 +- 0.06 Suns"
  - label: "TOI-3185.01 density"
    value: "0.32 (0.28 to 0.36) g/cm3"
  - label: "TOI-2526.01 radius"
    value: "12.0 (11.7 to 12.4) Earths"
  - label: "0.888 days for TOI-2526.01"
    value: "ruled out: no dips at 8 other times, limit about 150 of 7,100 ppm"
  - label: "Planted dips"
    value: "0.0642 back as 0.0642 +- 0.0010; 0.0790 as 0.0790 +- 0.0004"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/toi-3185-toi-2526-two-giants-weighed/code/new-gaia-distance-makes-toi-3185-bigger/chart.csv", "x": "x", "y": ["s1", "s3"], "line": ["s2", "s4"]}
    mode: "scatter"
    x_label: "Hours from the middle of the dip"
    y_label: "Light of the star alone (%)"
    series:
      - label: "TOI-3185, 20-minute averages"
        style: points
        points:
          [[-4.833, 100.0097], [-4.5, 99.9811], [-4.167, 100.0109], [-3.833, 100.012], [-3.5, 100.0164], [-3.167, 100.0064], [-2.833, 99.9919], [-2.5, 99.9834],
           [-2.167, 100.0025], [-1.833, 100.0086], [-1.5, 99.9789], [-1.167, 99.777], [-0.833, 99.6206], [-0.5, 99.5225], [-0.167, 99.5409], [0.167, 99.5141],
           [0.5, 99.5348], [0.833, 99.5967], [1.167, 99.7728], [1.5, 99.9729], [1.833, 100.0114], [2.167, 100.0082], [2.5, 100.006], [2.833, 99.9624],
           [3.167, 100.0091], [3.5, 100.0092], [3.833, 100.0189], [4.167, 100.0043], [4.5, 100.0008], [4.833, 99.9818]]
      - label: "TOI-2526, 20-minute averages"
        style: points
        points:
          [[-4.833, 99.9892], [-4.5, 99.99], [-4.167, 99.9918], [-3.833, 100.0113], [-3.5, 100.0012], [-3.167, 100.0139], [-2.833, 100.0062], [-2.5, 99.9189],
           [-2.167, 99.5255], [-1.833, 99.3329], [-1.5, 99.2462], [-1.167, 99.26], [-0.833, 99.2002], [-0.5, 99.1801], [-0.167, 99.1876], [0.167, 99.2081],
           [0.5, 99.1539], [0.833, 99.1801], [1.167, 99.233], [1.5, 99.2531], [1.833, 99.3105], [2.167, 99.5249], [2.5, 99.9006], [2.833, 100.0014],
           [3.167, 99.9609], [3.5, 100.0062], [3.833, 100.0004], [4.167, 100.0051], [4.5, 99.9969], [4.833, 100.0131]]
      - label: "TOI-3185, our fit"
        style: line
        points:
          [[-5, 100], [-1.667, 100], [-1.583, 99.9958], [-1.5, 99.9756], [-1.417, 99.9378], [-1.333, 99.8908], [-1.25, 99.8393], [-1.167, 99.7864],
           [-1.083, 99.7349], [-1, 99.6866], [-0.917, 99.6432], [-0.833, 99.6063], [-0.75, 99.5769], [-0.667, 99.5576], [-0.583, 99.5473], [-0.5, 99.5405],
           [-0.417, 99.5349], [-0.333, 99.5304], [-0.25, 99.5272], [-0.167, 99.525], [-0.083, 99.5239], [0, 99.5235], [0.083, 99.5239], [0.167, 99.525],
           [0.25, 99.5272], [0.333, 99.5304], [0.417, 99.5349], [0.5, 99.5405], [0.583, 99.5473], [0.667, 99.5576], [0.75, 99.5769], [0.833, 99.6063],
           [0.917, 99.6432], [1, 99.6866], [1.083, 99.7349], [1.167, 99.7864], [1.25, 99.8393], [1.333, 99.8908], [1.417, 99.9378], [1.5, 99.9756],
           [1.583, 99.9958], [1.667, 100], [5, 100]]
      - label: "TOI-2526, our fit"
        style: line
        points:
          [[-5, 100], [-2.667, 100], [-2.583, 99.997], [-2.5, 99.9616], [-2.417, 99.8732], [-2.333, 99.7491], [-2.25, 99.6118], [-2.167, 99.4865],
           [-2.083, 99.4059], [-2, 99.3658], [-1.917, 99.3383], [-1.833, 99.3161], [-1.75, 99.2976], [-1.667, 99.2818], [-1.583, 99.2682], [-1.5, 99.2564],
           [-1.417, 99.246], [-1.333, 99.2369], [-1.25, 99.2288], [-1.167, 99.2218], [-1, 99.21], [-0.917, 99.2051], [-0.833, 99.2008], [-0.667, 99.1938],
           [-0.5, 99.1887], [-0.333, 99.1851], [-0.167, 99.1832], [0, 99.1825], [0.167, 99.1832], [0.333, 99.1851], [0.5, 99.1887], [0.667, 99.1938],
           [0.833, 99.2008], [0.917, 99.2051], [1, 99.21], [1.167, 99.2218], [1.25, 99.2288], [1.333, 99.2369], [1.417, 99.246], [1.5, 99.2564],
           [1.583, 99.2682], [1.667, 99.2818], [1.75, 99.2976], [1.833, 99.3161], [1.917, 99.3383], [2, 99.3658], [2.083, 99.4059], [2.167, 99.4865],
           [2.25, 99.6118], [2.333, 99.7491], [2.417, 99.8732], [2.5, 99.9616], [2.583, 99.997], [2.667, 100], [5, 100]]
---

## Findings

**Both planets hold up, and the open question about TOI-3185 has a likely answer. The star is farther away than the TESS catalogue says, so it is bigger, and so is its planet: about 17.6 Earths wide, not 15.4 or 12.4. TOI-2526.01 comes out as the entry says.**

| | TOI-3185.01, ours | Entry | TOI-2526.01, ours | Entry |
|---|---|---|---|---|
| Star's width (Suns) | 2.20 ± 0.06 | 1.9 to 2.3 | 1.31 ± 0.04 | not given |
| Planet / star width | 0.0732 ± 0.0015 | not given | 0.0843 ± 0.0009 | not given |
| Radius (Earths) | 17.6 (16.9 to 18.2) | 15.4 ± 1.5 | 12.0 (11.7 to 12.4) | 11.9 ± 0.6 |
| Mass (Earths) | 313 (294 to 333) | 300 (279 to 321) | 86 (77 to 96) | 87 (77 to 97) |
| Density (g/cm³) | 0.32 (0.28 to 0.36) | 0.45 (0.34 to 0.62) | 0.27 (0.23 to 0.31) | 0.28 (0.24 to 0.34) |

The masses in this table use the entry's speeds with our own fit. The radii are from our own TESS light curves.

### Why TOI-3185 is bigger

The TESS catalogue puts the star at 555 parsecs. Gaia DR4 now gives 641. A star that is farther away must be bigger to look as bright. Moved to the new distance, the catalogue's 1.93 Suns becomes 2.23. Our own estimate from colour and brightness is 2.20 ± 0.06.

The dips give a separate test. Their length and shape depend on the star's density:

| Star | Density (Suns) | Fit to the dips (chi-square above the best) |
|---|---|---|
| 2.20 Suns wide | 0.14 | 2 to 3 |
| best fit | 0.16 | 0 |
| 1.93 Suns wide | 0.20 | 3 to 7 |

So the dips alone also lean to the bigger star, by about 2 sigma. We used 41 dips from six TESS sectors. The planet crosses near the edge of the star (89% of the way out).

With our size ratio, the 12.4 Earths of arXiv:2609.37517 would need a star only 1.55 Suns wide. That does not fit the Gaia distance.

### TOI-2526: 8.01 days or 0.888?

The entry says that the spectra alone cannot tell these periods apart. We agree: with no period given, 0.888 days fits slightly better. But we looked in TESS at the eight other times when a planet on a 0.888-day orbit would also cross. The dips there should be 7,100 parts per million deep (size ratio squared). We find between −120 and 122, with errors near 48. So only 8.01 days is left.

## Controls

- **Planted dips.** Dips added at 12 empty places in each star came back at the right size: 0.0642 as 0.0642 ± 0.0010, and 0.0790 as 0.0790 ± 0.0004.
- **Other trends and apertures.** They give 0.0727 to 0.0766 for TOI-3185 and 0.0830 to 0.0855 for TOI-2526.
- **Shuffled speeds.** None of 4,000 sets fits as well, for either star.
- **Even and odd dips** agree within 2 sigma in both stars, and there is no second dip half an orbit later.
- **Right star.** The lost light sits within 2″ of each star. The nearest Gaia stars are 31″ and 7″ away, and they are 4 magnitudes fainter.

## Our own speeds

We also measured speeds from all 41 HARPS spectra ourselves. We moved the spectra by known amounts to test our method. It returns 94% to 97% of the true speed and adds 6 to 9 m/s of noise. So for these stars it is weaker than the entry's method. After this correction:

| | Our swing (m/s) | From the entry's speeds (m/s) |
|---|---|---|
| TOI-3185 | 93 ± 5 | 98.8 ± 4.7 |
| TOI-2526 | 21.8 ± 3.3 | 27.1 ± 2.5 |

For TOI-2526 our value is lower. It would mean 70 (58 to 81) Earths. The two agree within 1.3 sigma.

## Tests that did not settle anything

- **A slow drift in TOI-3185?** The speeds of 2015, 2022 and 2024 rise step by step. But HARPS was rebuilt in 2015, which moved its zero point. From 2022 to 2024 three sets of speeds give +13 ± 7, +42 ± 10 and +21 ± 8 m/s. So there may be a distant companion, but this is not proof. We gave each season its own level. That changes the swing from 92 to 99 m/s.
- **Density of TOI-2526.** The dips alone prefer 0.35 (0.30 to 0.42) Suns, and the star should have 0.46 ± 0.06. The gap is small (about 1.3 sigma).
- **Dip times of TOI-3185.** Sector 11 comes 5.6 ± 1.6 minutes early. All sectors together scatter a little more than they should (chi-square 11.5 for 4).

## Limits

- Wider apertures make TOI-3185.01 up to 5% bigger. The light of other stars in them is harder to take off. So its radius could be a little above our range.
- The star masses (1.50 ± 0.09 and 1.03 ± 0.09 Suns) are catalogue values.
- We assumed round orbits in the dip fits. The entry's speeds allow a stretch of up to 0.10 and 0.21.
- **Our mistake.** Our first fits used a filter that cut points from the bottom of deep dips. The planted dips of TOI-2526 came back 4% too small, which showed the error. All dip fits here are from after the repair.

## Next steps

- New speeds of TOI-3185 in 2027 would show if the drift is real.
- The next dips are centred on 3 January 2027 at 06:04 UTC (± 2 minutes) for TOI-2526.01, and at 23:48 UTC (± 3 minutes) for TOI-3185.01. Both are times as seen from the Sun.
