---
parent: roman-j034258-470415
id: brightening-rechecked-with-74-stars
title: "Roman J034258 did brighten, by about 0.19 mag; two of the listed rises are twice too large"
kind: follow-up
author: Dan (@spulet)
date: "2027-01-02"
summary: >-
  Checked against 74 field stars, the supernova candidate Roman J034258 brightened by 0.186 ± 0.019 mag in 11 days. Two listed
  rises, F087 and F106, had no star correction and are about twice too large: the first images of 5 November read low.

reproduce:
  command: "python3 findings/followups/roman-j034258-470415/code/brightening-rechecked-with-74-stars/rom_audit.py --cache cache --out out"
  files:
    - path: findings/followups/roman-j034258-470415/code/brightening-rechecked-with-74-stars/chart.csv
      label: The numbers in the chart
    - path: findings/followups/roman-j034258-470415/code/brightening-rechecked-with-74-stars/rom_audit.py
      label: Measures the candidate and 74 field stars, and draws the figure (5 minutes with downloads, then 20 seconds)
    - path: findings/followups/roman-j034258-470415/code/brightening-rechecked-with-74-stars/results.json
      label: Every number quoted here
  data_inputs: >-
    27 public Roman WFI mosaics of program 1089, skycell 056m46x55y32, 5 to 17 November 2026 (STScI, public S3 bucket; about 0.5 GB each, read once and cut out)

images:
  figure: findings/followups/roman-j034258-470415/assets/brightening-rechecked-with-74-stars/figure.webp
  figure_caption: >-
    (a) How much fainter 74 field stars read on 5 November than on 16 November in F158, in three circle sizes. The first visit is off the most. (b) The
    brightening of the candidate. Open squares and crosses: the finding. Filled circles: this check, 3.5 pixel circle, mean of the two visits of 5 November. Triangles: the two visits of 5 November against each other. Bars: 1 standard error.

evidence:
  - label: Brightening, all seven filters
    value: "0.186 ± 0.019 mag from 5 to 16/17 November, after correction by field stars"
  - label: F087 and F106
    value: "0.23 ± 0.06 and 0.19 ± 0.04 mag; the finding lists 0.54 and 0.39, not corrected"
  - label: Field stars on 5 November, 15 UT, F158
    value: "0.16 mag too faint in a 3.5 pixel circle, 0.22 in 2 pixels, 0.08 in 6 pixels"
  - label: Control, two visits on the same day
    value: "0.026 ± 0.027 mag, no change"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/roman-j034258-470415/code/brightening-rechecked-with-74-stars/chart.csv", "x": "micron", "y": ["finding_raw", "checked", "same_day"]}
    mode: "scatter"
    x_label: "Wavelength (micrometres)"
    y_label: "Brightening (mag)"
    series:
      - label: "The finding, as measured"
        style: points
        points:
          [[0.62, 0.274], [0.869, 0.54], [1.06, 0.39], [1.293, 0.356], [1.577, 0.47], [1.842, 0.295], [2.125, 0.26]]
      - label: "This check, corrected by field stars"
        style: points
        points:
          [[0.62, 0.09], [0.869, 0.226], [1.06, 0.187], [1.293, 0.169], [1.577, 0.252], [1.842, 0.169], [2.125, 0.213]]
      - label: "Control, two visits on 5 November"
        style: points
        points:
          [[0.62, 0.004], [0.869, 0.081], [1.06, 0.012], [1.293, 0.016], [1.577, 0.025], [1.842, 0.105], [2.125, -0.046]]
---

The finding reports that Roman J034258.44-470415.4 brightened in all seven filters within 11 days. We measured it again in the 27 public mosaics, together with 74 field stars.

**The brightening is real.** All seven filters brighten after correction, though F062 and F213 alone would not be convincing. The average is 0.186 ± 0.019 mag. The same measurement between the two visits of 5 November, about six hours apart, gives 0.026 ± 0.027 mag.

**The first images read low.** On 5 November at 15 UT the field stars themselves are fainter than on 16 November: by 0.22 mag in a circle of 2 pixels, 0.16 in 3.5 pixels and 0.08 in 6 pixels (F158). By 21 UT the difference is 0.02 to 0.04 mag. A loss that shrinks in larger circles means that the first images were blurrier. Any rise measured from them without correction is too large.

| Filter | The finding, as measured | The finding, corrected | This check, corrected |
|---|---:|---:|---:|
| F062 | 0.27 | 0.23 | 0.09 ± 0.06 |
| F087 | 0.54 | none | 0.23 ± 0.06 |
| F106 | 0.39 | none | 0.19 ± 0.04 |
| F129 | 0.36 | 0.28 | 0.17 ± 0.04 |
| F158 | 0.47 | 0.26 | 0.25 ± 0.04 |
| F184 | 0.30 | 0.20 | 0.17 ± 0.07 |
| F213 | 0.26 | 0.15 | 0.21 ± 0.13 |

The finding corrected five filters, with 4 to 15 stars each. For F087 and F106 it had no stars and gives the raw numbers, marked as raw. These two are about twice our values. The finding's own table hints at the same: its F087 brightness changes by 0.32 mag between the two visits of 5 November. For the five other filters we agree with the corrected values within the errors, apart from F129 and F062, where we are about 2 and 1.6 standard errors lower.

**What it means.** The object changes, by nearly the same amount at all wavelengths. A supernova that is still rising can do this. So can the nucleus of a small active galaxy, which the two dates here cannot rule out. The corrected rise is slow, about 0.02 mag a day. A third date would tell a supernova, which must fade, from an active galaxy.

**Method.** Circles of 3.5 pixels (0.19 arcsec) with a local background, each visit compared with the one of 16 or 17 November in the same filter, minus the median change of 37 to 67 field stars. The values are the mean of both visits of 5 November. Circles of 2 and 6 pixels, in `results.json`, show the brightening in every filter too. The errors come from the scatter of stars of similar brightness.

**Limits.** We did not check the older Legacy Survey images, the redshift of the neighbouring galaxy or the catalogue searches again. The neighbour lies 1.41 arcsec away, far outside our circles.
