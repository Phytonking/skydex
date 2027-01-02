---
parent: tic-152825734-triple
id: eclipses-were-much-shallower-in-2007
title: "TIC 152825734: the eclipses were much shallower in 2007, as the tipping orbit demands"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "Confirmed with data from ten years earlier. In SuperWASP (2006 to 2008) the eclipses were 6.9 and 9.6% deep, against 12.7 and 18.4% today. The finding's tipping orbit gives 7.5 and 10.1% for then. Seven Gaia visits from 2015 to 2019 agree."
reproduce:
  command: cd findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007 && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/getall.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/wget.py
      label: "Fetches SuperWASP files"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/asget.py
      label: "Fetches the ASAS-SN light curve"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/stars.txt
      label: "Name and place of the star"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/sunclock.py
      label: "Barycentric clock"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/lc.py
      label: "Brightness from TESS cutouts"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/wasp.py
      label: "SuperWASP light against the neighbours"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/wasp.txt
      label: "Output"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/mod.py
      label: "Depths of the finding at any date"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/mod.txt
      label: "Output"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/look.py
      label: "Folded light"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/asas.py
      label: "ASAS-SN light"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/depth.py
      label: "Depths in every survey, and controls"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/depth.txt
      label: "Output"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/tess.csv
      label: "TESS depths"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/gaia.py
      label: "Gaia visits inside eclipses, and the old clock"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/gaia.txt
      label: "Output"
    - path: findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/chart.py
      label: "Chart data"
  data_inputs: "SuperWASP DR1 (NASA Exoplanet Archive); TESS full-frame cutouts, sectors 1, 28, 68, 95, 96, 105, 106 (MAST); Gaia DR4 epoch photometry; ASAS-SN Sky Patrol V3; the finding's fit program and draws"
evidence:
  - label: "Depths in SuperWASP, 2006 to 2008"
    value: "6.9 +- 0.9% and 9.6 +- 1.1%"
  - label: "Finding's model for early 2007"
    value: "7.5% (6.8 to 8.3) and 10.1% (8.9 to 11.2)"
  - label: "Our TESS depths, 2026"
    value: "12.7% and 18.4%"
  - label: "Gaia visits inside eclipses, growing model"
    value: "misfit 12.8 for 7"
  - label: "Gaia visits, tilt held at 2026"
    value: "misfit 62.3 for 7"
  - label: "Today's eclipses planted in 90 neighbours"
    value: "12.6 +- 0.6% and 17.7 +- 0.6% found, as planted"
  - label: "Worst case with a neighbour's light"
    value: "8.9 +- 1.2% and 12.3 +- 1.4%"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-152825734-triple/code/eclipses-were-much-shallower-in-2007/chart.csv", "x": "x", "y": ["s2", "s3", "s4"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Depth of the deeper eclipse (% of the light)"
    series:
      - label: "TESS, one method"
        style: points
        points:
          [[2018.61, 15.195], [2020.62, 15.062], [2023.61, 16.664], [2025.6, 18.48], [2025.68, 18.574], [2026.49, 18.405], [2026.57, 18.416]]
      - label: "SuperWASP"
        style: points
        points:
          [[2007.1, 9.55]]
      - label: "ASAS-SN"
        style: points
        points:
          [[2016.7, 14], [2019.9, 12.62], [2024.6, 20.13]]
      - label: "Finding's model"
        style: line
        points:
          [[2005.36, 9.904], [2005.63, 9.989], [2006.73, 10.028], [2007, 10.041], [2007.27, 10.065], [2007.55, 10.618], [2007.82, 10.83], [2008.1, 10.844],
           [2009.19, 10.875], [2009.46, 10.891], [2009.74, 11.33], [2010.01, 11.647], [2010.29, 11.668], [2011.65, 11.723], [2011.93, 11.866], [2012.2, 12.45],
           [2012.48, 12.473], [2013.57, 12.508], [2014.12, 12.547], [2014.39, 13.28], [2014.67, 13.305], [2015.76, 13.339], [2016.04, 13.351], [2016.31, 13.375],
           [2016.58, 14.101], [2016.86, 14.135], [2017.13, 14.149], [2017.95, 14.172], [2018.5, 14.206], [2018.77, 14.965], [2019.05, 15.01], [2019.32, 15.025],
           [2020.42, 15.062], [2020.69, 15.089], [2020.96, 15.819], [2021.24, 15.86], [2021.51, 15.879], [2022.61, 15.922], [2022.88, 15.94], [2023.15, 16.548],
           [2023.43, 16.703], [2023.7, 16.72], [2025.07, 16.77], [2025.34, 17.136], [2025.62, 17.531], [2025.89, 17.548], [2026.99, 17.582]]
---

## Findings

**The eclipses really are growing because the pair's orbit is tipping. We found the star in data from 2006 to 2008, ten years before the finding's first measurement. As measured, the eclipses were then only about half as deep as today (at most two thirds, if a neighbour star hides part of them). That is what the finding's model gives for those years, although it never saw these data. Gaia's own brightness readings from 2015 to 2019 agree too.**

The finding uses depths from 2018 to 2026. Its tilt between the two orbits rests on them, and it warns that star spots can change depths too.

**1. SuperWASP, 2006 to 2008.** This survey has 11,066 readings of the star. Both eclipses show up at the right times.

| | Star A hidden | Star B hidden |
|---|---|---|
| Measured, 2006 to 2008 | 6.9 ± 0.9% | 9.6 ± 1.1% |
| Finding's model for early 2007 | 7.5% (6.8 to 8.3) | 10.1% (8.9 to 11.2) |
| Our TESS depths, 2026 | 12.7% | 18.4% |

(The model ranges are for its most likely family of solutions. The other three give nearly the same.)

**2. Gaia, 2015 to 2019.** Seven of Gaia's 91 visits fell well inside an eclipse. We compared each with the finding's model, with its own clock and delays.

| Model | Mean miss | Misfit for 7 visits |
|---|---|---|
| Growing eclipses (the finding) | -0.1% of the light | 12.8 |
| Orbit held at its 2026 tilt | -2.9% | 62.3 |

**3. TESS, measured again.** The finding used ready-made light curves up to 2023 and its own after that. It names this change as a possible cause of part of the growth. We took all seven sectors from the images in one way.

| Year | Star A hidden | Star B hidden |
|---|---|---|
| 2018.6 | 10.9% | 15.2% |
| 2020.6 | 11.3% | 15.1% |
| 2023.6 | 12.5% | 16.7% |
| 2025.6 | 13.2% | 18.5% |
| 2025.7 | 13.0% | 18.6% |
| 2026.5 | 12.7% | 18.4% |
| 2026.6 | 12.7% | 18.4% |

So the growth is +17% and +21% from 2018 to 2026 (finding +22% and +26%). It does not come from the change of method.

**4. The old clock.** The eclipses of 2006 to 2008 come 7.8 ± 4.1 minutes before a constant clock. The finding's model gives 3.3 minutes before. That fits, but it is a weak test.

## Controls

- **Planted eclipses.** We put today's eclipses (12.6 and 17.7%) into 90 neighbour stars in the SuperWASP data. They came back as 12.6 ± 0.6 and 17.7 ± 0.6%. So the survey would have shown deep eclipses. Shallow ones (7.8 and 10.3%) came back as 7.8 and 10.4%.
- **Nothing planted.** The same 90 stars give 0.1 ± 0.6% and 0.1 ± 0.7% at these times.
- **Light of a neighbour.** SuperWASP's wide aperture may take in a star 46 arcsec away. In the worst case it adds 29% and hides part of the depth. The true depths would then be 8.9 ± 1.2 and 12.3 ± 1.4%. For star B that is still well below today's 18.4%.
- **Color.** SuperWASP sees bluer light than TESS. In the blue-green data of ASAS-SN from 2022 to 2026, star A's eclipse is shallower (9.0 ± 1.2%) and star B's is not (20.1 ± 2.1%). So color cannot explain the shallow eclipse of star B in 2007. For star A, color and the neighbour together could explain most of the difference.
- **Shape.** Using the eclipse shape of 2026 instead of 2007 changes the old depths by less than 0.2%.

## Tests that did not settle anything

- **The size of the tilt.** All four families of solutions in the finding give the same old depths within 0.4%. So the old data support the tipping, but do not choose between them.
- **ASAS-SN alone.** Its depths grow too (star B: 12.6 ± 2.9% to 20.1 ± 2.1%), but with large errors.

## Limits

- Our eclipse shape and the predictions use the finding's own formulas and solutions. The measurements do not.
- The error of the SuperWASP depths comes from drawing whole nights again. Single seasons are too weak to show growth within 2006 to 2008.
- Three of the seven Gaia visits miss the model by 1.4 to 2.3% of the light. The star varies by 0.9% outside eclipse, and we did not model its spots.
- We did not repeat the three-body fit or the eclipse times of TESS.
- One web search found no earlier report on this star.

## Next steps

- Add the 2006 to 2008 depths to the three-body fit. They stretch the time span from 8 to 20 years.
- The eclipses should keep growing. The finding expects about 4% more in 2028.
