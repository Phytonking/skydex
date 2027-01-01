---
parent: gaia-dr4-1820159654887120256-lamost-dr12-dark-companion
id: lamost-speed-gap-solved-single-normal-star-excluded
title: "Gaia DR4 1820159654887120256: LAMOST speed mismatch explained, and no single normal star fits"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "The LAMOST speed is 9.8 km/s off the orbit because its whole plate reads low. Corrected, it fits. Our own orbit agrees with Gaia, and blue light excludes any single normal star if the giant has 0.8 Suns or more. Two Sun-like stars stay possible."
reproduce:
  command: cd findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/chart.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/lam.sh
      label: "Fetches LAMOST spectra"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/tap.py
      label: "Gaia archive query"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/heads.py
      label: "Table of the LAMOST spectra"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/heads.csv
      label: "Output"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/orbit.py
      label: "Reads the Gaia passes"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/jf.py
      label: "Joint orbit"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/orb.py
      label: "Orbit, light path, expected speed"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/orb.txt
      label: "Output"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/lamv.py
      label: "Speeds on the LAMOST plate"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/lamv.txt
      label: "Output"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/plate.csv
      label: "Speeds of 115 plate stars"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/fibre.py
      label: "Plate error along the fibres"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/fibre.txt
      label: "Output"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/light.py
      label: "Light of a second star in the blue"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/light.txt
      label: "Output"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/light.csv
      label: "Output"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/mass.py
      label: "Both light tests for each giant mass"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/mass.txt
      label: "Output"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/mass.csv
      label: "Output"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/extra.py
      label: "Wrong star types, heaviest hidden star"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/extra.txt
      label: "Output"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/c_rv.csv
      label: "Plot: Gaia speeds"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/c_model.csv
      label: "Plot: orbit"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/c_lam.csv
      label: "Plot: LAMOST corrected"
    - path: findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/c_raw.csv
      label: "Plot: LAMOST as published"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds and source table (ESA); LAMOST DR12 v2.0 low-resolution spectra; APASS DR9; Mamajek dwarf table"
evidence:
  - label: "LAMOST speed after plate correction"
    value: "-16.8 +- 3 km/s; orbit -19.8 +- 0.5; published -29.6"
  - label: "Plate error"
    value: "65 cool stars read 8.8 km/s low, 12 to 13 near the target fibre"
  - label: "Own orbit"
    value: "1093 d, K 16.60 +- 0.22 km/s, mass function 0.518"
  - label: "Blue light of an A2 star"
    value: "-0.002 +- 0.008 of the giant; about 1.5 expected"
  - label: "Two stars of 1.04 Suns"
    value: "0.07 expected, 2.0 sigma: not excluded"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/code/lamost-speed-gap-solved-single-normal-star-excluded/chart.csv", "x": "x", "y": ["s2", "s3", "s4"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Days (BJD - 2457000)"
    y_label: "Speed of the giant (km/s)"
    series:
      - label: "Gaia speeds"
        style: points
        points:
          [[-41, -49.22], [89, -51.14], [90, -50.14], [90, -50.54], [166, -46.72], [166, -45.28], [375, -28.79], [376, -29.13],
           [385, -27.96], [386, -27.64], [453, -21.86], [546, -17.99], [559, -18.91], [658, -18.4], [853, -32.65], [853, -32.19],
           [926, -39], [927, -40.34], [933, -39.97], [933, -41.64], [1087, -49.71], [1087, -49.85], [1259, -45.96], [1367, -38.34],
           [1409, -34.89], [1463, -29.05], [1463, -28], [1581, -15.92], [1800, -20.64]]
      - label: "LAMOST, plate error removed"
        style: points
        points:
          [[2872, -16.8]]
      - label: "LAMOST, as published"
        style: points
        points:
          [[2872, -29.64]]
      - label: "Our orbit from Gaia data"
        style: line
        points:
          [[-60, -48.31], [-49, -48.85], [-39, -49.34], [-28, -49.76], [-18, -50.13], [-7, -50.43], [3, -50.67], [14, -50.84],
           [24, -50.96], [35, -51], [46, -50.99], [56, -50.91], [67, -50.76], [77, -50.55], [88, -50.29], [98, -49.96],
           [109, -49.57], [120, -49.12], [130, -48.63], [141, -48.07], [151, -47.47], [162, -46.82], [172, -46.12], [183, -45.38],
           [194, -44.6], [204, -43.79], [215, -42.94], [225, -42.06], [236, -41.15], [257, -39.27], [289, -36.33], [342, -31.34],
           [363, -29.39], [373, -28.44], [394, -26.61], [405, -25.73], [426, -24.07], [437, -23.29], [447, -22.54], [468, -21.18],
           [479, -20.57], [490, -20], [500, -19.48], [511, -19.01], [521, -18.59], [532, -18.23], [542, -17.92], [553, -17.67],
           [564, -17.48], [574, -17.35], [585, -17.27], [595, -17.26], [606, -17.3], [616, -17.41], [627, -17.57], [638, -17.8],
           [648, -18.08], [659, -18.42], [669, -18.82], [680, -19.28], [690, -19.79], [701, -20.35], [712, -20.97], [722, -21.63],
           [733, -22.34], [743, -23.1], [754, -23.9], [775, -25.61], [786, -26.52], [807, -28.42], [828, -30.42], [849, -32.47],
           [902, -37.68], [933, -40.68], [955, -42.56], [965, -43.45], [976, -44.31], [986, -45.13], [997, -45.91], [1007, -46.64],
           [1018, -47.32], [1029, -47.95], [1039, -48.52], [1050, -49.04], [1060, -49.51], [1071, -49.91], [1081, -50.25], [1092, -50.53],
           [1102, -50.74], [1113, -50.89], [1124, -50.98], [1134, -51], [1145, -50.96], [1155, -50.86], [1166, -50.69], [1176, -50.46],
           [1187, -50.17], [1198, -49.81], [1208, -49.4], [1219, -48.94], [1229, -48.42], [1240, -47.85], [1250, -47.22], [1261, -46.56],
           [1282, -45.09], [1293, -44.29], [1303, -43.46], [1324, -41.71], [1335, -40.8], [1356, -38.9], [1377, -36.94], [1441, -30.96],
           [1472, -28.08], [1494, -26.27], [1504, -25.4], [1525, -23.76], [1536, -23], [1546, -22.27], [1557, -21.58], [1568, -20.94],
           [1578, -20.34], [1589, -19.79], [1599, -19.29], [1610, -18.84], [1620, -18.45], [1631, -18.11], [1642, -17.82], [1652, -17.59],
           [1663, -17.42], [1673, -17.31], [1684, -17.26], [1694, -17.27], [1705, -17.34], [1716, -17.47], [1726, -17.65], [1737, -17.9],
           [1747, -18.21], [1758, -18.57], [1768, -18.99], [1779, -19.47], [1790, -20], [1800, -20.58], [1811, -21.22], [1821, -21.9],
           [1832, -22.63], [1842, -23.4], [1864, -25.07], [1885, -26.88], [1906, -28.8], [1927, -30.81], [1948, -32.87], [1980, -36.01],
           [2001, -38.07], [2022, -40.08], [2043, -41.99], [2054, -42.91], [2075, -44.63], [2085, -45.43], [2096, -46.19], [2107, -46.9],
           [2117, -47.57], [2128, -48.18], [2138, -48.73], [2149, -49.23], [2159, -49.67], [2170, -50.05], [2180, -50.36], [2191, -50.62],
           [2202, -50.81], [2212, -50.94], [2223, -51], [2233, -51], [2244, -50.93], [2254, -50.8], [2265, -50.61], [2276, -50.35],
           [2286, -50.04], [2297, -49.66], [2307, -49.23], [2318, -48.75], [2328, -48.2], [2339, -47.61], [2350, -46.97], [2360, -46.29],
           [2371, -45.56], [2392, -43.98], [2402, -43.14], [2413, -42.26], [2434, -40.44], [2455, -38.53], [2476, -36.56], [2519, -32.56],
           [2540, -30.58], [2561, -28.66], [2582, -26.82], [2593, -25.93], [2614, -24.25], [2635, -22.71], [2656, -21.33], [2667, -20.7],
           [2677, -20.12], [2688, -19.59], [2698, -19.11], [2709, -18.68], [2720, -18.31], [2730, -17.99], [2741, -17.73], [2751, -17.52],
           [2762, -17.37], [2772, -17.29], [2783, -17.26], [2794, -17.29], [2804, -17.38], [2815, -17.53], [2825, -17.74], [2836, -18.01],
           [2846, -18.34], [2857, -18.73], [2868, -19.17], [2878, -19.67], [2889, -20.22], [2899, -20.82], [2910, -21.48], [2931, -22.92],
           [2942, -23.71], [2963, -25.41], [2973, -26.31], [2984, -27.24], [2994, -28.2], [3016, -30.18], [3037, -32.23], [3089, -37.44],
           [3100, -38.46]]
---

## Findings

**The entry's orbit and its dark companion hold up. The one loose end, a LAMOST speed 9.8 km/s away from the orbit, is an error of the LAMOST plate and not of the star. A single normal star is excluded more firmly than the entry says, also for a light giant. A pair of Sun-like stars is still possible, so this is not yet a neutron star or a black hole.**

| | Entry | This check |
|---|---|---|
| Period (days) | 1093.8 ± 3.2 | 1093 (1089 to 1098), from the speeds alone |
| Swing of the giant (km/s) | 16.56 ± 0.44 | 16.60 ± 0.22 |
| Mass function (Suns) | 0.5148 | 0.518 |
| Companion, for a giant of 1.91 Suns | 2.07 | 2.08 |
| LAMOST speed (km/s) | −29.6 | −16.8 ± 3 after the plate error is removed |
| Orbit on that night (km/s) | −19.8 | −19.8 ± 0.5 |
| Blue light of an A2 star, expected | 0.41 of the giant at 4305 Å | about 1.5 of the giant in B |
| Blue light of an A2 star, seen | none | −0.002 ± 0.008 |

We made the orbit ourselves, from 29 Gaia speeds and 74 Gaia passes over the star.

### The LAMOST speed

LAMOST took many stars at once on that plate. 115 of them have a Gaia speed. Among these, 65 other cool stars read low by 8.8 km/s in the middle. The error runs with fibre number: about 1 km/s at fibres 1 to 50, and 12 to 13 km/s at fibres 100 to 200. The target sat on fibre 178.

We took the error from the stars on nearby fibres. The target then moves at −16.8 km/s. The same recipe gets the other stars right within about 3 km/s. So the star is 1.0 error bars from the orbit.

We also measured the speeds ourselves in four pieces of the spectrum. They give −16.3 to −19.0 km/s with the same correction, each within 3 to 5 km/s. The entry put the gap down to normal LAMOST scatter of 6 km/s. The real cause is a shift that most stars on the plate share.

### The light of a companion

We built the giant's blue spectrum (3900 to 4600 Å) from 18 other cool giants: the entry's 12 and 6 from the same plate. Then we asked how much light of a real A, F or G star can be added.

The entry compared two blackbodies. Cool giants are much fainter in blue than a blackbody, so we used the measured B brightness of the star (14.10). The test becomes stronger.

| Giant (Suns) | Companion (Suns) | Blue light expected | Seen | Error bars apart |
|---|---|---|---|---|
| 0.6 | 1.24 | 0.09 | −0.008 ± 0.027 | 3.5 |
| 0.8 | 1.40 | 0.16 | −0.006 ± 0.023 | 7.1 |
| 1.0 | 1.54 | 0.27 | −0.005 ± 0.021 | 13 |
| 1.5 | 1.85 | 0.70 | −0.002 ± 0.010 | over 50 |
| 1.91 | 2.08 | 1.5 | −0.002 ± 0.008 | over 50 |

The entry ruled out a normal star of 1.96 to 2.07 Suns only. This table closes the gap for light giants. Any normal star above about 1.2 to 1.3 Suns should have shown up. So if the companion is a pair of normal stars, and the giant has 1.91 Suns, both must weigh about 0.8 to 1.3 Suns.

### The size of the light path

Light from a companion would shrink the path that Gaia sees. With Gaia's own parallax correction for this star (0.048 mas), the best fit is exactly the path for a dark companion. The companion gives −0.008 ± 0.021 of the light in G. Without the correction the same fit is worse by 13 in chi-square. A single normal star of 2.08 Suns would give about 0.23.

The entry's upper limit of 0.030 is Gaia's one-sigma bound, not a firm limit. Our error is similar.

## Controls

- **Other giants.** Each of the 18 giants went through the same light test, with itself left out. For an A2 star they scatter by 0.008, and the largest false reading is 0.021. For an F5 star it is 0.024 and 0.062.
- **Planted stars.** An A, F or G star added at 0.10 comes back as 0.098 to 0.099. Planted in the target itself, it comes back as 0.098 to 0.101.
- **Wrong type of star.** If we plant one type and look for another, 0.10 comes back as 0.06 to 0.15. This does not change the result for A stars. Near the limit of 1.2 to 1.3 Suns it matters a little.
- **Number of patterns.** We let the giant pattern vary in 0, 2, 3 or 5 ways. We quote 3. The target never shows light of a second star in any of them.
- **Plate recipe.** We tested it on every cool star of the plate, each time leaving that star out.

## Tests that did not settle anything

- **Two stars of 1.04 Suns.** They would give 0.07 of the blue light. We see −0.005 ± 0.039. That is 2.0 error bars, or 1.6 without the parallax correction. We cannot exclude them, as the entry also says.
- **Mass of the giant.** With a radius of about 21 Suns, Gaia's surface gravity gives 0.9 Suns and LAMOST's gives 3.3. So the 1.91 Suns are uncertain, and with them the 2.07 Suns of the companion.

## Limits

- We used the same Gaia data and the same LAMOST spectrum as the entry. Only the method and the plate stars are new.
- The LAMOST speed is a weak test of the orbit, because its error is still 3 km/s.
- The brightness of normal stars comes from a standard table, for stars of average age and make-up.
- A white dwarf with a normal star below about 1.2 Suns, or two white dwarfs, also fit all our tests.

## Next steps

- One sharp blue spectrum (resolution 20,000 or more) could show the lines of two Sun-like stars at a few percent of the light.
- A better mass for the giant, from a sharp spectrum or from its pulsations, would fix the companion's mass.
- Anyone who uses LAMOST speeds from this plate (HD200108N143123V01, spectrograph 11) should correct them by fibre first.
