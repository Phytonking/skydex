---
parent: dso0229-tilted-scattered-tno-2009-2018
id: stable-for-100-million-years
title: "DSO0229 is detached: Neptune leaves its orbit almost unchanged for 100 million years"
kind: follow-up
author: Dan (@spulet)
date: "2027-01-02"
summary: >-
  The finding asked whether Neptune can still change this orbit slowly. It hardly can: in 21 test orbits run for 100 million years, the size
  stays within 90.6 to 91.2 au and the closest point to the Sun within 37.3 to 40.5 au. The object is detached.

reproduce:
  command: "mkdir -p out && python3 findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/itf_search.py dso0229 --cache cache --out out && python3 findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/audit.py dso0229 --cache cache --out out && python3 findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/longrun.py dso0229 --cache cache --out out"
  files:
    - path: findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/chart.csv
      label: The numbers in the chart
    - path: findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/audit.py
      label: Fits the orbit, tests it on held-back nights, adds the unlinked detections and runs it forward with controls (3 to 6 minutes)
    - path: findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/itf_search.py
      label: Searches the Minor Planet Center file of unlinked detections (1 minute)
    - path: findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/longrun.py
      label: Runs 21 orbits for 100 million years and looks for resonances
    - path: findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/longrun.json
      label: Results of longrun.py
    - path: findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/dyn.py
      label: The forward integration
    - path: findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/orbit.py
      label: Orbit fitting code
    - path: findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/common.py
      label: Downloads and starting orbits
    - path: findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/figure.py
      label: Draws the figure and the chart table
    - path: findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/results.json
      label: Every number quoted here
    - path: findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/itf_tracklets.csv
      label: The matching unlinked detections and their misses
  data_inputs: >-
    The finding's own published positions; JPL DE440 planet positions; the Minor Planet Center's file of unlinked detections and its distant-object list (both downloaded 2 January 2027).

images:
  figure: findings/followups/dso0229-tilted-scattered-tno-2009-2018/assets/stable-for-100-million-years/figure.webp
  figure_caption: >-
    (a) The size of 21 versions of DSO0229's orbit over the next 100 million years. The whole range is 0.6 au wide.
    (b) The closest point to the Sun rises and falls in a cycle of about 21 million years and never comes near Neptune (dotted line).

evidence:
  - label: Independent orbit
    value: "a 91.006 ± 0.012 au, e 0.5663, i 43.050°, chi-squared 13.0 for 36 degrees of freedom; same as the finding"
  - label: Size over 100 million years
    value: "90.6 to 91.2 au in all 21 orbits; the change of any one is 0.54 au at most"
  - label: Closest point to the Sun
    value: "37.3 to 40.5 au in all 21 orbits"
  - label: Same orbit moved by 0.2 to 1.5 au
    value: "10 of 10 change by 0.5 au or less in 10 million years"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/dso0229-tilted-scattered-tno-2009-2018/code/stable-for-100-million-years/chart.csv", "x": "million_years", "y": ["best_au", "median_au"]}
    mode: "scatter"
    x_label: "Million years from now"
    y_label: "Semi-major axis (au)"
    series:
      - label: "DSO0229 best orbit"
        style: points
        points:
          [[0, 91.01], [0.5, 91.05], [1, 91.09], [1.5, 91.12], [2, 91.06], [2.5, 91.09], [3, 91.09], [3.5, 91.07],
           [4, 91.1], [4.5, 91.05], [5, 91.1], [5.5, 91.08], [6, 91.1], [6.5, 91.07], [7, 91.06], [7.5, 91.07],
           [8, 91.06], [8.5, 91.07], [9, 91.07], [9.5, 91.07], [10, 91.07], [10.5, 91.09], [11, 91.08], [11.5, 91.05],
           [12, 91.08], [12.5, 91.05], [13, 91.07], [13.5, 91.08], [14, 91.06], [14.5, 91.09], [15, 91.04], [15.5, 91.01],
           [16, 91.06], [16.5, 91.05], [17, 91.02], [17.5, 91.06], [18, 91], [18.5, 90.98], [19, 91.09], [19.5, 91.15],
           [20, 91.12], [20.5, 91.09], [21, 91.06], [21.5, 91.06], [22, 91.13], [22.5, 91.11], [23, 91.06], [23.5, 91.09],
           [24, 91.09], [24.5, 91.07], [25, 91.13], [25.5, 91.07], [26, 91.13], [26.5, 91.11], [27, 91.1], [27.5, 91.08],
           [28, 91.09], [28.5, 91.08], [29, 91.12], [29.5, 91.08], [30, 91.1], [30.5, 91.12], [31, 91.09], [31.5, 91.1],
           [32, 91.11], [32.5, 91.12], [33, 91.07], [33.5, 91.11], [34, 91.08], [34.5, 91.13], [35, 91.06], [35.5, 91.09],
           [36, 91.08], [36.5, 91.12], [37, 91.05], [37.5, 91.11], [38, 91.12], [38.5, 91.05], [39, 91.1], [39.5, 91.11],
           [40, 91.06], [40.5, 91.07], [41, 91.06], [41.5, 91.08], [42, 91.13], [42.5, 91.13], [43, 91.08], [43.5, 91.07],
           [44, 91.07], [44.5, 91.1], [45, 91.14], [45.5, 91.14], [46, 91.1], [46.5, 91.14], [47, 91.11], [47.5, 91.1],
           [48, 91.11], [48.5, 91.11], [49, 91.09], [49.5, 91.11], [50, 91.12], [50.5, 91.1], [51, 91.11], [51.5, 91.09],
           [52, 91.13], [52.5, 91.11], [53, 91.09], [53.5, 91.11], [54, 91.14], [54.5, 91.1], [55, 91.1], [55.5, 91.09],
           [56, 91.12], [56.5, 91.14], [57, 91.11], [57.5, 91.07], [58, 91.1], [58.5, 91.14], [59, 91.08], [59.5, 91.11],
           [60, 91.07], [60.5, 91.1], [61, 91.06], [61.5, 91.08], [62, 91.1], [62.5, 91.16], [63, 91.17], [63.5, 91.14],
           [64, 91.13], [64.5, 91.07], [65, 91.07], [65.5, 91.09], [66, 91.09], [66.5, 91.11], [67, 91.08], [67.5, 91.08],
           [68, 91.07], [68.5, 91.08], [69, 91.09], [69.5, 91.14], [70, 91.12], [70.5, 91.11], [71, 91.13], [71.5, 91.09],
           [72, 91.1], [72.5, 91.09], [73, 91.09], [73.5, 91.09], [74, 91.1], [74.5, 91.13], [75, 91.13], [75.5, 91.11],
           [76, 91.13], [76.5, 91.13], [77, 91.1], [77.5, 91.09], [78, 91.08], [78.5, 91.08], [79, 91.08], [79.5, 91.1],
           [80, 91.14], [80.5, 91.14], [81, 91.13], [81.5, 91.15], [82, 91.14], [82.5, 91.07], [83, 91.06], [83.5, 91.12],
           [84, 91.13], [84.5, 91.02], [85, 90.99], [85.5, 91], [86, 90.99], [86.5, 91.07], [87, 90.98], [87.5, 91.06],
           [88, 91.02], [88.5, 90.95], [89, 91], [89.5, 91.04], [90, 91.03], [90.5, 90.99], [91, 91], [91.5, 91.03],
           [92, 91], [92.5, 91], [93, 91], [93.5, 90.99], [94, 91.04], [94.5, 91], [95, 91.01], [95.5, 90.97],
           [96, 91.03], [96.5, 91.02], [97, 91.05], [97.5, 91.03], [98, 91.07], [98.5, 90.99], [99, 91.02], [99.5, 90.99],
           [100, 90.99]]
      - label: "Median of 21 orbits"
        style: points
        points:
          [[0, 91.01], [0.5, 91.04], [1, 91.03], [1.5, 91.04], [2, 91.04], [2.5, 91.05], [3, 90.99], [3.5, 91.05],
           [4, 91.03], [4.5, 91.02], [5, 91.03], [5.5, 91.03], [6, 91.03], [6.5, 91.03], [7, 91.03], [7.5, 91.02],
           [8, 91.03], [8.5, 91.01], [9, 91.02], [9.5, 91.03], [10, 91.02], [10.5, 91.03], [11, 91.03], [11.5, 91.02],
           [12, 91.03], [12.5, 91.02], [13, 91.03], [13.5, 91.02], [14, 91.03], [14.5, 91.01], [15, 91.04], [15.5, 91.02],
           [16, 91.05], [16.5, 91.04], [17, 91.03], [17.5, 91.06], [18, 91], [18.5, 91.05], [19, 91.04], [19.5, 91.04],
           [20, 91.04], [20.5, 91.02], [21, 91.04], [21.5, 91.04], [22, 91.01], [22.5, 91.02], [23, 91.03], [23.5, 91.04],
           [24, 91.02], [24.5, 91.03], [25, 91.03], [25.5, 91.03], [26, 91.03], [26.5, 91.05], [27, 91.02], [27.5, 91.03],
           [28, 91.03], [28.5, 91.04], [29, 91.05], [29.5, 91.04], [30, 91.02], [30.5, 91.02], [31, 91.04], [31.5, 91.04],
           [32, 91.02], [32.5, 91.03], [33, 91.05], [33.5, 91.04], [34, 91.03], [34.5, 91.02], [35, 91.05], [35.5, 91.03],
           [36, 91.03], [36.5, 91.04], [37, 91.02], [37.5, 90.98], [38, 91.03], [38.5, 91.04], [39, 91.04], [39.5, 91.05],
           [40, 91.01], [40.5, 91.05], [41, 91.06], [41.5, 91.04], [42, 91.05], [42.5, 91.08], [43, 91.06], [43.5, 91.06],
           [44, 91.07], [44.5, 91.06], [45, 91.06], [45.5, 91.08], [46, 91.06], [46.5, 91.06], [47, 91.07], [47.5, 91.06],
           [48, 91.06], [48.5, 91.06], [49, 91.08], [49.5, 91.07], [50, 91.07], [50.5, 91.06], [51, 91.07], [51.5, 91.07],
           [52, 91.07], [52.5, 91.07], [53, 91.07], [53.5, 91.08], [54, 91.06], [54.5, 91.05], [55, 91.08], [55.5, 91.07],
           [56, 91.06], [56.5, 91.09], [57, 91.05], [57.5, 91.05], [58, 91.04], [58.5, 91.09], [59, 91.04], [59.5, 91.03],
           [60, 91.06], [60.5, 91.04], [61, 91.03], [61.5, 91.04], [62, 91.04], [62.5, 91.07], [63, 91.04], [63.5, 91.06],
           [64, 91.06], [64.5, 91.05], [65, 91.07], [65.5, 91.04], [66, 91.05], [66.5, 91.06], [67, 91.06], [67.5, 91.04],
           [68, 91.04], [68.5, 91.06], [69, 91.07], [69.5, 91.07], [70, 91.05], [70.5, 91.06], [71, 91.07], [71.5, 91.07],
           [72, 91.05], [72.5, 91.06], [73, 91.05], [73.5, 91.06], [74, 91.05], [74.5, 91.05], [75, 91.04], [75.5, 91.06],
           [76, 91.06], [76.5, 91.06], [77, 91.05], [77.5, 91.07], [78, 91.07], [78.5, 91.06], [79, 91.07], [79.5, 91.05],
           [80, 91.05], [80.5, 91.07], [81, 91.04], [81.5, 91.02], [82, 91.03], [82.5, 91.04], [83, 91], [83.5, 91.02],
           [84, 91.01], [84.5, 91.02], [85, 91], [85.5, 91.01], [86, 91.02], [86.5, 91.01], [87, 91.01], [87.5, 91.01],
           [88, 91.02], [88.5, 90.99], [89, 90.99], [89.5, 91.01], [90, 90.97], [90.5, 90.99], [91, 91], [91.5, 91.01],
           [92, 91], [92.5, 91], [93, 91], [93.5, 90.99], [94, 90.99], [94.5, 91], [95, 90.99], [95.5, 91],
           [96, 91.01], [96.5, 91.01], [97, 91], [97.5, 91.01], [98, 91.01], [98.5, 91], [99, 91], [99.5, 91.02],
           [100, 90.98]]
---

The finding calls DSO0229 "scattered or detached" and says: "Whether Neptune can still change this orbit slowly needs a long simulation, which was not run here." We ran it.

**Orbit.** We fitted the 21 published positions, the two from the Bok telescope included, with our own N-body code, which uses the JPL DE440 planets, and get the same orbit. With any one night left out, the others predict it to within 0.15 arcsec. When we moved one night's position by 1 arcsec on purpose, chi-squared rose from 13 to at least 66, so a wrong position of that size would show.

**The next 100 million years.** We ran the best orbit and 20 variations drawn from the fit's errors forward with the Sun and the four giant planets.

| | Today | Range in 21 orbits over 100 million years |
|---|---:|---:|
| Semi-major axis | 91.01 au | 90.6 to 91.2 au |
| Closest point to the Sun | 39.5 au | 37.3 to 40.5 au |
| Tilt | 43.0° | 38.8° to 43.6° |

None of the 21 orbits is lost, and none changes size by more than 0.54 au. The closest point and the tilt rise and fall together in a slow cycle of about 21 million years. We ran another 20 variations for 10 million years, and none of them changes by more than 0.21 au either.

**No lasting resonance.** We checked every ratio with Neptune's lap up to eighths, within 1.5 au of the orbit, and 46 resonant angles. None stays locked over 1 or 10 million years in any of the 41 versions. Some versions hop by about 0.4 au between 90.7 and 91.1 au. The weak 21:4 resonance lies between these two values, at 90.8 au, and is probably the cause.

**What it means.** "Detached" is the better word of the two. For comparison, we ran DSO0235, which comes within 2 au of Neptune's distance, with the same code: 17 of its 21 versions change by 3 au or more in 100 million years.

**A similar object is known.** 2013 RG124 has almost the same orbit: 90.6 au, tilted 43.5°, and never closer than about 39 au. It changes by 0.3 au in 10 million years with the same code. The two are separate objects on the sky, and we do not claim that they are related.

**Other detections.** We compared all 8.9 million lines from 2000 to 2026 in the Minor Planet Center's file of unlinked detections with the predicted path, and none matches. None of the 10,792 objects on the distant list comes within 5 degrees on both the first and last dates.

**Limits.** We used the published positions and did not measure the images again. We did not test the age of the Solar System, and we left out passing stars and the pull of the Galaxy, which are weak at this distance.
