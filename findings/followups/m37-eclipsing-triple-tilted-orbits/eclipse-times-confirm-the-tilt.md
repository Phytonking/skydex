---
parent: m37-eclipsing-triple-tilted-orbits
id: eclipse-times-confirm-the-tilt
title: "M37 triple: the eclipse times follow the wide orbit and confirm the strong tilt"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "Eclipse times from TESS, ZTF and Gaia follow the 1139-day orbit: the delay is 1.03 +- 0.11 times the size predicted from Gaia positions. With the times, the wide orbit is tilted by 18 to 32 degrees (3 sigma), so the two orbits differ by at least 53 degrees, not 45."
reproduce:
  command: cd findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/chart.csv
      label: The numbers in the chart
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/run.sh
      label: "Runs every test"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/tap.py
      label: "Gaia archive query"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/sunclock.py
      label: "TESS clock"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/psf.py
      label: "Light of the star alone, field stars fitted"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/psf.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/lc.py
      label: "Light curves and trends"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/lc.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/mid.py
      label: "Time of every eclipse in TESS"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/mid.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/eph.py
      label: "Reads the ZTF light curves"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/times.py
      label: "Eclipse times from ZTF and Gaia"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/times.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/astro.py
      label: "Wide orbit from the Gaia positions"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/astro.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/joint.py
      label: "Positions and eclipse times together"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/joint.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/shift.py
      label: "Controls of the timing test"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/shift.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/harsh.py
      label: "Limit on the wide tilt under other error treatments"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/harsh.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/ctrl.py
      label: "Five nearby eclipsing stars"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/ctrl.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/close.py
      label: "Tilt of the close orbit from TESS"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/close.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/big.py
      label: "Scan over tilt and size ratio"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/big.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/two.py
      label: "Loads the Gaia spectra"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/tpl.py
      label: "Template stars"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/tpl.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/one.py
      label: "Swing with a free spectrum"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/one.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/spec.py
      label: "Swing and line width with template stars"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/spec.txt
      label: "Output"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/lines.py
      label: "Chart data, masses, forecast"
    - path: findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/lines.txt
      label: "Output"
  data_inputs: "TESS full-frame cutouts, sectors 19, 44, 45, 59, 71 and 72 (MAST); ZTF light curves (IRSA); Gaia DR4 epoch photometry, single spectra and field stars (ESA); the 78 Gaia positions from the table of the entry"
evidence:
  - label: "Eclipse times against a steady clock"
    value: "chi-squared 112 for 13; with the orbit at a tilt of 25 degrees, 8"
  - label: "Size of the delay"
    value: "1.03 +- 0.11 of the size predicted from Gaia positions alone"
  - label: "Tilt of the wide orbit"
    value: "18 to 32 degrees at 3 sigma (entry: at most 40)"
  - label: "Tilt of the close orbit, TESS alone"
    value: "above 85.5 degrees at 3 sigma (entry, ZTF and Gaia: 85.05)"
  - label: "Angle between the orbits"
    value: "at least 53 degrees; 50 with the harshest errors (entry: at least 45)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/m37-eclipsing-triple-tilted-orbits/code/eclipse-times-confirm-the-tilt/chart.csv", "x": "x", "y": ["s1", "s2", "s3"], "line": ["s4"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Eclipses late against a steady clock (minutes)"
    series:
      - label: "TESS"
        style: points
        points:
          [[2019.94, 1.63], [2021.81, -1.13], [2021.88, -1.38], [2022.94, 0.32], [2023.83, 2.98], [2023.9, 2.54]]
      - label: "ZTF"
        style: points
        points:
          [[2018.78, -1.24], [2019.66, -3.95], [2020.59, 2.88], [2021.44, 2.64], [2022.52, 1.1], [2023.78, 9.02], [2024.48, 4.38]]
      - label: "Gaia"
        style: points
        points:
          [[2015.3, -1.95], [2017.32, 3.37]]
      - label: "Wide orbit at a tilt of 25 degrees"
        style: line
        points:
          [[2014.93, 1.513], [2015.03, 1.138], [2015.13, 0.744], [2015.23, 0.336], [2015.43, -0.491], [2015.53, -0.893], [2015.63, -1.274], [2015.73, -1.622],
           [2015.83, -1.922], [2015.93, -2.154], [2016.03, -2.297], [2016.13, -2.321], [2016.23, -2.196], [2016.33, -1.892], [2016.43, -1.4], [2016.53, -0.743],
           [2016.73, 0.758], [2016.83, 1.432], [2016.93, 1.989], [2017.03, 2.414], [2017.13, 2.712], [2017.23, 2.894], [2017.33, 2.973], [2017.43, 2.962],
           [2017.53, 2.874], [2017.63, 2.718], [2017.73, 2.503], [2017.83, 2.239], [2017.93, 1.934], [2018.03, 1.593], [2018.13, 1.224], [2018.23, 0.833],
           [2018.33, 0.428], [2018.53, -0.399], [2018.63, -0.804], [2018.73, -1.191], [2018.83, -1.548], [2018.93, -1.86], [2019.03, -2.109], [2019.13, -2.274],
           [2019.23, -2.327], [2019.33, -2.238], [2019.43, -1.976], [2019.53, -1.525], [2019.63, -0.901], [2019.73, -0.164], [2019.83, 0.595], [2019.93, 1.291],
           [2020.03, 1.876], [2020.13, 2.331], [2020.23, 2.656], [2020.33, 2.863], [2020.43, 2.964], [2020.53, 2.972], [2020.63, 2.9], [2020.73, 2.758],
           [2020.83, 2.556], [2020.93, 2.302], [2021.03, 2.005], [2021.13, 1.671], [2021.23, 1.308], [2021.33, 0.922], [2021.43, 0.519], [2021.63, -0.308],
           [2021.73, -0.715], [2021.83, -1.107], [2021.93, -1.472], [2022.03, -1.795], [2022.13, -2.06], [2022.23, -2.246], [2022.33, -2.327], [2022.43, -2.272],
           [2022.53, -2.051], [2022.63, -1.642], [2022.73, -1.052], [2022.83, -0.333], [2022.93, 0.429], [2023.03, 1.145], [2023.13, 1.757], [2023.23, 2.241],
           [2023.33, 2.594], [2023.43, 2.826], [2023.53, 2.95], [2023.63, 2.977], [2023.73, 2.922], [2023.83, 2.795], [2023.93, 2.605], [2024.03, 2.363],
           [2024.13, 2.075], [2024.23, 1.748], [2024.33, 1.391], [2024.43, 1.009], [2024.53, 0.61], [2024.83, -0.626], [2024.93, -1.022], [2025.03, -1.394],
           [2025.13, -1.727], [2025.23, -2.007], [2025.33, -2.213], [2025.43, -2.319], [2025.53, -2.298], [2025.63, -2.116], [2025.73, -1.75], [2025.83, -1.197],
           [2025.93, -0.5], [2026.03, 0.26], [2026.13, 0.993], [2026.23, 1.631], [2026.33, 2.144], [2026.43, 2.526], [2026.53, 2.785], [2026.63, 2.931],
           [2026.73, 2.979], [2026.83, 2.941], [2026.93, 2.829], [2027.03, 2.652], [2027.13, 2.421], [2027.23, 2.142], [2027.33, 1.824], [2027.43, 1.473],
           [2027.53, 1.096], [2027.63, 0.7], [2027.73, 0.291], [2027.93, -0.535], [2028.03, -0.935], [2028.13, -1.314], [2028.23, -1.657], [2028.33, -1.951],
           [2028.43, -2.175], [2028.53, -2.306], [2028.63, -2.315], [2028.73, -2.172], [2028.83, -1.848], [2028.93, -1.335], [2029.03, -0.664], [2029.13, 0.09],
           [2029.23, 0.836], [2029.33, 1.499], [2029.43, 2.041], [2029.53, 2.452], [2029.63, 2.737], [2029.73, 2.907], [2029.83, 2.976], [2029.93, 2.956]]
---

## Findings

**The eclipses of the M37 triple run early and late just as the 1139-day orbit demands. This confirms the third star, and it confirms the strong tilt with data the entry could not use.** The entry measured the wide orbit from Gaia positions alone. Its eclipse times jumped by 3 to 4 minutes between TESS sectors, so they decided nothing. An earlier timing study by A. Boubée, cited in the entry, found no clear shift either. We measured the times again. Neighbouring sectors now agree within half a minute.

When the pair swings toward us, its eclipses come early; when it swings away, they come late. The size of this delay depends on the tilt of the wide orbit: about 2 minutes either way at 20 degrees, but 6 at 50 degrees.

| | Entry | This check |
|---|---|---|
| Wide orbit, from the same 78 positions | 1139 days, tilt 22.6 degrees | 1139 days, tilt 20 to 25 degrees |
| Eclipse times | neither support nor contradict | **steady clock: chi-squared 112 for 13; with the orbit at 25 degrees: 8** |
| Size of the delay against the prediction from positions | – | **1.03 ± 0.11** |
| Tilt of the wide orbit (3 sigma) | at most 40 degrees | **18 to 32 degrees** |
| Tilt of the close orbit (3 sigma) | at least 85.05 degrees (ZTF, Gaia) | **at least 85.5 degrees (TESS alone)** |
| Angle between the orbits (3 sigma) | at least 45 degrees | **at least 53 degrees** |
| Swing of the bright star | 65 ± 8 km/s; 27 to 79 with a second method | **64 ± 4 km/s** |

Misfit of positions and times together, for each tilt of the wide orbit (the clock is free):

| Tilt | 10° | 15° | 20° | 25° | 30° | 35° | 40° | 50° |
|---|---|---|---|---|---|---|---|---|
| Above the best | 41 | 19 | 5 | 0 | 4 | 19 | 46 | 141 |

**Masses.** With 1.65 to 1.95 suns for the bright star, as in the entry, the close companion has 0.7 to 0.8 suns. The third star has 0.8 to 0.9 if it gives no light.

## Controls

- **Nothing from the times.** We took the orbit from the positions alone and only set the clock and the side from which we see the orbit. Chi-squared of the times falls from 112 to 23. From the other side it is 373. Positions alone cannot tell the two sides apart.
- **Orbit moved in time.** Moved by 0.1 to 0.8 of its period, the orbit gives 103 to 527. Moved by 0.9 it gives 31, still worse than 23.
- **Any period.** With period, size and phase free, the times alone choose 1,110 to 1,330 days.
- **TESS apart from the rest.** TESS alone falls from 80 to 15. ZTF and Gaia alone fall from 10.8 to 3.2, which agrees but proves little.
- **Harsher errors.** We always add 0.3 minutes to the TESS errors. With 1 minute the wide tilt is 10 to 35 degrees, so the angle is at least 50. Without the worst pass, or the three worst, the upper limit is 32 to 33. Without ZTF and Gaia times it is 34.
- **Light of the third star.** If it shines, the pair's true orbit is larger than the one Gaia sees. Then the delay needs a smaller tilt (upper limit 26 degrees if the orbit is 1.3 times larger), and the angle grows.
- **Nearby eclipsing stars.** We ran five through the same steps. Three keep steady time within 0.6 minutes. One drifts by up to 1.8 minutes in a similar pattern, but at about half the size; it may have a third star of its own, or share an error we do not know. One jumps by up to 9 minutes and is of no use.
- **Which star is eclipsed.** The tilt of the close orbit assumes that the small star crosses the bright one. Gaia's table lists lines 146 ± 56 km/s broad, which would not fit a star that turns with a 2.4-day orbit. Such a star should show about 40 km/s. With template stars we find narrow lines: 5 to 20 km/s of extra width fits best, 40 is worse by 7 and 90 by 43. The bright star swings in step with the eclipses, by 157 in chi-squared; 300 shuffles of the dates give at most 72. So it is the eclipsed star.
- **Large companion.** In TESS, companions between 0.85 and 2 times the size of the eclipsed star miss by 170 or more at every tilt. So the reading with a tilt of 78 degrees, which the entry thought unlikely, is out.

## Limits

- The entry's 78 positions are used as they are. We did not rebuild them from the Gaia archive.
- In sectors 45, 71 and 72 our fit could not share the light well between close neighbours, so eclipse depths there are wrong by a common factor. Times do not depend on that. A simple aperture shows the same pattern, but gives 0.9 instead of 1.9 minutes for sector 59.
- We left out sector 73, where the star sits at the edge of the detector.
- TESS covers only four epochs, and the clock itself has two free numbers. The test is strong because the orbit comes from elsewhere.
- The pull of the third star also shifts eclipses directly. We estimate less than about half a minute and did not model it.
- Our first scan for large companions got stuck in poor fits. The numbers here come from a direct scan over the star's size.

## Next steps

- The orbit predicts eclipses 3.0 minutes late around September 2026 and 2.3 minutes early around mid-2028, on a clock with a period of 2.3980088 days. Two good nights, a year or more apart, would test this.
- Spectra good to 1 km/s would show the pair's own swing around the third star.
