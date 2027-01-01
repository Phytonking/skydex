---
parent: toi-1943-hot-neptune-mass
id: own-dips-and-speeds-confirm-the-planet
title: "Our own dips and speeds confirm TOI-1943.01, a hot Neptune of 15 Earth masses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "109 TESS dips and 29 HARPS spectra, measured again, give 3.19 Earths wide and 15.1 Earths heavy. The swing is equal in blue and red light, and the dips come from the main star, not from its companion. A hint of a stretched orbit is not settled."
reproduce:
  command: cd findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/chart.csv
      label: The numbers in the chart
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/run.sh
      label: "Runs every test"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/clock.py
      label: "Sun correction for the star"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/lc.py
      label: "Own TESS light"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/lc.txt
      label: "Its output"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/stars.csv
      label: "Gaia DR4 stars in the field"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/share.py
      label: "Light of each star"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/share.txt
      label: "Its output"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/share.csv
      label: "Its table"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/fit.py
      label: "Joint fit of the dips"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/fit_free.txt
      label: "Output: dips alone"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/fit_star.txt
      label: "Output: star density used"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/robust.py
      label: "Other choices and planted dips"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/robust.txt
      label: "Its output"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/checks.py
      label: "Times, mid-orbit, which star"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/checks.txt
      label: "Its output"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/parity.py
      label: "Even and odd dips"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/parity.txt
      label: "Its output"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/own.py
      label: "Own speeds from the spectra"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/own.txt
      label: "Its output"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/own.csv
      label: "The speeds, also in three colours"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/ca.py
      label: "Calcium and H alpha"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/ca.csv
      label: "Its table"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/rv.py
      label: "Tests of the speeds"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/rv.txt
      label: "Its output"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/ecc.py
      label: "Stretched orbit"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/ecc.txt
      label: "Its output"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/spin.py
      label: "Beat of calcium and H alpha"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/spin.txt
      label: "Its output"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/mass.py
      label: "Radius, mass and density"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/mass.txt
      label: "Its output"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/fold.py
      label: "Plot data"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/p_fold.csv
      label: "Plot: folded light"
    - path: findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/p_ours.csv
      label: "Plot: our fit"
  data_inputs: "TESS full-frame cutouts (MAST), HARPS spectra (ESO Science Archive), Gaia DR4 and DR3, star mass of the entry"
evidence:
  - label: "Swing of the star"
    value: "K 8.3 +- 0.4 m/s; blue 8.2, middle 8.1, red 8.6"
  - label: "Planet radius"
    value: "3.19 +- 0.14 Earths, light of other stars taken off"
  - label: "Density"
    value: "2.6 (2.2 to 3.0) g/cm3"
  - label: "Planted dips"
    value: "0.0303 came back as 0.0302 +- 0.0009"
  - label: "Even minus odd dips"
    value: "56 +- 65 parts per million"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/toi-1943-hot-neptune-mass/code/own-dips-and-speeds-confirm-the-planet/chart.csv", "x": "x", "y": ["s1"], "line": ["s2"]}
    mode: "scatter"
    x_label: "Hours from the middle of the dip"
    y_label: "Light of TOI-1943 alone (%)"
    series:
      - label: "TESS, seven sectors, 15-minute averages"
        style: points
        points:
          [[-3.875, 100.00831], [-3.625, 99.9976], [-3.375, 100.00233], [-3.125, 99.99493], [-2.875, 99.99425], [-2.625, 99.99675], [-2.375, 99.9917], [-2.125, 100.00014],
           [-1.875, 100.01079], [-1.625, 100.00606], [-1.375, 99.99861], [-1.125, 99.999], [-0.875, 99.93667], [-0.625, 99.89921], [-0.375, 99.89613], [-0.125, 99.89805],
           [0.125, 99.90755], [0.375, 99.90348], [0.625, 99.89868], [0.875, 99.95268], [1.125, 99.9866], [1.375, 99.99973], [1.625, 100.00527], [1.875, 100.00877],
           [2.125, 99.9997], [2.375, 100.00183], [2.625, 100.00206], [2.875, 100.00075], [3.125, 100.00178], [3.375, 99.99943], [3.625, 99.99928], [3.875, 99.99554]]
      - label: "Our fit"
        style: line
        points:
          [[-4, 100], [-1.05, 100], [-1, 99.99425], [-0.95, 99.9753], [-0.9, 99.9532], [-0.85, 99.93162], [-0.8, 99.9218], [-0.75, 99.9167],
           [-0.7, 99.91291], [-0.65, 99.90986], [-0.6, 99.90734], [-0.55, 99.90524], [-0.5, 99.9035], [-0.45, 99.902], [-0.4, 99.90075], [-0.35, 99.89971],
           [-0.3, 99.89885], [-0.25, 99.89814], [-0.2, 99.89759], [-0.15, 99.89716], [-0.1, 99.89685], [-0.05, 99.89666], [0, 99.89659], [0.05, 99.89666],
           [0.1, 99.89685], [0.15, 99.89716], [0.2, 99.89759], [0.25, 99.89814], [0.3, 99.89885], [0.35, 99.89971], [0.4, 99.90075], [0.45, 99.902],
           [0.5, 99.9035], [0.55, 99.90524], [0.6, 99.90734], [0.65, 99.90986], [0.7, 99.91291], [0.75, 99.9167], [0.8, 99.9218], [0.85, 99.93162],
           [0.9, 99.9532], [0.95, 99.9753], [1, 99.99425], [1.05, 100], [4, 100]]
---

## Findings

**TOI-1943.01 holds up. We measured the dips and the speeds ourselves, and got nearly the same planet: 3.2 Earths wide and 15 Earths heavy. The dips and the speeds both come from the main star, not from its faint companion.**

| | Our result | The entry |
|---|---|---|
| Star's swing, K | 8.3 ± 0.4 m/s | 8.6 ± 0.5 |
| Mass (star of 0.95 ± 0.09 Suns) | 15.1 (13.9 to 16.3) Earths | 15.5 (14.2 to 16.9) |
| Radius (star 0.964 ± 0.03 Suns wide, Gaia DR3) | 3.19 ± 0.14 Earths | 3.28 ± 0.17 |
| Density | 2.6 (2.2 to 3.0) g/cm³ | 2.4 (2.0 to 2.9) |
| Period | 1.742570 ± 0.000001 days | 1.742573 |

The entry took its radius from the public TESS list. This is a separate fit of the dips.

### The dips

We made our own light curves from eight TESS sectors (11, 37, 38, 64, 65, 99, 100 and 101). They cover 109 dips.

- **Other stars.** This is a crowded field. Other stars give 9% to 17% of the light in our small aperture, and we took that off. Without this step the planet would look 6% too small.
- **Size ratio.** The planet is 0.0303 ± 0.0009 times as wide as the star.
- **Planted dips.** Dips with a ratio of 0.0303, added at 16 empty places, came back at 0.0302 ± 0.0009.
- **Other choices.** Four other trends and windows, and leaving out any one sector, give 0.0299 to 0.0309.
- **Even and odd dips** are equally deep: the difference is 56 ± 65 parts per million. So the period is not twice as long.
- **Star size.** The dips alone give a star density of 1.2 (0.7 to 1.6) Suns. The catalogue values give 1.06, so they agree.

### The speeds

We measured our own speeds from all 29 HARPS spectra.

| Light used | Swing (m/s) |
|---|---|
| All | 8.3 ± 0.4 |
| Blue | 8.2 ± 0.7 |
| Middle | 8.1 ± 0.8 |
| Red | 8.6 ± 0.8 |

- An equal swing in all colours is what a planet should give. Spots usually pull harder on blue light.
- None of 4,000 shuffled sets fits as well (best gain 8.4, real 38.6).
- With no period given, the best period is 1.743 days.
- Calcium, H alpha, line shape and line width show no link with the speed (p from 0.24 to 0.86) and no beat at 1.74 days.

### Which star has the planet?

Gaia DR4 shows that the star 3.6″ away has nearly the same distance and motion as TOI-1943, so the two belong together. It is a faint red star that gives only 3% of the light.

- The lost light sits 0.8″ ± 0.7″ from the middle of all the light. The companion is 3.6″ away, so it does not fit.
- The HARPS speeds of the main star follow the dips. The companion is too far away to enter the fibre.

## Tests that did not settle anything

- **A stretched orbit?** Our speeds fit better with a slightly stretched orbit (about 0.15, gain 5.2). Only 3 of 600 made-up round orbits do that by chance. But the gain is strong only in blue light. It is missing in the middle colours, and it is small in the entry's speeds (2.2 and 0.8). So we do not claim it. The dips cannot decide either.
- **Spin of the star.** Calcium and H alpha both have their best beat at 9.8 days. But shuffled nights do as well in 74 and 297 of 300 tries, so this is chance.
- **A dip half an orbit later.** We find 67 ± 34 parts per million, which is only 2 sigma.
- **Wider apertures.** They are noisy in this field. They give 0.0299 and 0.0316, which agrees with the small one. But they also show even dips 203 ± 110 and 214 ± 178 parts per million deeper than odd ones, and up to 268 ± 97 with another trend. The clean small aperture does not show this.

## Limits

- The speeds come from the same 29 spectra as the entry's. Our method is different, but the data are not.
- Most spectra (21 of 29) were taken within 20 days, so slower planets could still hide.
- The mass error comes mostly from the star's mass, which we did not measure. With the Gaia DR3 value (0.86 Suns) the planet weighs 14.2 Earths.
- The light of the other stars comes from their Gaia colours, not from TESS itself.
- We assumed a round orbit in the dip fit.

## Next steps

- About 20 more spectra, spread over the orbit, could show if the orbit is stretched. For a planet so close to its star, that would be a surprise.
- The next dip after this report should be centred on 1 January 2027 at 20:06 UTC (± 2 minutes, time as seen from the Sun).
