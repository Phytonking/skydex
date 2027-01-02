---
parent: v507-mon-fading-eclipses
id: the-orbit-is-tipping
title: "V507 Mon: the eclipses fade because the orbit is tipping, and TESS alone predicts the depths seen since 2014"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The eclipses fade because the orbit is tipping, by about 0.4 degrees a year. Tilt fits TESS better than extra light by 705 in chi-squared. The tilt from TESS alone predicts a 13.4% eclipse in 2015; ASAS-SN saw 13.5 +- 0.4%. At this rate the eclipses end about 2037 to 2040."
reproduce:
  command: cd findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/chart.csv
      label: The numbers in the chart
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/run.sh
      label: "Runs every test"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/tap.py
      label: "Gaia archive query"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/sunclock.py
      label: "TESS clock"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/psf.py
      label: "Light of the star alone, all field stars fitted"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/psf.txt
      label: "Output"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/lc.py
      label: "Light curves and trends"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/lc.txt
      label: "Output"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/tilt.py
      label: "Tilt against extra light"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/tilt.txt
      label: "Output"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/sims.py
      label: "Made-up eclipses"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/sims.txt
      label: "Output"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/more.py
      label: "Wave between eclipses, eclipse times, rate"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/more.txt
      label: "Output"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/seasons.py
      label: "Prediction for ASAS-SN, ZTF and Gaia, chart data"
    - path: findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/seasons.txt
      label: "Output"
  data_inputs: "TESS full-frame cutouts, sectors 6, 33, 87, 111 (MAST); Gaia DR4 positions and brightness of field stars (ESA); seasonal depths of ASAS-SN, ZTF and Gaia and TESS light curves from the tables of the entry"
evidence:
  - label: "Tilt against extra light (TESS)"
    value: "tilt fits better by 705; made-up sets always name the right cause (108 of 108)"
  - label: "Rate of the tilt"
    value: "-0.37 degrees a year (-0.35 to -0.58 with other star models)"
  - label: "Main eclipse in 2015"
    value: "13.4% predicted from TESS alone; ASAS-SN 13.5 +- 0.4%"
  - label: "13 ASAS-SN seasons, nothing adjusted"
    value: "chi-squared 12; a steady depth gives 317"
  - label: "Length of the main eclipse"
    value: "2.39 +- 0.02 hours in 2018, 1.87 +- 0.03 in 2026"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/v507-mon-fading-eclipses/code/the-orbit-is-tipping/chart.csv", "x": "x", "y": ["s1", "s2", "s3"], "line": ["s4"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Light lost in the main eclipse (%)"
    series:
      - label: "ASAS-SN"
        style: points
        points:
          [[2015.08, 13.5], [2015.98, 11.7], [2016.96, 9.8], [2018.03, 11.8], [2018.95, 9.5], [2019.9, 9.6], [2021.07, 8.2], [2022.16, 7.4],
           [2023.04, 6.7], [2024.12, 6.2], [2025.03, 5.9], [2025.93, 4.3], [2026.79, 2.1]]
      - label: "ZTF"
        style: points
        points:
          [[2018.27, 10.8], [2018.88, 11.1], [2020.03, 10.3], [2021.04, 8.8], [2021.95, 9.8], [2022.85, 6.8], [2025, 5.6]]
      - label: "Gaia"
        style: points
        points:
          [[2015, 15.1], [2019.37, 10], [2019.89, 10.2]]
      - label: "Predicted by the tilt from TESS alone"
        style: line
        points:
          [[2014.5, 13.829], [2015, 13.438], [2015.5, 13.026], [2016, 12.582], [2016.5, 12.031], [2017, 11.604], [2017.5, 11.222], [2018, 10.809],
           [2018.5, 10.312], [2019, 9.872], [2019.5, 9.517], [2020, 9.13], [2020.5, 8.656], [2021, 8.251], [2021.5, 7.919], [2022, 7.553],
           [2022.5, 7.035], [2023, 6.746], [2023.5, 6.435], [2024, 6.08], [2024.5, 5.636], [2025, 5.365], [2025.5, 5.065], [2026, 4.686],
           [2026.5, 4.366], [2027, 4.106], [2027.5, 3.798], [2028, 3.45], [2028.5, 3.222], [2029, 2.953], [2029.5, 2.629], [2030, 2.426],
           [2030.5, 2.179], [2031, 1.907], [2031.5, 1.722], [2032, 1.444], [2032.5, 1.285], [2033, 1.102], [2033.5, 0.898], [2034, 0.752],
           [2034.5, 0.573], [2036, 0.187], [2037, 0.029], [2037.5, 0], [2038, 0]]
---

## Findings

**The eclipses of V507 Mon fade because its orbit is tipping. The tilt falls by about 0.4 degrees a year. Extra light is ruled out as the main cause.** The entry called the cause unknown and a tipping orbit a fit. We measured the TESS images again in our own way, fitted both explanations, and tested the better one on years that TESS did not see.

| What changes from sector to sector | Misfit (chi-squared, 480 points) |
|---|---|
| Nothing | 21,617 |
| Extra light | 1,921; it would have to grow from 2% to 62% of all light |
| **Tilt** | **1,216** |
| Both | 1,218; the extra light then stays at 6 to 12% |

| | Entry | This check |
|---|---|---|
| Length of the main eclipse, 2018 to 2026 | 2.35 to 1.81 hours | **2.39 ± 0.02 to 1.87 ± 0.03 hours** |
| Cause | unknown; a tipping orbit would fit | **tipping orbit, better by 705 than extra light** |
| Rate of the tilt | 5 to 6.5 degrees since 2015 (about 0.5 a year) | **−0.37 degrees a year** (−0.35 to −0.58 with other star models) |
| Main eclipse in 2015, predicted from TESS alone | – | **13.4%; ASAS-SN saw 13.5 ± 0.4%, Gaia 15.1 ± 0.7%** |
| Eclipses end | – | about 2037 to 2040 if the rate stays the same |

The prediction is the strongest test. The tilt comes only from the four TESS sectors of 2018 to 2026. Carried back and forward, it gives the depth in every one of the 13 ASAS-SN seasons from 2014 to 2026: chi-squared is 12 for 13 seasons, with nothing adjusted. A steady depth gives 317. ZTF and Gaia follow the same line if their depths are 9 to 11% larger, which is within the uncertainty of our TESS depths. Two other versions of the star model give 25 and 45 for ASAS-SN as predicted, and 13 and 15 after one scale of 6 to 10% for all seasons. So the trend is firm, and the exact match in size is partly luck.

If the rate holds, the main eclipse takes 3.0% of the light in 2029, 1.9% in 2031 and 1.1% in 2033.

## Controls

- **Made-up eclipses.** We made eclipses that fade by extra light or by tilt, with the real leftovers added, 54 sets each. The fit named the right cause every time, by 521 or more. The rate came back as −0.365 ± 0.007 degrees a year.
- **Light between eclipses.** It rises and falls by 1.2 to 1.3% once per orbit in all four sectors. Extra light would have washed this out. For extra light to be the cause, the true size of this wave would have to grow from 1.3% to 3.2% in step.
- **Star model.** With the part of the misfit taken out that is the same in all sectors, tilt is still better, by 95. Two other values for the darkening at the edge of the stars give 101 and 115. In this version the fit with both changes free did not settle (950, worse than tilt alone), so we do not use it.
- **Neighbours.** Other stars give more than half of the light in a simple aperture. We fitted all 73 Gaia stars of the field in the images and held the neighbours at their mean light. In the simple aperture itself the two explanations are nearly level (325 and 336), so this step matters.

## Tests that did not settle anything

- **Eclipse times.** In the sector of late 2026 the main eclipse comes early, by 2.4 ± 0.3 minutes in our data. The other three sectors agree within half a minute. But the table of the entry gives 1.3 ± 0.4 minutes with the same fit, and a simple aperture 3.4 ± 0.7. So the size depends on the method. It may be a first sign of a third star, or an effect of the images. New times can tell.

## Limits

- Our TESS depths are 7 to 14% smaller than those of the entry with the same fit. The difference comes from how the neighbours are removed. It does not change the trend or the length.
- The stars are round discs in our model. The value of the tilt (about 72 degrees in 2018) depends on their sizes. In other versions it is 3 to 8 degrees higher. The change is safer.
- The depths of ASAS-SN, ZTF and Gaia are those of the entry. We did not measure them again, and we did not check the old plates.
- We did not find the third star that should cause the tipping.

## Next steps

- Times of the main eclipse, good to half a minute, in 2027 and 2028.
- Speeds of the bright star over one season, as the entry says.
