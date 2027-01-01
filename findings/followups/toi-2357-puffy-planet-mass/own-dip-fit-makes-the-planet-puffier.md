---
parent: toi-2357-puffy-planet-mass
id: own-dip-fit-makes-the-planet-puffier
title: "Our own fit of 17 dips confirms TOI-2357.01 and makes it a little puffier"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Own TESS and HARPS measurements confirm the mass (59 Earths) and the 7.09-day period. Using the density of the star, the planet crosses off-centre and is about 12.6 to 12.9 Earths wide, not 11.95. The dips alone cannot tell the two sizes apart."
reproduce:
  command: cd findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/chart.csv
      label: The numbers in the chart
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/run.sh
      label: "Runs every test"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/clock.py
      label: "Sun correction for the star"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/lc.py
      label: "Own TESS light"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/lc.txt
      label: "Its output"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/fit.py
      label: "Joint fit of the dips"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/fit_star.txt
      label: "Output: star density used"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/fit_wide.txt
      label: "Output: wider aperture"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/fit_free.txt
      label: "Output: dips alone"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/robust.py
      label: "Other choices and planted dips"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/robust.txt
      label: "Its output"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/checks.py
      label: "Odd and even, times, place on the sky"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/checks.txt
      label: "Its output"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/own.py
      label: "Own speeds from the spectra"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/own.txt
      label: "Its output"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/own.csv
      label: "The speeds, also in three colours"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/ca.py
      label: "Calcium and H alpha"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/ca.csv
      label: "Its table"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/rv.py
      label: "Tests of the speeds"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/rv.txt
      label: "Its output"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/mass.py
      label: "Radius, mass and density"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/mass.txt
      label: "Its output"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/fold.py
      label: "Plot data and next dip"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/fold.txt
      label: "Its output"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/p_fold.csv
      label: "Plot: folded light"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/p_ours.csv
      label: "Plot: our fit"
    - path: findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/p_entry.csv
      label: "Plot: size of the entry"
  data_inputs: "TESS full-frame cutouts (MAST), HARPS spectra (ESO Science Archive), star values of the entry and of Gaia DR3"
evidence:
  - label: "Swing of the star"
    value: "K 16.6 +- 1.7 m/s from our own speeds"
  - label: "Planet radius"
    value: "12.9 (12.3 to 13.4) Earths; 12.6 (12.0 to 13.1) in a wider aperture"
  - label: "Density"
    value: "0.15 (0.13 to 0.18) g/cm3; 0.17 (0.14 to 0.20) in a wider aperture"
  - label: "14.18 days"
    value: "ruled out: gain 0.1 against 20.3"
  - label: "Planted dips of the entry size"
    value: "0 of 16 came back as wide as the real ones"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/toi-2357-puffy-planet-mass/code/own-dip-fit-makes-the-planet-puffier/chart.csv", "x": "x", "y": ["s1"], "line": ["s2", "s3"]}
    mode: "scatter"
    x_label: "Hours from the middle of the dip"
    y_label: "Light of the star (%)"
    series:
      - label: "TESS, four sectors, 15-minute averages"
        style: points
        points:
          [[-4.875, 99.9811], [-4.625, 100.0003], [-4.375, 99.9918], [-4.125, 100.008], [-3.875, 100.0437], [-3.625, 99.9818], [-3.375, 100.0106], [-3.125, 99.9859],
           [-2.875, 99.9875], [-2.625, 100.0194], [-2.375, 100.0184], [-2.125, 99.9891], [-1.875, 99.954], [-1.625, 99.9767], [-1.375, 99.8273], [-1.125, 99.5422],
           [-0.875, 99.4981], [-0.625, 99.4187], [-0.375, 99.449], [-0.125, 99.4146], [0.125, 99.4625], [0.375, 99.434], [0.625, 99.4571], [0.875, 99.511],
           [1.125, 99.5719], [1.375, 99.8003], [1.625, 99.9647], [1.875, 100.0072], [2.125, 99.9576], [2.375, 100.0171], [2.625, 100.0119], [2.875, 100.0656],
           [3.125, 100.0221], [3.375, 100.0241], [3.625, 99.9564], [3.875, 100.02], [4.125, 99.9907], [4.375, 99.977], [4.625, 99.9865], [4.875, 100.0029]]
      - label: "Our fit"
        style: line
        points:
          [[-5, 100], [-1.75, 100], [-1.688, 99.9981], [-1.625, 99.9848], [-1.562, 99.9553], [-1.5, 99.9109], [-1.438, 99.8583], [-1.375, 99.801],
           [-1.312, 99.742], [-1.25, 99.6839], [-1.188, 99.6291], [-1.125, 99.5801], [-1.062, 99.5408], [-1, 99.5145], [-0.938, 99.4987], [-0.875, 99.4878],
           [-0.812, 99.4787], [-0.75, 99.4711], [-0.688, 99.4643], [-0.625, 99.4586], [-0.562, 99.4538], [-0.438, 99.446], [-0.375, 99.4428], [-0.312, 99.4403],
           [-0.188, 99.4369], [-0.062, 99.4353], [0, 99.4351], [0.125, 99.4359], [0.188, 99.4369], [0.312, 99.4403], [0.375, 99.4428], [0.438, 99.446],
           [0.562, 99.4538], [0.625, 99.4586], [0.688, 99.4643], [0.75, 99.4711], [0.812, 99.4787], [0.875, 99.4878], [0.938, 99.4987], [1, 99.5145],
           [1.062, 99.5408], [1.125, 99.5801], [1.188, 99.6291], [1.25, 99.6839], [1.312, 99.742], [1.375, 99.801], [1.438, 99.8583], [1.5, 99.9109],
           [1.562, 99.9553], [1.625, 99.9848], [1.688, 99.9981], [1.75, 100], [5, 100]]
      - label: "Same path, size of the entry"
        style: line
        points:
          [[-5, 100], [-1.75, 100], [-1.688, 99.9995], [-1.625, 99.9911], [-1.562, 99.9686], [-1.5, 99.9302], [-1.438, 99.8829], [-1.375, 99.8305],
           [-1.312, 99.7765], [-1.25, 99.7233], [-1.188, 99.6737], [-1.125, 99.6305], [-1.062, 99.5988], [-1, 99.5789], [-0.938, 99.5671], [-0.875, 99.5579],
           [-0.812, 99.5502], [-0.75, 99.5437], [-0.688, 99.538], [-0.625, 99.5332], [-0.562, 99.529], [-0.5, 99.5254], [-0.438, 99.5223], [-0.312, 99.5176],
           [-0.188, 99.5146], [-0.125, 99.5137], [0, 99.5129], [0.062, 99.5131], [0.188, 99.5146], [0.312, 99.5176], [0.438, 99.5223], [0.5, 99.5254],
           [0.562, 99.529], [0.625, 99.5332], [0.688, 99.538], [0.75, 99.5437], [0.812, 99.5502], [0.875, 99.5579], [0.938, 99.5671], [1, 99.5789],
           [1.062, 99.5988], [1.125, 99.6305], [1.188, 99.6737], [1.25, 99.7233], [1.312, 99.7765], [1.375, 99.8305], [1.438, 99.8829], [1.5, 99.9302],
           [1.562, 99.9686], [1.625, 99.9911], [1.688, 99.9995], [1.75, 100], [5, 100]]
---

## Findings

**TOI-2357.01 passes the test that the entry asked for. We fitted the TESS dips ourselves and measured our own speeds from the spectra. The mass and the 7.09-day period hold up. The planet is probably a little wider than listed, about 12.6 to 12.9 Earths instead of 11.95, so it is even puffier.**

| | Our result | The entry |
|---|---|---|
| Star's swing, K | 16.6 ± 1.7 m/s (18.1 ± 2.0 if both seasons share one level) | 16.4 ± 1.5 |
| Mass | 59 (53 to 66) Earths | 58 (52 to 64) |
| Radius | 12.9 (12.3 to 13.4) Earths; 12.6 (12.0 to 13.1) in a wider aperture | 11.95 ± 0.59 |
| Density | 0.15 (0.13 to 0.18) g/cm³; 0.17 (0.14 to 0.20) in a wider aperture | 0.19 (0.16 to 0.22) |
| Period | 7.092500 ± 0.000005 days | 7.092488 |

We used the star of the entry (1.54 Suns wide, 1.29 Suns heavy). With the Gaia DR3 star (1.51 Suns wide), the radius is 12.6 Earths, or 12.3 in the wider aperture.

### Our own fit of the dips

We made our own light curves from five TESS sectors (10, 37, 64, 101 and 102). They show 17 dips.

- **Off-centre path.** The dips last 3.3 hours. With the star's density from the entry, the planet crosses 82% of the way from the centre of the star to its edge. The edge is dimmer, so the planet must be wider to hide the same light.
- **Size ratio.** The planet is 0.0766 ± 0.0011 times as wide as the star (0.0747 ± 0.0015 in the wider aperture). The entry's numbers mean 0.0711.
- **Planted dips.** We added dips with a ratio of 0.0711 at 16 empty places and fitted them the same way. They came back at 0.0715 ± 0.0013, and none reached 0.0747. So our method does not make planets look wider.
- **Other choices.** Twelve mixes of aperture, trend and window give 0.0742 to 0.0770. Leaving out any one sector gives 0.0765 to 0.0769.

### Is the period really 7.09 days?

Yes. The public note warned of 14.18 days.

- At 14.18 days our speeds show nothing: the fit gains 0.1 in log-likelihood, against 20.3 at 7.09 days.
- Nine even dips and eight odd dips are equally deep: 5,430 ± 140 and 5,720 ± 150 parts per million (ratio squared).
- With no period given, our speeds pick 7.099 days as the best.

### Is it a planet of this star?

- **Right star.** The lost light sits within 1″ of the star, in the average of five sectors. The nearest Gaia star brighter than magnitude 19 is 43″ away.
- **No second dip.** Half an orbit later we find −90 ± 140 parts per million, so nothing.
- **Shuffled speeds.** None of 4,000 shuffled sets fits as well (best gain 8.5, real 20.3).
- **Quiet star.** Calcium, H alpha, line shape and line width show no beat at 7.09 days and no link with the speed (p from 0.21 to 0.80).
- **Both seasons agree:** 17.4 ± 2.1 and 16.3 ± 2.2 m/s.
- **Steady clock.** The 17 dip times fit one steady period (chi-square 11.8 for 15).

## Tests that did not settle anything

- **Dips alone.** Without the star's density, the path is poorly known (0.45 to 0.77). The ratio is then 0.0734 (0.0702 to 0.0754), and the radius 12.3 (11.6 to 12.9) Earths. That agrees with both values, so the larger radius depends on the star's density.
- **Colour.** The swing is 18.9 ± 2.6 m/s in blue, 20.3 ± 2.4 in the middle and 11.1 ± 4.1 in red. Red is lower, but only by 1.6 to 1.9 sigma, and our red speeds are noisy.
- **Orbit shape.** A round orbit fits well. We can only say that the stretch (eccentricity) is below 0.23 (95%).

## Limits

- The speeds come from the same 30 spectra as the entry's. Our method is different, but the data are not.
- Our speeds have about 6 m/s of extra noise that we cannot explain. They also show a step of 9 ± 2.5 m/s between the two seasons. In the entry's speeds the step is only 3.6 ± 2.3 m/s, so it is probably from our method.
- Our radius and the entry's differ by less than their errors. Most of that error comes from the star's size, which we did not measure.
- We assumed a round orbit when we used the star's density.
- We first ran the dip fit with chains that were too short. The numbers here are from longer chains that agree with each other.

## Next steps

- The next dip should be centred on 2 January 2027 at 08:03 UTC (± 2.4 minutes, time as seen from the Sun). The TOI list gives a time 6.7 ± 7.2 minutes earlier.
- A sharper light curve from a larger telescope would measure the path, and so the radius, without the star's density.
