---
parent: hd-108236-b-c-same-mass
id: own-speeds-confirm-the-equal-masses
title: "HD 108236 b and c: our own speeds confirm the equal masses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "We measured the HARPS and ESPRESSO spectra again with our own code. Both planets show up even without using the transits, and weigh 4.8 and 5.1 Earths. The gap between the two spectrographs for planet c shrinks to a normal size."
reproduce:
  command: cd findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/chart.csv
      label: The numbers in the chart
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/dl.sh
      label: "Fetches the spectra"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/own.py
      label: "Own speeds from the spectra"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/own_h.csv
      label: "Own HARPS speeds"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/own_e.csv
      label: "Own ESPRESSO speeds"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/own_h.txt
      label: "Output, HARPS"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/own_e.txt
      label: "Output, ESPRESSO"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/gp.py
      label: "Spot model and planets"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/fit.py
      label: "Main fit and variants"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/fit.txt
      label: "Output"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/fit.csv
      label: "Table of all fits"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/wrong.py
      label: "Wrong orbits, free search, planted planets"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/wrong.txt
      label: "Output"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/size.py
      label: "Masses and densities"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/size.txt
      label: "Output"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/act.py
      label: "Line width and calcium, each spectrograph"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/act.txt
      label: "Output"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/act2.py
      label: "Line width and calcium together"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/act2.txt
      label: "Output"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/years.py
      label: "Seasons and made-up data"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/years.txt
      label: "Output"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/nospot.py
      label: "Search without a spot model"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/nospot.txt
      label: "Output"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/plot.py
      label: "Makes the chart data"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/p_b.csv
      label: "Plot: planet b"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/p_bfit.csv
      label: "Plot: its orbit"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/p_c.csv
      label: "Plot: planet c"
    - path: findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/p_cfit.csv
      label: "Plot: its orbit"
  data_inputs: "HARPS and ESPRESSO spectra (ESO Science Archive); PFS speeds of Teske et al. 2021 (VizieR)"
evidence:
  - label: "Swing of the star from b and c"
    value: "2.15 ± 0.16 and 1.94 ± 0.19 m/s (entry: 2.10 and 1.83)"
  - label: "Masses"
    value: "4.8 ± 0.4 and 5.1 ± 0.5 Earths"
  - label: "Free search, transits not used"
    value: "3.7945 and 6.2026 days, on the transit clock"
  - label: "Wrong orbits that do as well"
    value: "0 of 9,000 for each planet"
  - label: "Planet d"
    value: "a hint only, 2.5 ± 0.9 Earths"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/hd-108236-b-c-same-mass/code/own-speeds-confirm-the-equal-masses/chart.csv", "x": "x", "y": ["s1", "s3"], "line": ["s2", "s4"]}
    mode: "scatter"
    x_label: "Part of an orbit since the transit"
    y_label: "Speed of the star (m/s)"
    series:
      - label: "Planet b"
        style: points
        points:
          [[-0.45, 0.8], [-0.353, 1.43], [-0.255, 2.26], [-0.148, 1.72], [-0.057, 0.83], [0.047, -0.5], [0.145, -1.62], [0.255, -2.31],
           [0.343, -1.91], [0.445, -0.72]]
      - label: "Planet c"
        style: points
        points:
          [[-0.465, 0.21], [-0.345, 1.78], [-0.233, 1.69], [-0.154, 1.79], [-0.037, 0.47], [0.041, -0.73], [0.16, -1.58], [0.246, -1.7],
           [0.341, -1.34], [0.449, -1.31]]
      - label: "Orbit of b"
        style: line
        points:
          [[-0.5, 0], [-0.475, 0.336], [-0.45, 0.664], [-0.425, 0.976], [-0.4, 1.263], [-0.375, 1.519], [-0.35, 1.738], [-0.325, 1.915],
           [-0.3, 2.044], [-0.275, 2.122], [-0.25, 2.149], [-0.225, 2.122], [-0.2, 2.044], [-0.175, 1.915], [-0.15, 1.738], [-0.125, 1.519],
           [-0.1, 1.263], [-0.075, 0.976], [-0.05, 0.664], [-0.025, 0.336], [0.025, -0.336], [0.05, -0.664], [0.075, -0.976], [0.1, -1.263],
           [0.125, -1.519], [0.15, -1.738], [0.175, -1.915], [0.2, -2.044], [0.225, -2.122], [0.25, -2.149], [0.275, -2.122], [0.3, -2.044],
           [0.325, -1.915], [0.35, -1.738], [0.375, -1.519], [0.4, -1.263], [0.425, -0.976], [0.45, -0.664], [0.475, -0.336], [0.5, 0]]
      - label: "Orbit of c"
        style: line
        points:
          [[-0.5, 0], [-0.475, 0.303], [-0.45, 0.599], [-0.425, 0.879], [-0.4, 1.138], [-0.375, 1.37], [-0.35, 1.567], [-0.325, 1.726],
           [-0.3, 1.842], [-0.275, 1.913], [-0.25, 1.937], [-0.225, 1.913], [-0.2, 1.842], [-0.175, 1.726], [-0.15, 1.567], [-0.125, 1.37],
           [-0.1, 1.138], [-0.075, 0.879], [-0.05, 0.599], [-0.025, 0.303], [0.025, -0.303], [0.05, -0.599], [0.075, -0.879], [0.1, -1.138],
           [0.125, -1.37], [0.15, -1.567], [0.175, -1.726], [0.2, -1.842], [0.225, -1.913], [0.25, -1.937], [0.275, -1.913], [0.3, -1.842],
           [0.325, -1.726], [0.35, -1.567], [0.375, -1.37], [0.4, -1.138], [0.425, -0.879], [0.45, -0.599], [0.475, -0.303], [0.5, 0]]
---

## Findings

**The result holds. We measured our own speeds from the public HARPS and ESPRESSO spectra, with our own code and our own spot model. Both planets show up at the right period and at the right moment, and they weigh the same within the errors: 4.8 and 5.1 Earths.**

| | Entry | This check |
|---|---|---|
| Swing from b (m/s) | 2.10 ± 0.16 | 2.15 ± 0.16 |
| Swing from c (m/s) | 1.83 ± 0.22 | 1.94 ± 0.19 |
| Mass of b (Earths) | 4.67 ± 0.40 | 4.8 ± 0.4 |
| Mass of c (Earths) | 4.78 ± 0.62 | 5.1 ± 0.5 |
| Density of b (g/cm³) | 6.4 ± 0.6 | 6.6 ± 0.7 |
| Density of c (g/cm³) | 2.8 ± 0.4 | 2.9 ± 0.3 |
| c too large for pure rock | 8 sigma | 8.6 sigma |

The mass of c divided by the mass of b is 1.06 (95% range 0.83 to 1.35). So "the same" means the same to within about a third.

### Found without using the transits

The entry's rule about random transit times failed, and its authors replaced it after seeing the data. So we ran a different test. We let the computer search all periods from 2 to 15 days, with any timing.

| | Transit period | Best period in the speeds | Swing against the transit clock |
|---|---|---|---|
| b | 3.7960 d | 3.7945 d (first place) | 0.005 ± 0.012 of an orbit off |
| c | 6.2034 d | 6.2026 d (second place; first once b is in the model) | 0.008 ± 0.015 of an orbit off |

HARPS alone also finds both: 3.794 days comes first, and 6.196 days is just ahead of a side peak of b for second place.

### HARPS and ESPRESSO no longer disagree on planet c

The entry names this as a weak point (2.1 sigma). With our speeds the gap is smaller.

| Data | Nights | b (m/s) | c (m/s) |
|---|---|---|---|
| HARPS alone | 131 | 2.37 ± 0.22 | 1.81 ± 0.25 |
| ESPRESSO alone | 48 | 2.07 ± 0.41 | 2.43 ± 0.54 |
| PFS alone (published speeds) | 33 | 1.88 ± 0.29 | 2.01 ± 0.45 |
| First part, second part | 88, 124 | 2.10, 2.24 | 1.75, 2.14 |
| Blue light only | 179 | 2.23 ± 0.21 | 1.80 ± 0.22 |
| Red light only | 179 | 2.46 ± 0.35 | 2.29 ± 0.37 |

HARPS and ESPRESSO now differ by 0.62 m/s for c. In 270 made-up data sets with the same planet in both, the difference scatters by 0.58 m/s. So this is normal.

## Controls

- **Wrong orbits.** We tried 9,000 wrong orbits for each planet, with periods up to about 18% away. None did as well as the real one (13.7 sigma for b, 10.8 for c; the best wrong ones reached 10.3 and 7.7).
- **Planted planets.** We removed both planets and planted others with swings of 1.8 and 2.1 m/s. We got back 1.80 and 2.10 on average, with a scatter of 0.21 (claimed error 0.19).
- **Spots.** Spots change the width of the star's lines and its calcium light. With both spectrographs together, neither number moves with planet b or c (1.9 sigma at most). The star turns in about 22 days.
- **Our speeds.** They match the ESPRESSO pipeline's to 0.4 m/s within each year.

## Tests that did not settle anything

- **Planet d.** We get a swing of 0.73 ± 0.26 m/s, or 2.5 ± 0.9 Earths. Only 35 of 9,000 wrong orbits do as well. That is a hint, not a detection. Our 95% limits are 4.0, 8.7 and 5.3 Earths for d, e and f, close to the entry's 4.5, 8.9 and 5.4.
- **Line width in ESPRESSO alone** leans 2.8 sigma at planet b's period, and about 1% of wrong orbits do that too. The pipeline's own width shows only 0.9 sigma, and the lean goes away when HARPS is added. We think it is chance.
- **ESPRESSO with the spot numbers in the fit** gives a weaker b, 1.40 ± 0.56 m/s. That is within the errors, but ESPRESSO alone is not enough to weigh b well.
- **No spot model.** Then b still comes first, but c comes only fourth, just as the entry says. With b in the model, c comes first.

## Limits

- These are the same spectra and the same PFS speeds as in the entry. We test the analysis, not new data.
- We took the periods, transit times, planet sizes and star mass from published papers. We did not measure the sizes again, so the densities rest on them.
- We assumed round orbits.
- ESPRESSO has one zero point for 2020 and another for 2024, because its pipeline speeds jump by about 45 m/s between them. We chose this after seeing the jump. With one zero point the swings are 2.17 and 1.93 m/s, so it does not matter.
- We left out one very noisy HARPS spectrum and three long ESPRESSO files from 2023 and 2025. Those three have another format, and our code cannot measure good speeds from them.
- The free search and the wrong-orbit test hold the spot numbers fixed. Those numbers come from the fit with the planets at their transit times, and d, e and f stay in the model. So the free search is not fully blind.

## Next steps

- More HARPS or ESPRESSO nights would settle planet d. It is 2.5 Earths wide, so a mass near 2.5 Earths would make it very puffy.
- Two of the three long ESPRESSO files (3.8 and 5.9 hours) look like many exposures added up. The single exposures, if public, could add more speeds.
