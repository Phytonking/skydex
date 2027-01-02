---
parent: tic-845715917-eclipse-characterization
id: gaia-shows-which-star-is-eclipsed
title: "TIC 845715917: Gaia shows which star of the group is eclipsed"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The fading star is TIC 845715917. Gaia caught it at 76% of its light in mid-eclipse, while its neighbour 2 arcseconds away stayed at 99.8% in the same scan. The warning flags on that reading only mark unusual light. The 4.238-day period is right."
reproduce:
  command: cd findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/tap.py
      label: "Gaia archive query"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/near.csv
      label: "Gaia DR4 stars within 45 arcseconds"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/sunclock.py
      label: "Barycentric clock"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/tess.py
      label: "Brightness from TESS images"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/tess.txt
      label: "Output"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/fitt.py
      label: "Eclipse clock and shape"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/fitt.txt
      label: "Output"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/events.py
      label: "Single eclipses"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/events.txt
      label: "Output"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/gaia.py
      label: "Gaia passes against the TESS clock"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/gaia.txt
      label: "Output"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/control.py
      label: "Scan direction, neighbour and wrong clocks"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/control.txt
      label: "Output"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/flags.py
      label: "What the Gaia flag means"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/flags.txt
      label: "Output"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/group.py
      label: "Shared motion"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/group.txt
      label: "Output"
    - path: findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/chart.py
      label: "Chart data"
  data_inputs: "TESS full-frame cutouts, sectors 10, 11, 36, 37, 38, 63, 64, 90 (MAST); Gaia DR4 source table, epoch photometry per pass and per detector, epoch astrometry (ESA)"
evidence:
  - label: "TIC 845715917 in the middle of the main eclipse"
    value: "75.6 +- 0.1% of its light (Gaia, nine detectors)"
  - label: "Brighter neighbour in the same scan"
    value: "99.8 +- 0.1%"
  - label: "Second eclipse in Gaia"
    value: "96.0 +- 0.1% (nine detectors) and 92.5 +- 0.5% (one)"
  - label: "Flag 128 on readings within 4.5% of the usual light"
    value: "0 of 727; above 5%: 38 of 38"
  - label: "Period"
    value: "4.238313 +- 0.000003 d; half and double ruled out"
  - label: "Steadiness of the clock"
    value: "each TESS sector within 3 minutes"
  - label: "Stars in the group"
    value: "three with shared motion, probably at least four in all"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-845715917-eclipse-characterization/code/gaia-shows-which-star-is-eclipsed/chart.csv", "x": "x", "y": ["s2", "s3"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Share of the 4.238-day period"
    y_label: "Light (% of usual)"
    series:
      - label: "TIC 845715917 in Gaia"
        style: points
        points:
          [[-0.2452, 100.01], [-0.2283, 99.17], [-0.2277, 99.85], [-0.2011, 98.84], [-0.2011, 99.91], [-0.1868, 100.1], [-0.1864, 98.75], [-0.1836, 100.1],
           [-0.1748, 100.27], [-0.1291, 99.72], [-0.1163, 101.21], [-0.0907, 100.57], [-0.0541, 100.13], [-0.0335, 98.69], [-0.0026, 75.6], [0.0149, 94.87],
           [0.0195, 96.96], [0.0649, 100.45], [0.0685, 99.12], [0.0824, 100.69], [0.1083, 100.54], [0.1106, 99.29], [0.1234, 99.15], [0.1258, 100.26],
           [0.1281, 98.46], [0.1409, 99.02], [0.1562, 100.17], [0.1748, 100.4], [0.1855, 99.86], [0.1923, 100.94], [0.203, 99.86], [0.203, 96.48],
           [0.2054, 102.33], [0.211, 98.38], [0.2176, 99.57], [0.2205, 98.68], [0.2228, 99.93], [0.2285, 99.37], [0.2417, 101.59], [0.2591, 100.16],
           [0.2704, 99.44], [0.2731, 98.11], [0.2784, 99.46], [0.2905, 98.61], [0.2959, 99.81], [0.3066, 105.24], [0.3095, 100.02], [0.3241, 105.02],
           [0.327, 100.16], [0.3394, 99.28], [0.3426, 102.27], [0.3577, 100.16], [0.381, 98.51], [0.3887, 100.21], [0.3996, 99.89], [0.4075, 100.54],
           [0.4165, 100.56], [0.417, 99.92], [0.4234, 100.48], [0.4335, 100.78], [0.4374, 95.09], [0.4509, 100.6], [0.4579, 99], [0.4649, 100.29],
           [0.4753, 99.59], [0.4789, 100.53], [0.479, 100], [0.4964, 95.95], [0.4971, 92.47], [0.5145, 99.25], [0.5375, 100.38], [0.5481, 100.41],
           [0.5569, 99.87], [0.5573, 100.97], [0.5625, 100.06], [0.5744, 99.98], [0.5747, 99.49], [0.58, 99.99], [0.5915, 100.05], [0.5966, 100.23],
           [0.5998, 98.63], [0.614, 100.03], [0.6173, 98.91], [0.6371, 100.27], [0.6428, 102.78], [0.6944, 98.54], [0.7033, 100.65], [0.7192, 100],
           [0.7208, 100.73], [0.7261, 100.35], [0.7367, 100.16], [0.7435, 100.42]]
      - label: "Neighbour in Gaia, unblended passes"
        style: points
        points:
          [[-0.2452, 99.24], [-0.2283, 99.75], [-0.2277, 100.05], [-0.2011, 99.73], [-0.1923, 91.75], [-0.1868, 99.75], [-0.1864, 99.97], [-0.1748, 99.97],
           [-0.0907, 99.58], [-0.0541, 99.52], [-0.0335, 100.22], [-0.0026, 99.85], [0.0149, 99.97], [0.1234, 100.01], [0.1409, 99.91], [0.1562, 99.64],
           [0.1748, 99.43], [0.1855, 99.69], [0.1923, 99.69], [0.203, 99.78], [0.203, 95.29], [0.2054, 100.11], [0.211, 99.8], [0.2176, 100.2],
           [0.2205, 97.2], [0.2228, 99.67], [0.2285, 99.98], [0.2417, 100.53], [0.2591, 100.26], [0.2704, 100.16], [0.2731, 99.78], [0.2784, 99.93],
           [0.2905, 99.6], [0.2959, 100.02], [0.3066, 99.99], [0.3095, 100.03], [0.3241, 99.69], [0.327, 99.65], [0.3426, 99.81], [0.3577, 100.01],
           [0.3887, 99.92], [0.3996, 98.61], [0.4075, 100.07], [0.4165, 99.98], [0.417, 95.1], [0.4335, 100.14], [0.4509, 99.72], [0.4579, 100.27],
           [0.4753, 100.27], [0.5375, 99.9], [0.5481, 99.34], [0.5569, 99.86], [0.5573, 100.55], [0.5744, 99.8], [0.5747, 100.27], [0.5915, 99.99],
           [0.5966, 98.46], [0.5998, 99.78], [0.614, 100.31], [0.6173, 100.18], [0.6371, 99.02], [0.6428, 99.75], [0.6944, 100.28], [0.7033, 99.84],
           [0.7208, 99.91], [0.7261, 99.95], [0.7435, 100.06]]
      - label: "TESS, scaled to the Gaia depth"
        style: line
        points:
          [[-0.24, 99.84], [-0.22, 99.57], [-0.2, 99.99], [-0.18, 100.18], [-0.16, 99.68], [-0.14, 99.68], [-0.12, 100.14], [-0.1, 99.6],
           [-0.08, 100.15], [-0.06, 99.77], [-0.04, 99.9], [-0.03, 100], [-0.026, 100.26], [-0.022, 100.86], [-0.02, 100.23], [-0.018, 97.95],
           [-0.014, 93.19], [-0.01, 86.68], [-0.006, 79.32], [-0.002, 75.23], [0, 75.16], [0.002, 75.72], [0.006, 80.1], [0.01, 86.31],
           [0.014, 93.26], [0.018, 98.32], [0.02, 98.93], [0.022, 99.34], [0.026, 99.74], [0.03, 100.47], [0.04, 99.61], [0.06, 99.57],
           [0.08, 99.65], [0.1, 100.06], [0.12, 99.98], [0.14, 100.23], [0.16, 99.71], [0.18, 100.07], [0.2, 99.78], [0.22, 99.93],
           [0.24, 100.32], [0.26, 100.09], [0.3, 99.97], [0.32, 99.94], [0.34, 99.97], [0.36, 100.18], [0.38, 100.05], [0.4, 99.67],
           [0.42, 99.9], [0.44, 99.84], [0.46, 99.59], [0.47, 99.11], [0.474, 99.54], [0.478, 99.73], [0.48, 100.41], [0.482, 100.09],
           [0.486, 99.29], [0.49, 96.47], [0.494, 95.08], [0.5, 93.62], [0.502, 94.49], [0.506, 95.24], [0.51, 96.22], [0.514, 98.3],
           [0.518, 99.69], [0.52, 100.24], [0.522, 100.01], [0.526, 100.85], [0.53, 99.37], [0.54, 99.9], [0.56, 99.39], [0.58, 99.95],
           [0.6, 100.12], [0.62, 99.72], [0.64, 99.81], [0.66, 99.62], [0.68, 100.1], [0.7, 99.8], [0.72, 99.94], [0.74, 100]]
---

## Findings

**The star that fades is TIC 845715917. The finding favoured it but could not prove it. Gaia looked at the group during a main eclipse. TIC 845715917 had lost a quarter of its light. Its brighter neighbour, 2.1 arcseconds away, was unchanged in the same scan.**

**1. Gaia caught both eclipses in this star.** We measured the clock from TESS alone and then read the Gaia passes at the predicted times.

| Gaia pass (BTJD) | Where TESS puts it | TIC 845715917 | Brighter neighbour |
|---|---|---|---|
| 1100.437 | middle of the main eclipse | **75.6 ± 0.1%** | 99.8 ± 0.1% |
| 1100.511 | end of the main eclipse | **94.9 ± 0.2%** | 100.0 ± 0.1% |
| 602.434 | middle of the second eclipse | 92.5 ± 0.5% (1 detector) | blended, not usable |
| 1670.486 | middle of the second eclipse | **96.0 ± 0.1%** | blended, not usable |

With the TESS shape the Gaia depths are 24.9% for the main and 5.7% for the second eclipse. That is a ratio of 0.23. TESS gives 0.251 ± 0.010.

**2. The warning flags on the deep reading are harmless.** The finding did not trust this reading, because it carries processing flags. We looked at flag 128 on every single detector reading of this star:

| Distance from the star's usual light | Readings | With the flag |
|---|---|---|
| below 4.5% | 727 | 0 |
| 4.5 to 5% | 13 | 11 |
| above 5% | 38 | 38 |

So the flag only says "far from the usual light". The eclipse causes the flag, not the other way round. At the deep pass all nine detectors agree: 75.0 to 76.4%. The finder detector, which is separate, gives 75.6%.

**3. The amount of light fits.** TESS loses about 36 electrons per second. If our small aperture holds 80% of the light, that is 26% of TIC 845715917, close to the 24.9% of Gaia. The same loss would be 13% of the neighbour. All other stars within 12 arcseconds are too faint to lose so much.

**4. The period is right, and it is not half or twice as long.** Our own brightness measurements from the TESS images give these values:

| | This check | Finding |
|---|---|---|
| Period | 4.238313 ± 0.000003 days | 4.238316 ± 0.000004 days |
| Main eclipse near the finding's date (BTJD) | 3762.1087 | 3762.1097 ± 0.0010 |
| Second eclipse | 0.5002 ± 0.0004 of the period after the main one | near half way |

Main eclipses on even and odd turns are equally deep (33.5 and 33.3 electrons per second, ± 0.4). The second eclipse is four times weaker than the main one. So the period is 4.238 days. The evenly spaced eclipses fit a round orbit.

**5. The group travels together.** Gaia has three bright stars here. Their motions on the sky differ by only 0.06 to 0.23 thousandths of an arcsecond per year. A field star would come this close in place and motion by chance with odds of about 6 in a million. So this is probably one family of at least four stars: the eclipsing pair, the neighbour, and the close companion of the neighbour at 0.37 arcseconds.

## Controls

- **Same scan direction, no eclipse.** A close neighbour could disturb Gaia at certain scan angles. Three other passes ran along the direction of the deep pass, outside eclipse. They give 99.9, 98.8 and 99.9%. Five such passes for 1670.486 give 98.5 to 100.5%.
- **Wrong clocks.** We shifted the clock through the whole period. The right clock improves the fit to Gaia by 127. Only a shift of exactly half a turn does as well, because it swaps the two eclipses. TESS rules that out, as it sees which one is deeper. Everything else stays below 35.
- **The neighbour.** The same test on its 67 unblended passes finds no eclipse at all.

## Tests that did not settle anything

- **A slow pull on the eclipsing pair.** Gaia DR4 lists a changing acceleration for TIC 845715917 (significance 5.5). The eclipses do not confirm it. Each TESS sector agrees with one steady clock within 3 minutes, and each has an error of 1.4 to 2.1 minutes. The close neighbour may also have disturbed Gaia's positions.
- **Weight of the stars.** Gaia has no usable speeds for this star.

## Limits

- Only one Gaia pass falls in the middle of a main eclipse.
- Away from eclipses the star shows a few odd passes: one at 95%, one at 96.5% and two at 105%. We did not find the cause. None comes near 76%.
- One second eclipse in sector 90 begins right after a gap in the data, so its level is wrong. It made even and odd second eclipses look different in our first fit (8.4 and 5.4). Without it the odd ones average 8.0.
- The 80% for the aperture is an assumption. With 70 or 90% the loss is 30 or 23%.
- The distances of the three stars in Gaia do not agree well. At this small spacing its errors are probably too small. So the family is likely, not proven.
- One web search for the TIC numbers found no earlier report.

## Next steps

- Gaia marks the **neighbour** as variable, not this star. Lists that pick by this mark will point at the wrong star. In our check the neighbour jumps by 13 to 35%, but only in passes where its companion is blended in.
- Main eclipses come on 1 March 2027 at 04:03 and 5 March 2027 at 09:46 UTC (Sun-centred time, ± 2 minutes). A telescope that splits 2 arcseconds can see it directly.
- Spectra of TIC 845715917 would give the weight of both stars.
