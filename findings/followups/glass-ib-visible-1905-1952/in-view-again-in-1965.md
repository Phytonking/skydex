---
parent: glass-ib-visible-1905-1952
id: in-view-again-in-1965
title: "The hidden star was most likely in view again in 1965"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-02"
summary: "German photographs fill part of the gap of 1954 to 1969. From 1964 to 1969 Glass I was hidden on nearly all nights, except in 1965: about 1.4 magnitudes brighter late in February and from 28 April until at least 27 June. Its light then moved toward Glass Ib."
evidence:
  - label: "1965"
    value: "in view on 29 of 45 nights, unclear on 7, hidden on 9"
  - label: "1963, 1964 and 1966 to 1976"
    value: "hidden on 213 of 217 nights"
  - label: "Brightness in view"
    value: "blue magnitude 12.56 in the middle, against 13.92 on nights of other years with the star"
  - label: "Measured again without names"
    value: "in view on 8 of 8 photographs of 1965, hidden on 8 of 8 of 1970 to 1972"
  - label: "The light moved toward Glass Ib"
    value: "by 0.91 ± 0.19 arcseconds, half as far as expected. None of 27 other stars moved more than 0.38"
  - label: "Still open"
    value: "1954 to 1962, July to October of every year, beginning and end of the bright time"
images:
  figure: findings/followups/glass-ib-visible-1905-1952/assets/in-view-again-in-1965/two-photographs.webp
  figure_caption: "Glass I on two photographs taken with the same telescope. North is up, east is left, each picture is 10 arcminutes wide. Data: APPLAUSE DR4, Bamberg Southern Sky Patrol"
reproduce:
  command: python3 findings/followups/glass-ib-visible-1905-1952/code/in-view-again-in-1965/check.py
  data_inputs: "The attached tables are enough (plain Python 3). They come from the German plate archive APPLAUSE, fourth release, doi:10.17876/plate/dr.4"
  files:
    - path: findings/followups/glass-ib-visible-1905-1952/code/in-view-again-in-1965/nights.csv
      label: The numbers in the chart
    - path: findings/followups/glass-ib-visible-1905-1952/code/in-view-again-in-1965/README.md
      label: "Method, rules, all tests, changes, columns, sources"
    - path: findings/followups/glass-ib-visible-1905-1952/code/in-view-again-in-1965/check.py
      label: "Counts the numbers of this text again"
    - path: findings/followups/glass-ib-visible-1905-1952/code/in-view-again-in-1965/plates.csv
      label: "All 614 photographs that count: date, camera, brightness"
    - path: findings/followups/glass-ib-visible-1905-1952/code/in-view-again-in-1965/nameless.csv
      label: "The second measurement, without names, of 26 photographs"
    - path: findings/followups/glass-ib-visible-1905-1952/code/in-view-again-in-1965/shift.csv
      label: "Where the dot stood on 160 photographs"
    - path: findings/followups/glass-ib-visible-1905-1952/code/in-view-again-in-1965/neighbors.csv
      label: "The same for 27 other stars"
    - path: findings/followups/glass-ib-visible-1905-1952/code/in-view-again-in-1965/steady-stars.csv
      label: "Brightness of 16 steady stars on the same nights"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/glass-ib-visible-1905-1952/code/in-view-again-in-1965/nights.csv", "x": "year", "y": ["blue_mag"], "by": "kind"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Blue magnitude of both stars together, middle of each night"
    invert_y: true
    series:
      - label: "not found that night (drawn at 15)"
        style: points
        points:
          [[1963.438, 15], [1963.479, 15], [1963.951, 15], [1964.125, 15], [1964.18, 15], [1964.199, 15], [1964.207, 15], [1964.215, 15],
           [1964.218, 15], [1964.256, 15], [1964.259, 15], [1964.262, 15], [1964.264, 15], [1964.267, 15], [1964.27, 15], [1964.281, 15],
           [1964.283, 15], [1964.286, 15], [1964.292, 15], [1964.297, 15], [1964.333, 15], [1964.335, 15], [1964.338, 15], [1964.415, 15],
           [1964.417, 15], [1964.42, 15], [1964.425, 15], [1964.431, 15], [1964.434, 15], [1965.096, 15], [1965.17, 15], [1965.18, 15],
           [1966.066, 15], [1966.194, 15], [1966.202, 15], [1966.221, 15], [1966.271, 15], [1966.281, 15], [1966.284, 15], [1966.29, 15],
           [1966.292, 15], [1966.298, 15], [1966.303, 15], [1966.312, 15], [1966.347, 15], [1966.364, 15], [1966.369, 15], [1966.38, 15],
           [1966.388, 15], [1966.391, 15], [1966.446, 15], [1966.448, 15], [1966.451, 15], [1966.454, 15], [1966.457, 15], [1967.191, 15],
           [1967.336, 15], [1967.345, 15], [1968.293, 15], [1968.318, 15], [1969.116, 15], [1969.119, 15], [1969.437, 15], [1970.026, 15],
           [1970.117, 15], [1970.128, 15], [1970.284, 15], [1970.332, 15], [1970.404, 15], [1970.48, 15], [1970.483, 15], [1971.222, 15],
           [1971.225, 15], [1971.233, 15], [1971.239, 15], [1971.248, 15], [1971.291, 15], [1971.294, 15], [1971.297, 15], [1971.311, 15],
           [1971.316, 15], [1971.319, 15], [1971.371, 15], [1971.387, 15], [1971.404, 15], [1971.45, 15], [1971.464, 15], [1971.467, 15],
           [1971.894, 15], [1972.07, 15], [1972.202, 15], [1972.21, 15], [1972.292, 15], [1972.295, 15], [1976.19, 15], [1976.299, 15],
           [1976.383, 15], [1976.389, 15], [1976.403, 15], [1976.414, 15]]
      - label: "other years"
        style: points
        points:
          [[1964.03, 14.03], [1964.123, 14.02], [1964.128, 13.84], [1964.131, 13.68], [1964.21, 13.91], [1964.213, 14.16], [1964.289, 13.24], [1964.3, 14.11],
           [1964.997, 11.97], [1966.128, 13.77], [1966.131, 13.65], [1966.134, 13.72], [1966.142, 13.48], [1966.145, 13.78], [1966.15, 13.9], [1966.167, 14.32],
           [1966.197, 13.65], [1966.205, 13.77], [1966.208, 13.68], [1966.213, 13.87], [1966.227, 14.35], [1966.23, 14.09], [1966.301, 14.2], [1967.093, 13.44],
           [1967.12, 13.15], [1967.169, 13.68], [1967.194, 13.95], [1967.205, 13.95], [1967.331, 13.64], [1967.434, 13.32], [1967.483, 13.65], [1967.494, 13.66],
           [1968.152, 13.93], [1968.155, 13.77], [1968.163, 13.96], [1968.165, 13.71], [1968.228, 13.5], [1968.242, 13.84], [1968.244, 13.63], [1968.307, 13.89],
           [1968.315, 13.93], [1968.321, 13.85], [1968.323, 13.89], [1968.389, 13.8], [1968.392, 13.73], [1968.465, 13.82], [1968.468, 13.53], [1968.471, 13.53],
           [1969.133, 13.86], [1969.139, 13.98], [1969.197, 14.14], [1969.207, 13.71], [1969.21, 14.08], [1969.219, 14.04], [1969.223, 13.91], [1969.289, 14.04],
           [1969.365, 14], [1969.368, 13.91], [1969.371, 13.79], [1969.379, 13.81], [1969.426, 13.91], [1969.428, 13.81], [1969.447, 13.67], [1970.104, 14.06],
           [1970.106, 13.76], [1970.108, 13.99], [1970.115, 14.3], [1970.122, 13.75], [1970.125, 13.38], [1970.13, 13.67], [1970.164, 13.91], [1970.169, 14.01],
           [1970.171, 13.84], [1970.201, 13.99], [1970.241, 14.22], [1970.243, 14.2], [1970.248, 13.89], [1970.254, 13.91], [1970.26, 13.79], [1970.265, 13.87],
           [1970.274, 14.13], [1970.338, 14.12], [1970.343, 13.88], [1970.401, 13.99], [1970.406, 13.94], [1970.431, 13.93], [1971.308, 13.93], [1971.384, 14],
           [1971.445, 13.77], [1971.951, 13.86], [1971.953, 14.08], [1971.97, 14.18], [1971.972, 14.04], [1971.975, 14.05], [1972.06, 14.26], [1972.063, 14.23],
           [1972.092, 13.93], [1972.095, 14.01], [1972.098, 14.34], [1972.101, 13.93], [1972.103, 13.96], [1972.106, 14.04], [1972.109, 14.25], [1972.112, 14.21],
           [1972.114, 14.2], [1972.117, 14.03], [1972.12, 13.94], [1972.177, 14], [1972.18, 14.14], [1972.207, 14.2], [1972.215, 14.23], [1972.218, 14.12],
           [1972.221, 14.12], [1972.224, 13.96], [1972.259, 14.03], [1972.27, 14.25], [1972.289, 14.23], [1976.157, 13.76], [1976.231, 13.81]]
      - label: "1965"
        style: points
        points:
          [[1965.03, 12.91], [1965.074, 13.02], [1965.099, 13.7], [1965.148, 12.56], [1965.15, 12.41], [1965.153, 12.42], [1965.156, 12.45], [1965.161, 12.83],
           [1965.167, 13.1], [1965.172, 13.5], [1965.175, 13.31], [1965.183, 13.81], [1965.227, 13.3], [1965.257, 13.52], [1965.303, 13.23], [1965.317, 13.15],
           [1965.32, 13.05], [1965.322, 12.81], [1965.325, 12.88], [1965.328, 12.9], [1965.333, 12.38], [1965.336, 12.71], [1965.339, 12.95], [1965.342, 12.55],
           [1965.344, 12.32], [1965.374, 12.42], [1965.377, 12.39], [1965.383, 12.89], [1965.385, 12.63], [1965.391, 12.6], [1965.394, 12.6], [1965.396, 12.6],
           [1965.41, 12.72], [1965.416, 12.89], [1965.418, 12.56], [1965.421, 12.62], [1965.424, 12.28], [1965.462, 12.18], [1965.47, 12.35], [1965.473, 12.4],
           [1965.476, 12.49], [1965.487, 12.31]]
      - label: "a scratch, not the star"
        style: points
        points:
          [[1967.254, 12.2]]
---

**This page leaves 1954 to 1969 open. German photographs now fill part of that gap. From 1964 to 1969 Glass I was hidden on nearly all nights, but not in 1965: from 23 to 28 February, and from 28 April until at least 27 June, it was about 1.4 magnitudes (3.5 times) brighter. The light also moved toward Glass Ib, so that star was most likely in view again.**

The photographs are from the Bamberg observatory's southern survey, nearly all from January to June. **July to October is missing in every year,** so we can't tell what happened then.

| Year | Nights | In view | Unclear | Hidden | Blue magnitude, when found |
|---|--:|--:|--:|--:|--:|
| 1963 | 3 | 0 | 0 | 3 | not found |
| 1964 | 35 | 1 | 0 | 34 | 14.0 |
| **1965** | **45** | **29** | **7** | **9** | **12.7** |
| 1966 to 1969 | 86 | 0 | 3 | 83 | 13.6 to 13.9 |
| 1970 to 1976 | 93 | 0 | 0 | 93 | 13.8 to 14.1 |

*Smaller magnitudes are brighter. "In view" means 13.0 or brighter, "hidden" 13.3 or fainter, or not found.*

**It came and went.** In January 1965 it was nearly in view (12.9 and 13.0), on 5 February faint (13.7). It fell from 12.45 on 26 February to 13.50 on 4 March, and came back more slowly: 13.2 on 21 April, 12.4 on 2 May. After that only 1 June is unclear (12.9).

**It stayed below its old level:** 12.18 to 12.95 when in view, in the middle 12.56. From 1905 to 1952 it was 12.05.

[Kruger and colleagues (2013)](https://arxiv.org/abs/1306.5826) write, after Feigelson and Kriss (1989), that "the visual brightness was constant at about 12.8 mag during the period 1950-1970". By our reading 1965 was an exception. We haven't read the older paper, and we measured blue light, not visual.

## How we measured

The archive [APPLAUSE](https://www.plate-archive.org) lists the brightness of every dot on its scanned plates. We took Glass I, whose two stars form one dot here, and 28 single stars nearby to set the scale. We knew this page, and fixed the rules before we asked for the star.

Then an AI agent that knew neither star, date nor question measured 26 small cuts of the scans. Glass I came out in view on 8 of 8 photographs of 1965 and hidden on 8 of 8 of 1970 to 1972. Another agent counted all nights again and got the same.

## Can something else fake it?

- **Bad plates?** Sixteen steady stars on the same photographs change by at most 0.08 magnitudes between those nights and other years. Three kinds of camera show the brightening.
- **The season?** In the same weeks of nine other years it was hidden on 65 of 66 nights, unclear on one.
- **Two stars in one dot?** That is so in all years, and most close doubles pass (table).
- **Wrong dates?** Star time and plate numbers fit the date on all 128 photographs of 1965.

| Test, fixed beforehand | Asked | Result |
|---|---|---|
| Ten bright stars come out "in view" | 90 of 100 nights | 96.7 |
| Eleven faint stars come out "hidden" | 95 of 100 nights | 99.7 |
| Close doubles come out bright on 80 of 100 nights | 6 of 8 | 7 (the eighth on 79) |
| Glass I is hidden in 1970 to 1972, as at Harvard | 90 of 100 nights | 85 of 85 |
| The dot moves toward Glass Ib | 0.8 arcseconds, 4 times the error | 0.91, 4.7 times |
| No other star moves as far | below 0.6 | 0.38 at most |

## What stays weak or open

- **The dot moved only half as far as we had expected:** 0.91 ± 0.19 instead of 1.8 arcseconds. This page has about 1. We had assumed that Glass Ib is dark while hidden. But even then the dot stands 1.1 arcseconds from Glass Ia toward it, so Glass Ib may give almost half of the light. If Glass Ia is steady, the dot should then stand at 2.1 when in view, and we find 2.0. We calculated this only after the look.
- **Beginning and end of the bright time are unknown.** One shallow photograph of 31 December 1964 already shows the star bright. The last good night before is 7 June 1964, the next one after the bright time 16 February 1966 (both hidden).
- **"Not found"** mostly means fainter than about 13, on 12 of those 100 nights only fainter than about 12.4.
- **1954 to 1962 stays open.** 1963 has three nights, 1973 to 1975 none.
- We didn't test whether dust hid the star.

**Changed after the plan:** we drew the 26 photographs anew before loading any, because some were too shallow. A twelfth faint star was never found and is left out. Two bright readings of 1967 and 1970 were false (a scratch, probably a neighbor).

On 1 January 2027 we found a report of 1965 in none of the places asked (see README).

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
