---
parent: dso0235-polar-orbit-tno-2013-2022
id: hundred-million-year-orbit
title: "DSO0235's near-polar orbit lasts at least 100 million years, but Neptune slowly changes its size"
kind: follow-up
author: Dan (@spulet)
date: "2027-01-02"
summary: >-
  All 21 versions of DSO0235's orbit stay bound to the Sun for 100 million years and stay near-polar, tilted 91 to 105 degrees. Neptune changes the
  size of 17 of them by 3 au or more, and of 4 by more than 40 au. No resonance holds the object.

reproduce:
  command: "mkdir -p out && python3 findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/itf_search.py dso0235 --cache cache --out out && python3 findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/audit.py dso0235 --cache cache --out out && python3 findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/longrun.py dso0235 --cache cache --out out"
  files:
    - path: findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/chart.csv
      label: The numbers in the chart
    - path: findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/audit.py
      label: Fits the orbit, tests it on held-back nights, adds the unlinked detections and runs it forward with controls (3 to 6 minutes)
    - path: findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/itf_search.py
      label: Searches the Minor Planet Center file of unlinked detections (1 minute)
    - path: findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/longrun.py
      label: Runs 21 orbits for 100 million years and looks for resonances
    - path: findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/longrun.json
      label: Results of longrun.py
    - path: findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/dyn.py
      label: The forward integration
    - path: findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/orbit.py
      label: Orbit fitting code
    - path: findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/common.py
      label: Downloads and starting orbits
    - path: findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/figure.py
      label: Draws the figure and the chart table
    - path: findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/results.json
      label: Every number quoted here
    - path: findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/itf_tracklets.csv
      label: The matching unlinked detections and their misses
  data_inputs: >-
    The finding's own published positions; JPL DE440 planet positions; the Minor Planet Center's file of unlinked detections and its distant-object list (both downloaded 2 January 2027).

images:
  figure: findings/followups/dso0235-polar-orbit-tno-2013-2022/assets/hundred-million-year-orbit/figure.webp
  figure_caption: >-
    (a) The size of 21 versions of DSO0235's orbit over the next 100 million years. Most jumps come after about 30 million years.
    (b) The closest point to the Sun. Nine of the 21 versions come inside Neptune's distance (dotted line).

evidence:
  - label: Independent orbit
    value: "a 105.603 ± 0.009 au, e 0.6959, i 95.744°, chi-squared 12.0 for 26 degrees of freedom; same as the finding"
  - label: Still bound after 100 million years
    value: "21 of 21 orbits, always tilted between 91° and 105°"
  - label: Size changed by 3 au or more
    value: "17 of 21 orbits; 4 change by more than 40 au, and the sizes at the end run from 56 to 211 au"
  - label: Closest point to the Sun
    value: "32.1 au now; 9 of 21 orbits come to 30.0 au or less, the lowest 25.7 au"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/dso0235-polar-orbit-tno-2013-2022/code/hundred-million-year-orbit/chart.csv", "x": "million_years", "y": ["best_au", "median_au"]}
    mode: "scatter"
    x_label: "Million years from now"
    y_label: "Semi-major axis (au)"
    series:
      - label: "DSO0235 best orbit"
        style: points
        points:
          [[0, 105.6], [0.5, 105.46], [1, 105.6], [1.5, 105.57], [2, 105.54], [2.5, 105.53], [3, 105.53], [3.5, 105.53],
           [4, 105.55], [4.5, 105.55], [5, 105.5], [5.5, 105.53], [6, 105.5], [6.5, 105.54], [7, 105.48], [7.5, 105.5],
           [8, 105.49], [8.5, 105.49], [9, 105.41], [9.5, 105.44], [10, 105.45], [10.5, 105.45], [11, 105.43], [11.5, 105.46],
           [12, 105.47], [12.5, 105.44], [13, 105.41], [13.5, 105.44], [14, 105.45], [14.5, 105.47], [15, 105.49], [15.5, 105.48],
           [16, 105.51], [16.5, 105.49], [17, 105.48], [17.5, 105.44], [18, 105.45], [18.5, 105.44], [19, 105.42], [19.5, 105.52],
           [20, 105.46], [20.5, 105.44], [21, 105.48], [21.5, 105.49], [22, 105.51], [22.5, 105.45], [23, 105.49], [23.5, 105.54],
           [24, 105.5], [24.5, 105.46], [25, 105.51], [25.5, 105.49], [26, 105.35], [26.5, 105.62], [27, 105.69], [27.5, 106.02],
           [28, 106.42], [28.5, 105.82], [29, 106.61], [29.5, 105.77], [30, 105.7], [30.5, 105.9], [31, 106.52], [31.5, 105.38],
           [32, 105.15], [32.5, 105.88], [33, 106.25], [33.5, 108.1], [34, 97.94], [34.5, 96.85], [35, 97.72], [35.5, 97.88],
           [36, 98.95], [36.5, 98.92], [37, 99.63], [37.5, 98.96], [38, 98.57], [38.5, 106.98], [39, 108.88], [39.5, 111.09],
           [40, 111.3], [40.5, 111.59], [41, 109.67], [41.5, 110.1], [42, 110.05], [42.5, 110.19], [43, 109.58], [43.5, 110.63],
           [44, 111.6], [44.5, 112.36], [45, 112.11], [45.5, 111.92], [46, 111.97], [46.5, 112.28], [47, 112.28], [47.5, 112.18],
           [48, 112.26], [48.5, 112.32], [49, 112.25], [49.5, 112.23], [50, 112.25], [50.5, 112.25], [51, 112.27], [51.5, 112.26],
           [52, 112.27], [52.5, 112.25], [53, 112.28], [53.5, 112.26], [54, 112.25], [54.5, 112.28], [55, 112.24], [55.5, 112.24],
           [56, 112.25], [56.5, 112.25], [57, 112.24], [57.5, 112.29], [58, 112.27], [58.5, 112.22], [59, 112.29], [59.5, 112.25],
           [60, 112.29], [60.5, 112.24], [61, 112.25], [61.5, 112.27], [62, 112.16], [62.5, 112.22], [63, 112.21], [63.5, 112.03],
           [64, 111.86], [64.5, 111.99], [65, 111.94], [65.5, 112.07], [66, 112.44], [66.5, 112.59], [67, 112.79], [67.5, 112.38],
           [68, 111.56], [68.5, 110.6], [69, 108.98], [69.5, 108.25], [70, 109.3], [70.5, 106.98], [71, 101.22], [71.5, 101.23],
           [72, 101.05], [72.5, 99.8], [73, 99.77], [73.5, 98.04], [74, 97.21], [74.5, 97.76], [75, 97.54], [75.5, 97.97],
           [76, 98.71], [76.5, 103.99], [77, 102.75], [77.5, 107.98], [78, 107.82], [78.5, 106.02], [79, 106.14], [79.5, 105.42],
           [80, 105.28], [80.5, 104.18], [81, 104.49], [81.5, 104.38], [82, 104.44], [82.5, 104.41], [83, 104.28], [83.5, 104.29],
           [84, 104.24], [84.5, 104.23], [85, 104.3], [85.5, 104.2], [86, 104.08], [86.5, 104.03], [87, 104.01], [87.5, 104.11],
           [88, 103.95], [88.5, 104.1], [89, 104.12], [89.5, 104.02], [90, 104.07], [90.5, 104.12], [91, 104.1], [91.5, 103.99],
           [92, 103.99], [92.5, 104.04], [93, 104.05], [93.5, 104.1], [94, 104.13], [94.5, 104.19], [95, 104.17], [95.5, 103.82],
           [96, 104.01], [96.5, 103.92], [97, 104.14], [97.5, 103.91], [98, 104.41], [98.5, 103.29], [99, 102.72], [99.5, 103.8],
           [100, 102.5]]
      - label: "Median of 21 orbits"
        style: points
        points:
          [[0, 105.61], [0.5, 105.5], [1, 105.6], [1.5, 105.47], [2, 105.46], [2.5, 105.62], [3, 105.73], [3.5, 105.75],
           [4, 105.68], [4.5, 105.75], [5, 105.77], [5.5, 105.99], [6, 105.99], [6.5, 105.68], [7, 105.92], [7.5, 106.02],
           [8, 105.9], [8.5, 105.87], [9, 106.15], [9.5, 105.69], [10, 105.89], [10.5, 106], [11, 106], [11.5, 105.81],
           [12, 105.96], [12.5, 106.08], [13, 105.99], [13.5, 106.04], [14, 106.07], [14.5, 105.97], [15, 106.28], [15.5, 105.78],
           [16, 105.81], [16.5, 105.94], [17, 106.07], [17.5, 106.09], [18, 105.92], [18.5, 106.03], [19, 106.12], [19.5, 106.07],
           [20, 106], [20.5, 105.99], [21, 105.98], [21.5, 105.91], [22, 106.03], [22.5, 105.94], [23, 105.91], [23.5, 105.93],
           [24, 106], [24.5, 106.05], [25, 105.93], [25.5, 105.98], [26, 105.99], [26.5, 106.02], [27, 105.97], [27.5, 105.97],
           [28, 106.03], [28.5, 106], [29, 105.97], [29.5, 105.97], [30, 105.9], [30.5, 106.09], [31, 106.15], [31.5, 106.02],
           [32, 106.15], [32.5, 105.9], [33, 106.07], [33.5, 106.22], [34, 106.17], [34.5, 105.98], [35, 105.92], [35.5, 106.02],
           [36, 105.93], [36.5, 106.12], [37, 106.06], [37.5, 106.22], [38, 106.41], [38.5, 106.4], [39, 106.43], [39.5, 106.56],
           [40, 106.71], [40.5, 106.73], [41, 106.4], [41.5, 106.67], [42, 106.75], [42.5, 106.82], [43, 106.81], [43.5, 106.82],
           [44, 106.79], [44.5, 106.95], [45, 106.83], [45.5, 106.74], [46, 106.76], [46.5, 106.83], [47, 106.79], [47.5, 106.79],
           [48, 106.84], [48.5, 106.79], [49, 106.71], [49.5, 106.75], [50, 107.04], [50.5, 107.55], [51, 107.54], [51.5, 107.93],
           [52, 107.86], [52.5, 106.86], [53, 107.18], [53.5, 107.57], [54, 107.44], [54.5, 107.83], [55, 108.1], [55.5, 108.14],
           [56, 107.65], [56.5, 107.75], [57, 107.81], [57.5, 107.73], [58, 107.68], [58.5, 107.92], [59, 107.91], [59.5, 107.99],
           [60, 107.71], [60.5, 107.98], [61, 107.96], [61.5, 108.05], [62, 108.02], [62.5, 108.03], [63, 107.99], [63.5, 107.94],
           [64, 108.04], [64.5, 107.93], [65, 108.05], [65.5, 107.97], [66, 107.94], [66.5, 107.89], [67, 107.94], [67.5, 107.93],
           [68, 107.94], [68.5, 107.99], [69, 107.94], [69.5, 107.96], [70, 107.88], [70.5, 107.91], [71, 107.88], [71.5, 107.95],
           [72, 107.83], [72.5, 107.77], [73, 107.79], [73.5, 107.91], [74, 108], [74.5, 107.87], [75, 107.91], [75.5, 107.9],
           [76, 107.83], [76.5, 107.8], [77, 107.89], [77.5, 107.9], [78, 107.82], [78.5, 107.83], [79, 107.8], [79.5, 107.87],
           [80, 107.86], [80.5, 107.89], [81, 107.8], [81.5, 107.82], [82, 107.85], [82.5, 107.83], [83, 107.91], [83.5, 107.91],
           [84, 107.78], [84.5, 107.78], [85, 107.78], [85.5, 107.8], [86, 107.81], [86.5, 107.84], [87, 107.92], [87.5, 107.79],
           [88, 107.86], [88.5, 107.93], [89, 107.87], [89.5, 107.88], [90, 107.92], [90.5, 107.82], [91, 107.8], [91.5, 107.78],
           [92, 107.7], [92.5, 107.91], [93, 108.05], [93.5, 108.02], [94, 107.84], [94.5, 108.09], [95, 108.04], [95.5, 107.88],
           [96, 108.05], [96.5, 107.96], [97, 108.07], [97.5, 107.88], [98, 108.07], [98.5, 107.87], [99, 107.78], [99.5, 107.98],
           [100, 107.84]]
---

The finding says: "No simulation of its past or future motion was run here." We ran the future motion.

**Orbit.** We fitted the 16 published positions, the four from the Bok telescope included, with our own N-body code, which uses the JPL DE440 planets, and get the same orbit. With any one night left out, the others predict it to within 0.15 arcsec. When we moved one night's position by 1 arcsec on purpose, chi-squared rose from 12 to at least 29, so a wrong position of that size would show.

**The next 100 million years.** We ran the best orbit and 20 variations drawn from the fit's errors forward with the Sun and the four giant planets.

| After | Result |
|---|---|
| 10 million years (41 versions) | 33 have changed size by 1.5 au or more, 6 au at most |
| 100 million years (21 versions) | none lost; 17 have changed size by 3 au or more, 4 by more than 40 au |
| 100 million years (21 versions) | tilt always between 91° and 105° |
| 100 million years (21 versions) | 9 come to 30.0 au or less from the Sun, the lowest 25.7 au |

For comparison, 2013 RG124, which never comes closer than 38.9 au in our run, changes its size by only 0.3 au in 10 million years with the same code.

**What it means.** At its closest, DSO0235 passes only 2 au outside Neptune's distance, so the planet tugs on it again and again. The steep tilt makes close meetings rare, and the orbit survives. The versions start within about 0.05 au of each other and end far apart, so the path of any single one is not a forecast. Only what most of them share is.

**No resonance.** We checked every ratio with Neptune's lap up to eighths, within 1.5 au of the orbit, and 43 resonant angles. None stays locked over 1 or 10 million years in any of the 41 versions.

**Still the steepest of its kind.** The finding says that no other known object that always stays beyond 25 au is tilted more than 80 degrees, counting objects seen in two seasons or more. We checked the Minor Planet Center's list of 2 January 2027 and agree. Objects such as 2008 KV42 (tilt 103°) and Taowu (110°) come closer, to 21 and 24 au.

**Other detections.** We compared all 8.9 million lines from 2000 to 2026 in the Minor Planet Center's file of unlinked detections with the predicted path, and none matches. None of the 10,792 objects on the distant list comes within 10 degrees on both the first and last dates.

**Limits.** We used the published positions and did not measure the images again. We did not run the orbit backwards, so this says nothing about where DSO0235 came from. Passing stars and the pull of the Galaxy are left out; at this distance both are weak.
