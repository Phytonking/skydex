---
parent: sn-2008bk-webb-2026-source
id: webb-source-confirmed-in-eight-exposures
title: "The faint Webb source at SN 2008bk is real: seen in all eight exposures, 7 mas from the supernova"
kind: follow-up
author: Dan (@spulet)
date: "2027-01-02"
summary: >-
  An independent check finds the faint source at the place of supernova SN 2008bk in all eight Webb F150W exposures, at 138 ± 17 nJy. The position error
  shrinks from 16 to about 4 milliarcseconds, and the source still matches. A chance star remains possible at 2 to 3%.

reproduce:
  command: "python3 findings/followups/sn-2008bk-webb-2026-source/code/webb-source-confirmed-in-eight-exposures/bk_audit.py --cache cache --out out"
  files:
    - path: findings/followups/sn-2008bk-webb-2026-source/code/webb-source-confirmed-in-eight-exposures/chart.csv
      label: The numbers in the chart
    - path: findings/followups/sn-2008bk-webb-2026-source/code/webb-source-confirmed-in-eight-exposures/bk_audit.py
      label: Measures place and brightness, and draws the figure (downloads 1.9 GB, then about 2 minutes)
    - path: findings/followups/sn-2008bk-webb-2026-source/code/webb-source-confirmed-in-eight-exposures/snlib.py
      label: Star finding, image ties and star-shape fits
    - path: findings/followups/sn-2008bk-webb-2026-source/code/webb-source-confirmed-in-eight-exposures/results.json
      label: Every number quoted here
  data_inputs: >-
    Public images (MAST): JWST program 10046 (eight NIRCam F150W exposures, 4 November 2026); Hubble programs 12285 (2011) and 14668 (2017), WFC3 F555W and F814W

images:
  figure: findings/followups/sn-2008bk-webb-2026-source/assets/webb-source-confirmed-in-eight-exposures/figure.webp
  figure_caption: >-
    (a) Hubble, May 2011. (b) Average of eight Webb exposures of November 2026 on the same scale; orange marks point to the place of SN 2008bk in 2011. (c) The same
    Webb measurement at 1,000 places 0.25 to 3.2 arcsec away. Brightness in nanojansky (nJy).

evidence:
  - label: Webb F150W at the 2011 place
    value: "138 ± 17 nJy, 8.6 times the scatter of empty places; the finding has 160 ± 30"
  - label: Single exposures
    value: "110 to 173 nJy in each of eight, on two detectors (140 and 137 nJy)"
  - label: Distance from the supernova
    value: "7 mas; 18% of planted test sources are found as far off"
  - label: Chance star
    value: "1.7% of 1,000 places as bright at a fixed place, 2.8% within 12 mas; the finding has 2.7%"
  - label: Hubble, 2011 to 2017
    value: "0.61 mag fainter in F555W, 0.45 in F814W"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/sn-2008bk-webb-2026-source/code/webb-source-confirmed-in-eight-exposures/chart.csv", "x": "exposure", "y": ["flux_nJy"]}
    mode: "scatter"
    x_label: "Exposure (1 to 4: detector B3, 5 to 8: detector B1)"
    y_label: "F150W brightness (nJy)"
    series:
      - label: "Source at the 2011 place"
        style: points
        points:
          [[1, 138], [2, 128], [3, 110], [4, 173], [5, 115], [6, 168], [7, 131], [8, 146]]
---

The finding reports a faint source in Webb images at the place where SN 2008bk exploded. We tied each public Webb exposure to the 2011 Hubble image ourselves and measured the source again.

**It is real.** At the supernova's 2011 place, with the position held fixed, the eight F150W exposures together give 138 ± 17 nJy. The error is the scatter of the same measurement at 1,000 other places nearby. Each exposure shows the source alone, at 110 to 173 nJy with errors near 31. The two detectors agree: 140 and 137 nJy.

| | This check | The finding |
|---|---:|---:|
| F150W brightness | 138 ± 17 nJy | 160 ± 30 nJy |
| Distance from the supernova | 7 mas | 7 mas |
| Position error | about 4 mas on each axis | 16 mas |
| Places as bright by chance | 1.7% (fixed), 2.8% (within 12 mas) | 2.7% |
| F555W, 2011 and 2017 (AB) | 24.06, 24.67 | 24.00, 24.71 |
| F814W, 2011 and 2017 (AB) | 24.37, 24.82 | 24.32, 24.79 |

**A sharper position.** Each Webb exposure shares 495 to 695 stars with the 2011 image. They scatter by 2.3 mas, so the tie itself is good to about 0.2 mas. What limits the match is the faintness of the source. We planted 60 sources of the same brightness at empty places nearby. They came back with errors of 3.3 and 4.0 mas, and 18% were as far off as the real one. So the source agrees with the supernova on a scale four times finer than the finding's.

**The fading in Hubble holds.** Our star fits give 0.61 mag in F555W and 0.45 mag in F814W between 2011 and 2017, close to the finding's 0.71 and 0.47. The source did not move by more than 8 mas.

**What stays open.** A chance star is still possible at 2 to 3%. We measured this directly at other places in the same field. Nothing here tells late light of the supernova from a companion star. That needs a second F150W image to see if it fades.

**Limits.** We used F150W and the two Hubble filters only. We did not check the longer Webb wavelengths or the MIRI limits. The brightness uses a standard correction of 0.87 for light outside the fitting circle.
