---
parent: sn-2023rve-pre-explosion-source
id: position-and-brightness-rechecked
title: "The source before SN 2023rve, measured again: 3 mas from the supernova, and no proof that it varied"
kind: follow-up
author: Dan (@spulet)
date: "2027-01-02"
summary: >-
  An independent check of the Hubble images puts the 2019 source 3 milliarcseconds from supernova SN 2023rve, closer than the 7.6 reported.
  A change between 2004 and 2019 is not shown: 25% of similar stars nearby differ as much.

reproduce:
  command: "python3 findings/followups/sn-2023rve-pre-explosion-source/code/position-and-brightness-rechecked/rve_audit.py --cache cache --out out"
  files:
    - path: findings/followups/sn-2023rve-pre-explosion-source/code/position-and-brightness-rechecked/chart.csv
      label: The numbers in the chart
    - path: findings/followups/sn-2023rve-pre-explosion-source/code/position-and-brightness-rechecked/rve_audit.py
      label: Measures place and brightness, and draws the figure (downloads 2.9 GB, then about 1 minute)
    - path: findings/followups/sn-2023rve-pre-explosion-source/code/position-and-brightness-rechecked/snlib.py
      label: Star finding, image ties and star-shape fits
    - path: findings/followups/sn-2023rve-pre-explosion-source/code/position-and-brightness-rechecked/results.json
      label: Every number quoted here
  data_inputs: >-
    Public Hubble images (MAST): programs 9788 (2004), 15645 (2019), 15654 (2020) and 17506 (2024), drizzled stacks and single exposures

images:
  figure: findings/followups/sn-2023rve-pre-explosion-source/assets/position-and-brightness-rechecked/figure.webp
  figure_caption: >-
    (a to c) The site in June 2004, May 2019 and June 2024; orange marks point to the supernova's place, and grey scales differ. (d) The place of the source
    minus the place of the supernova, in milliarcseconds, for the 2019 stack, its four single exposures and the single frame of 2004. Dashed circle: the finding's 14 mas scale.

evidence:
  - label: 2019 source minus supernova
    value: "3.4 mas (neighbours modelled; 1 to 5 mas in six versions); 43 shared stars, tie error 0.7 mas"
  - label: Brightness in 2019, F814W
    value: "24.14 AB from the stack, 24.20 to 24.52 from single exposures; the finding has 24.21"
  - label: 2004 against 2019
    value: "0.36 mag brighter in 2004, but 25% of 351 similar stars nearby differ as much"
  - label: Brightness in 2020, F555W
    value: "26.8 to 27.0 AB, at the faint end of the range in the finding"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/sn-2023rve-pre-explosion-source/code/position-and-brightness-rechecked/chart.csv", "x": "east_mas", "y": ["stack_2019", "single_2019", "stack_2004"]}
    mode: "scatter"
    x_label: "East of the supernova (mas)"
    y_label: "North of the supernova (mas)"
    series:
      - label: "2019, all four exposures"
        style: points
        points:
          [[0.9, -3.3]]
      - label: "2019, single exposures"
        style: points
        points:
          [[5.5, -9.2], [0.4, -3.1], [3.4, -3.4], [4.3, 11.8]]
      - label: "2004"
        style: points
        points:
          [[-7, -7.4]]
---

The finding reports a red source at the place of SN 2023rve in Hubble images from before the explosion. We measured its place and brightness again with our own code.

**Place.** We tied the 2019 image to the 2024 image of the supernova with 43 stars seen in both. The stars scatter by 3 mas, so the tie is good to 0.7 mas. The supernova's own place agrees within 2 mas between its two exposures. The source has close neighbours: one of nearly equal brightness is 0.16 arcsec away. With the neighbours in the model, the source lies 3.4 mas from the supernova. A simple centroid without them gives 8.7 mas, close to the finding's 7.6.

| Image | Source minus supernova, east and north |
|---|---:|
| 2019, all four exposures | +0.9, -3.3 mas |
| 2019, mean of the four single exposures | +3.4 ± 1.1, -1.0 ± 4.5 mas |
| 2004, one exposure of 120 s | -7, -7 mas, uncertain by about 8 mas |

So the match holds, and the finding's 14 mas scale is cautious.

**Chance.** Judged by the sources within 2, 5 and 20 arcsec, an unrelated one as bright as 24.5 mag falls within 34 mas in 0.02 to 0.06% of cases, as the finding says (0.02%). Judged only by the bright clump around the site, it is about 1%.

**Brightness.**

| Date | Filter | This check (AB) | The finding (AB) |
|---|---|---:|---:|
| June 2004 | F814W | 23.78 (23.65 to 23.88) | 23.88 to 24.08 |
| May 2019 | F814W | 24.14 (24.12 to 24.17) | 24.21 to 24.33 |
| August 2020 | F555W | 26.78 to 26.98 | 26.38 to 26.97 |

**Not shown to vary.** We find the source 0.36 mag brighter in 2004 than in 2019, like the finding's 0.33 with DOLPHOT. But 351 stars of similar brightness scatter by 0.28 mag in the same comparison, and 25% of them change as much. (Their median is 0.11 mag fainter in 2004, and we count from there.) This supports the finding's caution.

**Colour.** Our F555W values favour the fainter end of the finding's range. The source is then very red, with F555W minus F814W of about 2.7, if it did not change between 2019 and 2020. That is near the red end of the finding's 2.3 to 2.8.

**Limits.** None of this shows that the source was the star that exploded. Only its disappearance can. The Hubble image of 12 November 2026 that can test this is not public until 12 May 2027. Our brightness uses a standard correction for the light outside the fitting circle, good to a few hundredths of a magnitude. We did not check the mass estimate.
