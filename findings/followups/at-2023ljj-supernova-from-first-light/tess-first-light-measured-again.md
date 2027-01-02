---
parent: at-2023ljj-supernova-from-first-light
id: tess-first-light-measured-again
title: "First light of AT 2023ljj, measured again from the TESS images: same date, wider range"
kind: follow-up
author: Dan (@spulet)
date: "2027-01-02"
summary: >-
  An independent light curve from the public TESS images gives first light of supernova AT 2023ljj at 11.6 June 2023 (9.5 to 12.9), which agrees
  with the finding's 12 June but with a wider range. The supernova stands out from 86 empty places from 14 June on.

reproduce:
  command: "python3 findings/followups/at-2023ljj-supernova-from-first-light/code/tess-first-light-measured-again/tess_audit.py --cache cache --out out"
  files:
    - path: findings/followups/at-2023ljj-supernova-from-first-light/code/tess-first-light-measured-again/chart.csv
      label: The numbers in the chart
    - path: findings/followups/at-2023ljj-supernova-from-first-light/code/tess-first-light-measured-again/tess_audit.py
      label: Builds the light curve, fits the rise and draws the figure (downloads 500 MB, then 10 seconds)
    - path: findings/followups/at-2023ljj-supernova-from-first-light/code/tess-first-light-measured-again/results.json
      label: Every number quoted here
    - path: findings/followups/at-2023ljj-supernova-from-first-light/code/tess-first-light-measured-again/light_curve.csv
      label: The TESS light curve in half-day steps
  data_inputs: >-
    TESS full-frame images of sector 66, 45 x 45 pixel cutout (MAST TESScut); the finding's tess_halfday.csv for comparison

images:
  figure: findings/followups/at-2023ljj-supernova-from-first-light/assets/tess-first-light-measured-again/figure.webp
  figure_caption: >-
    (a) Light of AT 2023ljj in half-day steps, in this check (filled) and in the finding (open), with the same measurement at 86 empty places (grey).
    Bars: 1 standard error, from the empty places. Shaded: strong stray light. (b) Probability of each day of first light, for a rise that is a straight power law or a bent one, and for both together.

evidence:
  - label: First light
    value: "11.6 June 2023 (68% range 9.5 to 12.9; 95% range 7.0 to 13.8); the finding has 12.0 June, +0.9 and -1.2"
  - label: Stands out from 86 empty places
    value: "from 14.25 June on; the finding has 15.0 June"
  - label: Peak in TESS
    value: "26.95 June; 26.8 to 27.0 in five versions; the finding has 27.0 June"
  - label: Test with planted rises
    value: "first light recovered to within 0.3 days on average, scatter about 0.6 days"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/at-2023ljj-supernova-from-first-light/code/tess-first-light-measured-again/chart.csv", "x": "day", "y": ["ours", "finding"]}
    mode: "scatter"
    x_label: "Day of June 2023 (UTC)"
    y_label: "Light (% of the peak)"
    series:
      - label: "AT 2023ljj, this check"
        style: points
        points:
          [[2.34, -0.81], [2.75, -0.44], [3.25, -0.16], [3.75, -1.14], [4.25, -1.05], [4.75, 0.18], [5.25, 0.55], [5.75, -0.58],
           [6.25, 0.61], [6.75, 0.79], [7.25, -0.02], [7.75, 0.45], [8.25, 0.36], [8.75, 0.39], [9.2, 0.29], [9.8, 1.51],
           [10.25, 0.58], [10.75, 0.32], [11.25, 0.14], [11.75, 0.73], [12.25, 3.11], [12.75, 3.89], [13.25, 5.17], [13.75, 5.06],
           [14.25, 6.83], [14.75, 8.56], [15.25, 11.69], [15.75, 14.55], [16.25, 18.14], [16.85, 24.23], [17.25, 29.37], [17.75, 34.77],
           [18.25, 39.89], [18.75, 46.73], [19.25, 51.87], [19.75, 57.33], [20.25, 62.18], [20.75, 66.67], [21.25, 72.15], [21.75, 76.5],
           [22.25, 79.39], [22.75, 84.46], [23.25, 87.6], [23.8, 93.05], [24.25, 95.38], [24.75, 96.15], [25.25, 97], [25.75, 98.24],
           [26.25, 99.79], [26.75, 100.14], [27.25, 99.63], [27.75, 99.63], [28.25, 97.2], [28.61, 96.2]]
      - label: "AT 2023ljj, the finding"
        style: points
        points:
          [[2.34, -0.6], [2.75, -0.07], [3.25, 0], [3.75, -0.96], [4.25, -1.13], [4.75, 0.02], [5.25, 0.5], [5.75, -0.69],
           [6.25, 0.5], [6.75, 0.74], [7.25, -0.36], [7.75, 0.72], [8.25, 0.65], [8.75, 0.99], [9.2, -0.38], [9.8, -0.05],
           [10.25, -1.3], [10.75, -1.78], [11.25, -1.68], [11.75, -0.96], [12.25, 0.93], [12.75, 0.98], [13.25, 1.08], [13.75, 1.06],
           [14.25, 3.89], [14.75, 5.33], [15.25, 9.38], [15.75, 13.28], [16.25, 17.08], [16.85, 24.77], [17.25, 30.31], [17.75, 36],
           [18.25, 41.29], [18.75, 48.16], [19.25, 54.41], [19.75, 59.88], [20.25, 65.21], [20.75, 69.66], [21.25, 75.28], [21.75, 79.79],
           [22.25, 83.12], [22.75, 88.54], [23.25, 92.25], [23.8, 95.37], [24.25, 97.31], [24.75, 98.18], [25.25, 99.3], [25.75, 99.98],
           [26.25, 102.38], [26.75, 101.72], [27.25, 99.52], [27.75, 99.28], [28.25, 98.66], [28.61, 98.9]]
---

The finding dates the first light of AT 2023ljj from TESS images taken through strong stray light. We built a separate light curve from the same public images, with our own code, and fitted the rise again.

| | This check | The finding |
|---|---:|---:|
| First light, June 2023 | 11.6 (9.5 to 12.9) | 12.0 (10.8 to 12.9) |
| Brighter than all empty places | from 14.25 June | from 15.0 June |
| Empty places | 86 | 181 |
| Peak in TESS | 26.95 June | 27.0 ± 0.4 June |
| Steepness of the rise (exponent) | 2.4 to 2.5 | 2.3 |

**The date holds.** Our most likely date is half a day earlier, well inside the errors of both.

**The range is wider.** It depends on the shape assumed for the rise. A straight power law gives 10.3 June (8.5 to 11.7) and one that bends gives 12.4 June (11.4 to 13.3). The data fit both. Averaging them gives 9.5 to 12.9 June, so the early side is about 2 days and not 1.2. Both use the steepness of other Type Ia supernovae as a guide. With any steepness allowed, the straight rise starts between 3.7 and 9.1 June and the bent one between 8.9 and 11.3 June. The finding gives 8 to 12 June for that case.

**Without a model.** From 14.25 June on, the supernova is brighter than each of the 86 empty places in all five versions of our background treatment. It then has 7 to 10% of its peak light. This is a little earlier than the finding's 15.0 June, which used more places. So TESS saw it about eight days before its discovery on 22 June.

**Test.** We planted artificial rises with known dates at the empty places. A rise from 12.0 June comes back at 12.0 June (11.5 to 12.7) and one from 10.5 June at 10.8 June (10.3 to 11.7). These tests used the shape and steepness that were planted, so they show that the stray light does not shift the date. They do not include the uncertainty of the shape.

**Method.** A 45 by 45 pixel cutout of sector 66, averaged in 2-hour steps, minus the quiet days before 8.5 June. At each place we fitted the shape of a star and a smooth background. The five versions differ in box size and background.

**Limits.** We used only the rise in sector 66. We did not check the ATLAS brightness, the template fits that favour a Type Ia, or the search for an early bump.
