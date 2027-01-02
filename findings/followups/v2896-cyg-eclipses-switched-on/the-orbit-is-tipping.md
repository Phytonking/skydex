---
parent: v2896-cyg-eclipses-switched-on
id: the-orbit-is-tipping
title: "V2896 Cygni: the eclipses fade because the orbit is tipping, by about a third of a degree a year"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The eclipses fade because the orbit is tipping, not because of extra light. Eclipse shapes in eight TESS sectors prefer tilt by 129 in chi-squared. The tilt falls by 0.37 +- 0.03 degrees a year, and Gaia readings of 2014 to 2020 give 0.30 +- 0.10. No third star is seen yet."
reproduce:
  command: cd findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/chart.csv
      label: The numbers in the chart
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/run.sh
      label: "Runs every test"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/sunclock.py
      label: "TESS clock"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/lc.py
      label: "TESS light curves of eight sectors"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/lc.txt
      label: "Output"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/tilt.py
      label: "Tilt against extra light"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/tilt.txt
      label: "Output"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/sims.py
      label: "Made-up eclipses"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/sims.txt
      label: "Output"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/sims2.py
      label: "Made-up eclipses without the 30-minute sectors"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/sims2.txt
      label: "Output"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/subset.py
      label: "Sectors left out"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/subset.txt
      label: "Output"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/rate.py
      label: "Rate of the tilt"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/rate.txt
      label: "Output"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/gph.py
      label: "Gaia brightness on the eclipse clock"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/gph.txt
      label: "Output"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/gfit.py
      label: "Tilt in Gaia"
    - path: findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/gfit.txt
      label: "Output"
  data_inputs: "TESS full-frame cutouts, sectors 14, 15, 41, 54, 55, 75, 81, 82 (MAST); Gaia DR4 epoch photometry of source 2059027048526862208 (ESA); eclipse period and time from the entry"
evidence:
  - label: "Tilt against extra light (TESS)"
    value: "tilt fits better by 129 in chi-squared"
  - label: "Made-up eclipses"
    value: "extra light always recognised (54 of 54), tilt always recognised (54 of 54)"
  - label: "Tilt in TESS"
    value: "80.7 degrees in 2019, 78.9 in 2024; -0.37 +- 0.03 a year"
  - label: "Tilt in Gaia, 2014 to 2020"
    value: "-0.30 +- 0.10 degrees a year"
  - label: "Without the two 30-minute sectors"
    value: "tilt better by 24; made-up sets give 15 to 51 for tilt, -57 to -35 for extra light"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/v2896-cyg-eclipses-switched-on/code/the-orbit-is-tipping/chart.csv", "x": "x", "y": ["s1"], "line": ["s2"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Tilt of the orbit (degrees, 90 is edge-on)"
    series:
      - label: "TESS, one point per sector"
        style: points
        points:
          [[2019.58, 80.632], [2019.654, 80.851], [2021.601, 80.095], [2022.558, 79.505], [2022.634, 79.7], [2024.121, 78.932], [2024.577, 78.917], [2024.648, 78.974]]
      - label: "Gaia 2014 to 2020, best straight line (level uncertain by 1 degree)"
        style: line
        points:
          [[2014.9, 83.208], [2020.1, 81.674]]
---

## Findings

**The eclipses are getting shallower because the orbit is tipping, and not because extra light is creeping in.** The entry left this open. The shape of the eclipses in TESS tells the two apart. Gaia shows the same change in earlier years.

Extra light makes an eclipse shallower but leaves its shape alone. A tipping orbit also changes the shape a little. We fitted the same two stars to all eight TESS sectors and let only one thing change from sector to sector.

| What changes | Misfit (chi-squared, about 1,600 points) |
|---|---|
| Nothing | 15,431 |
| Extra light | 1,326 |
| **Tilt** | **1,197** |
| Both | 1,196; the extra light then stays at 0.32 to 0.35 and the tilt does the work |

| | Entry | This check |
|---|---|---|
| Fade of the main eclipse, 2019 to 2024 | 0.30 to 0.26 mag | 0.29 to 0.25 mag |
| Cause | not settled | **tilt, better by 129 than extra light** |
| Tilt (90 is edge-on) | – | **80.7 degrees in 2019, 78.9 in 2024** |
| Rate in TESS | – | **−0.37 ± 0.03 degrees a year** (−0.30 to −0.42 in other versions) |
| Rate in Gaia, 2014 to 2020 | not used | **−0.30 ± 0.10 degrees a year** |
| Eclipses end | – | near 2070 if the rate stays the same, which it may not |

Gaia's data are new here. Gaia DR4 has 110 brightness readings of this star by itself, without the neighbour 6" away. In the middle of the second eclipse the star lost 0.24 to 0.25 mag in 2015 and 2016, and 0.22 in 2018 and 2019. So the fade was under way before TESS. Gaia alone cannot tell tilt from extra light.

A tipping orbit needs something that pulls on it. A third star is the usual reason. We did not find that star. But the eclipses are too shallow for two stars alone: about a third of the light in TESS does not belong to the pair. The neighbour gives only about 15%, by the entry.

## Controls

- **Made-up eclipses.** We made eclipse curves that fade by extra light or by tilt, with the real leftovers added, 54 sets each. With extra light, the fit preferred extra light every time, by 78 to 193. With tilt, it preferred tilt every time, by 104 to 193. The real data prefer tilt by 129.
- **Without the two sectors of 2019.** These have 30-minute exposures, which blur the eclipses. The blur is in our model, but we also left them out. Tilt is then better by 24. Made-up sets give 15 to 51 for tilt and −57 to −35 for extra light.
- **Leaving out each sector.** Tilt stays better by 88 to 127.
- **Other choices.** Three sizes of the aperture and three values for the darkening at the edge of the stars all prefer tilt, by 110 to 140.
- **Gaia.** The sizes of the stars come from TESS. In 60 redraws of the readings the rate was never zero or positive. All three Gaia colours give a falling tilt, −0.23 to −0.33 degrees a year.

## Tests that did not settle anything

- **Past of the system.** A straight line back to 1950 gives a main eclipse of 0.12 mag. The plates of the entry show none (−0.02 ± 0.02). So the rate was not always the same. That is normal for a tipping orbit, which swings like a wave.
- **Clock.** The eclipses keep time to about 40 seconds between 2019 and 2024. There is no sign of a third star in the timing in these years. We did not test the early minima of the 1980s.
- **Gaia's velocity orbit.** Gaia DR4 lists an orbit of 1.01 days from speeds. This is not the eclipse period, so we did not use it.

## Limits

- Our stars are round discs. The real ones are close together and a little stretched. We took out the part of the misfit that is the same in all sectors. Without that step tilt is still better, by 220.
- The exact tilt depends on how much extra light there is. In other versions it is up to a degree higher or lower. The change is safer than the value. Gaia's own eclipse fit gives 77.9 degrees.
- We did not check the Harvard plates.

## Next steps

- Tycho on the Hipparcos satellite measured this star 116 times from 1989 to 1993. These readings would show how deep the eclipses were between the plates and TESS. The archive was down when we tried.
- A spectrum with sharp detail could show the lines of a third star.
- TESS will see the star again. At this rate the main eclipse gets shallower by about 0.01 mag a year.
