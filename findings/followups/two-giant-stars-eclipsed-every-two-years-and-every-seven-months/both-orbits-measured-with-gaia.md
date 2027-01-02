---
parent: two-giant-stars-eclipsed-every-two-years-and-every-seven-months
id: both-orbits-measured-with-gaia
title: "Two eclipsed giants: both orbits measured with Gaia, and an Aquila eclipse due in May 2027"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "Both clocks hold. Gaia speeds and positions add what was missing: the Cepheus pair is two giants on a round orbit, and the Aquila star gets its first orbit, clearly oval. Its second eclipse was seen a third time in 2025 and returns about 19 May 2027."
reproduce:
  command: cd findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/chart.csv
      label: The numbers in the chart
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/run.sh
      label: "Runs every test"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/lc2.py
      label: "All light of both stars"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/lc2.txt
      label: "Output"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/aql.py
      label: "Aquila star, eclipse by eclipse"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/aql.txt
      label: "Output"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/duo.py
      label: "One orbit for speeds and light"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/duo.txt
      label: "Output"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/mc.py
      label: "Uncertainties, sizes, next eclipses"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/mc.txt
      label: "Output"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/alone.py
      label: "Speeds alone"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/alone.txt
      label: "Output"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/ap.py
      label: "Reads Gaia positions"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/posi.py
      label: "Gaia positions against the orbits"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/posi.txt
      label: "Output"
    - path: findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/chart.py
      label: "Chart data"
  data_inputs: "ZTF light curves (IRSA); ASAS-SN Sky Patrol V3; Gaia DR4 photometry, single speeds, positions and orbit tables (ESA)"
evidence:
  - label: "Cepheus star, period"
    value: "210.605 +- 0.010 d, finding 210.61 +- 0.02 d"
  - label: "Cepheus star, orbit"
    value: "round: eccentricity below 0.02, giant swings by 28.4 +- 0.6 km/s"
  - label: "Cepheus star, if both weigh the same"
    value: "2.0 suns each, radii 40 and 12 suns"
  - label: "Aquila star, period"
    value: "730.14 +- 0.11 d, finding 730.2 +- 0.1 d"
  - label: "Aquila star, eccentricity"
    value: "0.54 +- 0.03, not measured before"
  - label: "Aquila star, Gaia positions with and without the orbit"
    value: "misfit 60 and 142 for 71 passes"
  - label: "Aquila star, next second eclipse"
    value: "19 May 2027, +- 0.3 d"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/two-giant-stars-eclipsed-every-two-years-and-every-seven-months/code/both-orbits-measured-with-gaia/chart.csv", "x": "x", "y": ["s2"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Days from the deep eclipse (Cepheus star)"
    y_label: "Speed along the line of sight (km/s)"
    series:
      - label: "Gaia visits"
        style: points
        points:
          [[-103.2, -61.8], [-90.9, -72.3], [-90.8, -77.4], [-80.3, -83.6], [-76.4, -83.1], [-75.4, -85.2], [-71.6, -84.9], [-36.3, -88.1],
           [-36.2, -100.3], [-34, -79.2], [-31.3, -81.8], [-29.4, -83.7], [-29.3, -86.9], [-17, -76.5], [-6.8, -70.2], [-6.7, -64.7],
           [-4.6, -61.7], [-0.4, -62.7], [3.3, -61.7], [22.6, -40.6], [22.6, -45.7], [23.7, -46.7], [23.8, -46.1], [25.6, -39.3],
           [34.9, -37], [39.1, -38.7], [39.2, -36.3], [43, -33.5], [59.2, -31.1], [59.3, -34.6], [65, -33.4], [77, -44.5],
           [77.1, -44.6], [86.5, -52.4], [91.9, -52.6], [92, -50.3], [93.7, -55.2]]
      - label: "Joint orbit"
        style: line
        points:
          [[-106, -61.86], [-98, -68.57], [-94, -71.82], [-90, -74.93], [-86, -77.87], [-82, -80.58], [-78, -83.04], [-74, -85.2],
           [-70, -87.04], [-66, -88.53], [-62, -89.64], [-58, -90.37], [-54, -90.71], [-50, -90.64], [-46, -90.17], [-42, -89.3],
           [-38, -88.06], [-34, -86.45], [-30, -84.49], [-26, -82.23], [-22, -79.68], [-18, -76.88], [-14, -73.88], [-10, -70.71],
           [-6, -67.43], [6, -57.33], [10, -54.04], [14, -50.87], [18, -47.87], [22, -45.07], [26, -42.51], [30, -40.25],
           [34, -38.29], [38, -36.68], [42, -35.44], [46, -34.58], [50, -34.11], [54, -34.05], [58, -34.39], [62, -35.14],
           [66, -36.27], [70, -37.77], [74, -39.62], [78, -41.8], [82, -44.27], [86, -47], [90, -49.94], [94, -53.06],
           [98, -56.32], [106, -63.04]]
---

## Findings

**Both clocks hold, and both stars now have an orbit. Gaia DR4 has single speeds and positions for each star, which the finding did not use. The Cepheus pair turns out to be two giants on a round orbit. The Aquila star gets its first measured orbit, and it is oval, as the finding suspected. Its second eclipse was weak evidence so far. ZTF saw it a third time in May 2025, and it should return about 19 May 2027.**

We fitted the speeds and all ZTF, ASAS-SN and Gaia light of each star together. The model is two round stars on one orbit, with an own share of light in each color.

**1. The Cepheus star**

| | This work | Finding |
|---|---|---|
| Period | 210.605 ± 0.010 d | 210.61 ± 0.02 d |
| Deep eclipse, green and red | 21% and 16% | 22% and 16% |
| Length | 13.1 ± 0.2 d, flat for 5.7 d | about 12 d |
| Shallow eclipse | 7.5% green, 7.7% red | 7% |
| Eccentricity | below 0.02 | "nearly round" |
| Swing of the giant's speed | 28.4 ± 0.6 km/s | – |

Gaia's own speed orbit (210.7 ± 0.3 d, 28.5 ± 0.7 km/s) agrees. Gaia also lists a second orbit, from positions, with an eccentricity of 0.47 ± 0.19. That one should not be used for the shape.

In the deep eclipse the giant hides its partner fully. So the partner gives 21% of the green light and 16% of the red. Its radius is 0.29 times the giant's, and its surface is 3.2 times brighter in green and 2.3 times in red. With 4,195 K for the giant (Gaia), simple glowing bodies would need about 5,000 K for the partner.

| If partner / giant mass is | Giant | Partner | Radii |
|---|---|---|---|
| 0.85 | 2.8 suns | 2.4 suns | 44 and 13 suns |
| 1.0 | 2.0 suns | 2.0 suns | 40 and 12 suns |
| 1.2 | 1.4 suns | 1.7 suns | 37 and 11 suns |

The partner is large and cool in all three cases. So this is a pair of giants.

**2. The Aquila star**

| | This work | Finding |
|---|---|---|
| Period | 730.14 ± 0.11 d | 730.2 ± 0.1 d |
| Main eclipse, green and red | 15% and 12% | 15% and 12% |
| Length | 25.3 ± 0.7 d, flat for about 15 d | about 24 d |
| Second eclipse | 7%, 8.3 ± 0.6 d long | about 6%, about a week |
| Eccentricity | 0.54 ± 0.03 | "stretched" |
| Tilt | 89.0 ± 0.3° | – |
| Swing of the giant's speed | 15 ± 5 km/s | – |

In the main eclipse the giant hides a smaller, hotter partner. It lasts three times longer than the second one, because the stars are then far apart and slow.

- **Main eclipses outside the finding's years.** ASAS-SN shows one in August 2016 (0.145 ± 0.017 mag) and one in August 2026 (0.142 ± 0.029 mag). So six in a row have now been seen.
- **Second eclipse.** The finding had six nights, in 2021 and 2023. ZTF has it again between 16 and 20 May 2025, on two nights, 0.05 to 0.08 mag deep in both colors. We also looked for a 7-day dip at every other place in the orbit. The strongest dip outside the main eclipse is at day 280. Nothing else comes near it.

**3. Dates to watch**

| Star | Eclipse | Middle (UTC) |
|---|---|---|
| Cepheus | shallow | 28 March 2027, 19:00 ± 4 h |
| Cepheus | deep | 12 July 2027, 05:00 ± 3 h |
| Aquila | second | 19 May 2027, 03:00 ± 8 h |
| Aquila | main | 12 August 2028, 14:00 ± 10 h |

The finding names no date for the Aquila eclipse of May 2027.

## Controls

- **Cepheus, speeds alone.** Without any light, 37 speeds put the giant in front at 1439.5 ± 1.5 (BJD − 2457000). The deep eclipse is at 1439.6.
- **Cepheus, positions.** Not used in the fit. The misfit drops from 201 to 97 for 104 passes. Wrong dates do worse, except half a period away. For a round orbit that is the same path mirrored.
- **Aquila, positions.** Not used in the fit either. With only the size and direction free, the misfit drops from 142 to 60 for 71 passes. Of 60 wrong dates, 5 do about as well, all about 390 to 430 days off. The speeds cannot rule out those dates, only the eclipses do. So the positions support this orbit but do not prove it alone.
- **Aquila, speeds alone.** These are weak: 10 usable speeds, misfit 18 for a constant speed and 7 for the orbit. A quarter of random shifts do as well. So the shape of this orbit rests on the eclipses, with support from the positions.
- **Which star is in front.** We also tried the other order for the Aquila star. The best fit is worse by 59.
- **Separate runs.** Four runs of the error estimate for each star agree within a quarter of the errors. They were short, about 300 to 400 steps each.

## Tests that did not settle anything

- **Masses of the Aquila pair.** The swing is too uncertain. For equal stars we get 0.6 suns, with a range from 0.2 to 1.4. A star below about 0.8 suns could not have become a giant yet, so the swing is probably larger than 15 km/s. The light path in Gaia's positions also asks for a swing near 20 km/s or more.
- **Mass ratio of the Cepheus pair.** The light path is 0.097 ± 0.010 mas. That is too coarse to choose between the rows of the table.

## Limits

- Both giants flicker by 0.01 to 0.02 mag. We added 0.014 and 0.012 mag of extra error, chosen by hand.
- Our first fit of the Aquila star started from the wrong orientation and missed the second eclipse. We corrected the start and ran it again.
- The edge darkening of the stars was fixed from typical values for cool giants.
- The brightness change from the giant's stretched shape was left free in each color, not modeled.
- The temperatures of the partners come from simple glowing bodies, without spectra.

## Next steps

- Image the Aquila star every clear night from 10 to 28 May 2027.
- Take a few spectra of the Cepheus star in late August or early September 2027. The two giants then differ most in speed, by about 57 km/s if they weigh the same. That gives both masses.
