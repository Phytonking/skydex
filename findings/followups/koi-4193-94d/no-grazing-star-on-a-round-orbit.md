---
parent: koi-4193-94d
id: no-grazing-star-on-a-round-orbit
title: "KOI-4193.01: the dip is too long for a grazing star on a round orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "The 94-day dip is real and lasts too long for a star that grazes KIC 9092496 on a round orbit. A body of 8 Earth radii fits. The pulsations, used as a clock, show no swing by a star of 0.5 Suns. A small star on a stretched orbit or a faint hidden pair stays possible."
reproduce:
  command: cd findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/chart.csv
      label: The numbers in the chart
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/tap.py
      label: "Gaia archive query"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/lc.py
      label: "Light curve and pulsation waves"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/dips.py
      label: "Strength and single dips"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/dips.txt
      label: "Output"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/search.py
      label: "Blind search of periods"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/search.txt
      label: "Output"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/shape.py
      label: "Model of the dip"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/shape2.py
      label: "Size of the body, planted dips"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/shape2.txt
      label: "Output"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/timing.py
      label: "Delay of the pulsations, basic steps"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/timing2.py
      label: "Delay with many waves, planted swings"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/timing2.txt
      label: "Output"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/other.csv
      label: "Delay at other periods"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/geom.py
      label: "Orbit, track and expected swings"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/geom.txt
      label: "Output"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/c_fold.csv
      label: "Plot: average dip"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/c_small.csv
      label: "Plot: 8 Earth radii"
    - path: findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/c_star.csv
      label: "Plot: grazing star"
  data_inputs: "Kepler light curves of KIC 9092496, quarters 1 to 17 (MAST); Gaia DR4 (ESA)"
evidence:
  - label: "Blind search"
    value: "94.18 days strongest (11.8; strongest brightening 6.3)"
  - label: "Best size"
    value: "8.0 Earth radii"
  - label: "Grazing star on a round orbit"
    value: "fits worse by 22 or more"
  - label: "Delay of the pulsations at the dips"
    value: "-35 +- 20 s; a star of 0.5 Suns needs +61 s"
  - label: "Still possible"
    value: "small star on an orbit stretched by about 0.4, or a faint hidden pair"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/koi-4193-94d/code/no-grazing-star-on-a-round-orbit/chart.csv", "x": "x", "y": ["s3"], "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Hours from the predicted middle of the dip"
    y_label: "Change of light (ppm)"
    series:
      - label: "15 dips, average"
        style: points
        points:
          [[-14.5, 55], [-13.5, -37], [-12.5, -19], [-11.5, -73], [-10.5, 123], [-9.5, 87], [-8.5, 27], [-7.5, -138],
           [-6.5, -24], [-5.5, -47], [-4.5, -120], [-3.5, -18], [-2.5, -145], [-1.5, -619], [-0.5, -870], [0.5, -931],
           [1.5, -916], [2.5, -562], [3.5, -106], [4.5, 59], [5.5, 82], [6.5, 25], [7.5, 32], [8.5, -48],
           [9.5, 42], [10.5, -110], [11.5, -32], [12.5, -18], [13.5, 14], [14.5, 35]]
      - label: "Body of 8 Earth radii"
        style: line
        points:
          [[-14.5, 0], [-4.5, 0], [-3.5, -5], [-2.5, -356], [-1.5, -875], [-0.5, -974], [0.5, -976], [1.5, -887],
           [2.5, -389], [3.5, -7], [4.5, 0], [14.5, 0]]
      - label: "Grazing star of 0.31 Sun radii, round orbit"
        style: line
        points:
          [[-14.5, 0], [-3.5, 0], [-2.5, -7], [-1.5, -387], [-0.5, -988], [0.5, -1006], [1.5, -422], [2.5, -11],
           [3.5, 0], [14.5, 0]]
---

## Findings

**The dip is real, and the entry's main doubt gets much smaller. Two stars that only graze each other on a round orbit do not fit: the dip lasts too long for that. We also used the star's pulsations as a clock. They show no swing from a heavy companion. What is left is a body about 8 times as wide as Earth, or a small star on a clearly stretched orbit, or a faint pair of stars hidden in the same light.**

| | Entry | This check |
|---|---|---|
| Dips found | 15 of 15 | 15 of 15 |
| Average loss (ppm) | 734 to 891 | 685 to 755 |
| Strength | 10 to 13 sigma | 11.6 to 14.2 sigma, strongest of 600 other start moments 3.3 |
| With no waves removed | 3.5 and 11.6 sigma | 4.2 sigma |
| Odd and even dips (ppm) | 727 and 743 | 793 and 711, ± 128 |
| Size, if it crosses the main star | 8.2 Earth radii | 8.0 Earth radii |

NASA called the dips chance low points of the pulsations. We searched all periods from 20 to 300 days without using the known clock. The strongest dip is at 94.18 days, with a score of 11.8. The strongest brightening anywhere scores 6.3. Chance low points would not stand out like that.

### Two stars that graze each other

A star that just touches the edge of KIC 9092496 covers little of it, so the dip can be shallow. But such a touch is also short. We fitted the average dip with bodies of every size on a round orbit. The fit includes the darker edge of the star and the known size of the star.

| Body | Fit worse by | Needed orbit (in star radii, true value 49 ± 4) |
|---|---|---|
| 6.8 Earth radii | 11 | 53 |
| **8.0 Earth radii** | **0** (misfit 24.5 for 30 points) | 47 |
| 9.1 Earth radii (the smallest stars, brown dwarfs) | 9 | 41 |
| Star of 0.16 Sun radii | 22 | 32 |
| Star of 0.31 Sun radii | 27 | 32 |
| Star of 0.63 Sun radii | 31 | 28 |

With fewer waves removed, or with the uncorrected light, stars above 0.15 Sun radii are still worse by 17 or more.

A star fits only if it crosses at about two thirds of the normal speed. That needs an orbit stretched by about 0.4, with the dip near its far end. Then the shape alone cannot reject it. Such orbits are common among pairs of stars, so this way out is real.

### The pulsations as a clock

A companion star would swing KIC 9092496 to and fro. Its pulsations would then reach us late at every dip, and early half an orbit later. A planet would shift them by 2 seconds or less.

| Companion | Expected delay at the dips (seconds) |
|---|---|
| 13 Jupiter masses | 2 |
| 0.3 Suns | 39 |
| 0.5 Suns | 61 |
| 1 Sun | 106 |
| **Measured, 150 waves** | **−35 ± 20** |
| **Measured, 200 waves** | **−24 ± 20** |

The sign is the wrong one for a companion. A star of 0.5 Suns is off by about 4 sigma, one of 0.3 Suns by about 3. These numbers hold for round orbits, and roughly for stretched ones with the dip at the far end.

## Controls

- **Planted dips.** We planted stars of 0.16, 0.31 and 0.52 Sun radii on normal round orbits, 150 times each, in the real noise. None ever looked as planet-like as the real dip. A planted body of 8 Earth radii did in 77% of cases.
- **Planted swings.** We shifted the light itself and searched all waves again from nothing. A swing of 60 seconds came back as 60. One of 120 came back as 93, so large swings are partly swallowed.
- **Other periods.** The error of 20 seconds is the scatter of the same test at 48 other periods between 45 and 200 days.
- **Half an orbit later** there is nothing (9 to 26 ppm).

## Tests that did not settle anything

- Gaia DR4 observed the star 45 times with its spectrograph, but gives no single speed for any of these visits. The star is too faint. Its average speed has an error of 9 km/s.
- **Are all dips equally deep?** The entry says "about equally". We find that they vary a bit more than no-dip moments do: 295 to 375 ppm against 198 to 255. Chance gives this in 2 to 3% of cases. The first dip is the deepest (1777 ppm). Waves that we did not remove may be the cause.

## Limits

- Same Kepler light as the entry. We did not repeat its pixel test, so which star is dimmed rests on the entry.
- **A faint pair of stars in the same light** is not tested here. If the dips belong to a fainter star bound to KIC 9092496 or behind it, our size, shape and clock say nothing about that pair.
- The size of the star (2.09 ± 0.16 Suns) is the published one. We took a mass of 1.62 ± 0.12 Suns for it. A star much larger than that would weaken the shape test.
- With a round orbit and 8 Earth radii, the track must run close to the edge, at 95% of the star's radius. Only about 1 in 8 crossing orbits are like that.
- With only 20 to 60 waves the clock is worse, and its value more negative (−46 to −134 seconds). We trust the runs with many waves, because the scatter at other periods is smaller there.
- Two of our first controls were wrong, and we replaced them: a search with too coarse steps, and planted stars already bent to look like the real dip.

## Next steps

- A handful of precise speeds. A star of 0.3 Suns swings the main star by 9 km/s, a planet by less than 0.4. The star pulsates and may spin fast, so this needs care.
- The next dip is due on 31 January 2027, about 22:00 UT, give or take 3 hours.
- A sharp image would show whether a faint pair hides close to the star.
