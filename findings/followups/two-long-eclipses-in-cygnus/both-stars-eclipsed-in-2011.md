---
parent: two-long-eclipses-in-cygnus
id: both-stars-eclipsed-in-2011
title: "Both long-period stars in Cygnus were also caught in eclipse in 2011, and the 878-day period holds"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "Older surveys caught both stars in eclipse. Palomar saw star two fade in June 2011, which settles its period at 878.1 days. Pan-STARRS saw star one 27% fainter in May 2011, where its 2,426-day period puts a third main eclipse."
reproduce:
  command: cd findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011 && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/chart.csv
      label: The numbers in the chart
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/run.sh
      label: "Runs every test"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/see.py
      label: "Loads the light curves"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/fitb.py
      label: "Star two: eclipse fit and other periods"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/fitb.txt
      label: "Output"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/nov.py
      label: "Star two: ASAS-SN in November 2025"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/nov.txt
      label: "Output"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/cats.py
      label: "Star two: single ZTF pictures, November 2025"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/cats.txt
      label: "Output"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/ap.py
      label: "Loads the Gaia positions"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/posb.py
      label: "Both stars: orbit in the Gaia positions"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/posb_a.txt
      label: "Output"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/posb_b.txt
      label: "Output"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/ps1.py
      label: "Star one: Pan-STARRS with neighbours"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/ps1.txt
      label: "Output"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/fita.py
      label: "Star one: eclipse fit"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/fita.txt
      label: "Output"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/neo.py
      label: "Both stars: NEOWISE"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/neo.txt
      label: "Output"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/chart.py
      label: "Chart data"
    - path: findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/chart.txt
      label: "Output"
  data_inputs: "PTF and ZTF light curves and ZTF pictures, NEOWISE (IRSA); Pan-STARRS DR2 detections (MAST); Gaia DR4 epoch photometry and positions (ESA); ASAS-SN Sky Patrol V3"
evidence:
  - label: "Star two (2163071085066383104), new eclipse"
    value: "9 to 13 June 2011, Palomar Transient Factory"
  - label: "Star two, period"
    value: "878.12 +- 0.06 d"
  - label: "Star two, one eclipse every 1,756 d"
    value: "misfit 71 worse, ruled out"
  - label: "Star two, next eclipse"
    value: "10 April 2028, 16:00 UTC +- 8 hours"
  - label: "Star one (2062734532990325632), new eclipse"
    value: "15 May 2011, Pan-STARRS, 27% fainter in two readings"
  - label: "Star one, period"
    value: "2,426.3 +- 0.8 d"
  - label: "Star one, next main eclipse"
    value: "middle 14 April 2031 +- 1 d"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/two-long-eclipses-in-cygnus/code/both-stars-eclipsed-in-2011/chart.csv", "x": "x", "y": ["s1", "s2", "s3"]}
    mode: "scatter"
    x_label: "Days from the middle of the eclipse (period 878.115 days)"
    y_label: "Star two: light lost (magnitudes)"
    series:
      - label: "June 2011, PTF red (new)"
        style: points
        points:
          [[-15.51, 0.003], [-13.46, -0.001], [-3.54, -0.004], [-2.57, 0.068], [-1.44, 0.181], [-0.65, 0.178], [-0.6, 0.191], [0.44, 0.18],
           [5.33, -0.004], [5.49, 0.002], [7.33, 0.017], [7.41, 0.011], [8.33, 0.009], [8.54, 0.014], [10.32, -0.008], [10.58, -0.005]]
      - label: "August 2018, ZTF red"
        style: points
        points:
          [[-15.88, 0.009], [-13.89, 0.005], [-11.81, 0.004], [-9.9, 0.014], [-8.85, -0.005], [-7.86, -0.003], [-4.9, -0.004], [-3.87, 0],
           [-2.95, 0.024], [-1.91, 0.246], [-0.99, 0.226], [0.1, 0.212], [1.08, 0.222], [2.01, 0.256], [4.04, 0.01], [5.08, 0.019],
           [5.98, -0.017], [7.1, 0.008], [8.1, 0.011], [9.06, -0.012], [9.97, 0.017], [11.06, 0.004], [12.08, -0.003], [13.08, -0.01],
           [14.06, 0.001], [15.1, 0.03], [15.97, -0.01]]
      - label: "June 2023, ZTF red"
        style: points
        points:
          [[-15.03, 0.018], [-12.04, 0], [-7.03, -0.002], [-5.11, 0.015], [-3.07, -0.007], [-0.1, 0.217], [2.98, 0.022], [4.93, 0.01],
           [6.99, -0.016], [9.97, 0.006]]
---

## Findings

**Both stars were caught in eclipse once more, years before the data used in the finding. The Palomar Transient Factory (PTF) saw star two fade in June 2011. That settles its period at 878.1 days and rules out the simple alternative of one eclipse every 1,756 days. Pan-STARRS saw star one 27% fainter on 15 May 2011, right where its period puts a third main eclipse.**

Star one is Gaia DR4 2062734532990325632. Star two is Gaia DR4 2163071085066383104.

**1. Star two: a third eclipse, in June 2011**

| Night (UTC) | Light lost in PTF red (magnitudes) |
|---|---|
| 9 June 2011 | 0.00 |
| 10 June | 0.07 |
| 11 June | 0.18 |
| 12 June | 0.18, 0.19 |
| 13 June | 0.18 |
| 18 June and later | −0.01 to 0.02 |

This is three cycles of 878 days before the eclipse of August 2018. Counted in steps of 1,756 days it would be one and a half cycles, so a star with one eclipse every 1,756 days should have been bright.

One flat-bottomed dip fits PTF, ZTF and Gaia together (misfit 83 for 138 points):

| | Finding | This check |
|---|---|---|
| Period | about 877.6 d | 878.12 ± 0.06 d |
| Length, first to last contact | at least 5 d | 5.5 ± 0.4 d |
| Full depth lasts | not given | 4.2 ± 0.4 d |
| Next eclipse, middle | about April 2028 | 10 April 2028, 16:00 UTC ± 8 hours |

The eclipse is deeper in blue light: 0.37 magnitudes in ZTF green, 0.23 in ZTF red and 0.16 in Gaia red. So the star that gets hidden is the bluer one. The flat bottom suggests that it is hidden completely.

**2. Star two: a weak sign of the eclipse of November 2025**

The period puts an eclipse on 14 November 2025. ASAS-SN has one night inside it, 16 November, with 57 ± 19% of the light missing. That is 2.9 times the error, and too deep, but the error is large. Of 535 nights with similar or better errors, only two are this significant. The other one lies in the known eclipse of June 2023. Single ZTF pictures show the star at normal light on 11 November and again on 24 November, with none in between. That agrees with the prediction, but does not prove the eclipse.

**3. Star two: the same orbit in Gaia's positions**

Gaia DR4 lists 902 ± 25 days and calls it poorly fixed. We fitted the single position measurements again, for a set of chosen periods. A lower misfit is better.

| Orbit | Misfit for 89 passes |
|---|---|
| none | 114 |
| 439 d | 99 |
| 800 d | 61 |
| **878 d** | **48** |
| 950 d | 49 |
| 1,200 d | 83 |
| 1,756 d | 90 |

An 878-day orbit improves the misfit by 66. When we shuffled what was left over eight times, the gain was only 2 to 9. This also speaks against the last way to keep 1,756 days, which is two similar eclipses exactly half an orbit apart.

**4. Star one: a third main eclipse, in May 2011**

Gaia and ZTF alone give a period of 2,426.3 ± 0.8 days and put a main eclipse in the middle of May 2011. Pan-STARRS looked at the star twice that month, 18 minutes apart:

| Night (UTC) | Light in the z filter, 1 = normal |
|---|---|
| 26 May 2010 | 0.99 to 1.03 |
| 8 November 2010 | 1.01 |
| **15 May 2011** | **0.73 and 0.72** |
| 10 May 2012 | 1.00 |
| 22 October 2012 | 0.97 and 0.94 |

Three ways of measuring the brightness agree (0.72 to 0.73). The loss of 0.35 magnitudes matches the 0.36 that Gaia's red filter shows in the later eclipses. In every solution of our fit the star is at least 80% of the way into the eclipse on that day. The finding had seen only two main eclipses. This is the third.

| | Finding | This check |
|---|---|---|
| Period | 2,429 ± 6 d | 2,426.3 ± 0.8 d |
| Length | about 52 d | 61 d from first to last contact, 43 d at half depth |
| Next main eclipse, middle | about April 2031 | 14 April 2031 ± 1 d |
| Next other eclipse | about August 2028 | near 29 July 2028, uncertain by weeks |

## Controls

- **Neighbours of star one.** 17 stars within 0.02 degrees have 35 good Pan-STARRS readings in the same pictures of 15 May 2011. Their middle value is 0.998 and the lowest is 0.968. In all 162 readings of these stars, none is below 0.965.
- **Blind prediction for star one.** The fit that predicts May 2011 does not use the Pan-STARRS readings.
- **Shorter periods for star two.** We tried a half to a twelfth of 878 days. Each has a misfit at least 263 worse.
- **Steady stars in the ZTF pictures.** The November 2025 brightness is measured against steady stars in the same pictures. They scatter by less than 0.03 magnitudes on most nights, and by 0.09 on two poor ones.

## Tests that did not settle anything

- Gaia's positions show no clear orbit for star one. They cover 1,896 days, less than one period, and 1,800 or 3,500 days fit as well as 2,431.
- NEOWISE never looked during a main eclipse of star one or an eclipse of star two. The nearest visits were 59 and 20 days away.
- Gaia's speeds for both stars are too uncertain or are flagged as invalid.
- Star one's other eclipse should also have come near December 2021. ZTF has no nights then.

## Limits

- Star one's eclipse of 2011 rests on one night, in one filter. At magnitude 13.6 in z the star is bright for Pan-STARRS, but it was fainter on that night, not brighter, and the quality marks are good.
- Star one's other eclipse is still known from a single Gaia visit in April 2015.
- PTF red and ZTF red are not the same filter, so small differences in depth mean nothing.
- Star one is not in the PTF light curves or the ASAS-SN catalogue, so neither can check its eclipse of 2011.

## Next steps

- Watch star two (magnitude 15.4) from 7 to 14 April 2028, in two filters. The fades at the start and end last only about half a day and would fix the sizes of the stars.
- Watch star one from early June to mid-September 2028. The timing and length of the other eclipse give the shape of the orbit.
- A few spectra of each star, spread over the orbit, would give the masses.
