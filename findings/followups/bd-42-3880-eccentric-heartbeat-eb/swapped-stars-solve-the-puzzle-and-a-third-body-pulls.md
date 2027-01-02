---
parent: bd-42-3880-eccentric-heartbeat-eb
id: swapped-stars-solve-the-puzzle-and-a-third-body-pulls
title: "BD+42 3880: swapped stars explain the Gaia puzzle, and a third body pulls on the pair"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The puzzle in the finding is solved: Gaia swapped the names of two similar stars in 6 of 27 visits. Put right, its speeds match both eclipses, which are unequal only because they graze. The speeds also show a third body pulling on the pair. One of the stars pulsates."
reproduce:
  command: cd findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/chart.csv
      label: The numbers in the chart
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/run.sh
      label: "Runs every test"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/tap.py
      label: "Gaia archive query"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/curved.csv
      label: "Curved sky path listed in Gaia DR4"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/sunclock.py
      label: "TESS clock"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/lc.py
      label: "Light curves from the TESS images"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/rv.py
      label: "Orbit with Gaia labels trusted"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/rv.txt
      label: "Output"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/drift.py
      label: "Orbit with labels free and a drift"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/drift.txt
      label: "Output"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/star.py
      label: "Drift in each star, shuffles"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/star.txt
      label: "Output"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/geo.py
      label: "Eclipses of two equal discs"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/geo.txt
      label: "Output"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/puls.py
      label: "Fast waves"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/puls.txt
      label: "Output"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/wav.py
      label: "Takes the waves out"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/wav.txt
      label: "Output"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/ecl.py
      label: "Time and depth of every eclipse"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/ecl.txt
      label: "Output"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/oc.py
      label: "Bend of the clock, place of the second eclipse"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/oc.txt
      label: "Output"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/third.py
      label: "Orbits of the third body"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/third.txt
      label: "Output"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/sb2.py
      label: "40 other pairs"
    - path: findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/sb2.txt
      label: "Output"
  data_inputs: "Gaia DR4 single-visit speeds of both stars (RVS) for BD+42 3880 and 40 other pairs, listed acceleration (ESA); TESS full-frame cutouts, sectors 41, 55, 56, 75, 76, 82 and 83 (MAST); clock of the finding"
evidence:
  - label: "Visits in which Gaia swapped the two stars"
    value: "6 of 27"
  - label: "Largest miss of the orbit"
    value: "107 km/s with swapped names, 6 km/s after repair and drift"
  - label: "Line-ups foretold by the speeds"
    value: "phases 0.998 and 0.767 (+- 0.003 to 0.004); eclipses at 0 and 0.757"
  - label: "Two stars of equal surface brightness"
    value: "give eclipses of 5.75% and 1.41%; seen 5.75% and 1.40%"
  - label: "Masses"
    value: "2.15 +- 0.08 and 1.91 +- 0.07 suns"
  - label: "Drift of the whole pair, 2014 to 2019"
    value: "5.1 +- 0.5 km/s per 1,000 days; 40 other pairs at most 1.4, or 2.8 +- 1.6 in one weak case"
  - label: "Fast pulsation"
    value: "strongest wave 25.68 per day, a period of 56 minutes"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/bd-42-3880-eccentric-heartbeat-eb/code/swapped-stars-solve-the-puzzle-and-a-third-body-pulls/chart.csv", "x": "x", "y": ["s1"], "line": ["s2"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Speed of the whole pair (km/s)"
    series:
      - label: "Gaia visits, orbit of the pair taken out"
        style: points
        points:
          [[2014.994, -17.17], [2015.105, -16.44], [2015.286, -15.87], [2015.559, -14.08], [2015.559, -14.63], [2015.603, -14.58], [2016.145, -13.04], [2016.41, -11.28],
           [2016.48, -11.43], [2016.901, -12.38], [2017.059, -8.81], [2017.352, -9.37], [2017.666, -11.98], [2018.218, -7.62], [2018.219, -10.04], [2018.485, -10.42],
           [2018.699, -10.07], [2018.963, -8], [2018.963, -9.06], [2019.065, -4.84], [2019.065, -10.03], [2019.253, -10.92], [2019.523, -5.73], [2019.571, -6.72],
           [2019.571, -8], [2019.843, -6.21], [2020.024, -5.54]]
      - label: "Steady drift"
        style: line
        points:
          [[2014.935, -15.63], [2016.177, -13.32], [2016.355, -13], [2017.597, -10.69], [2017.952, -10.04], [2019.372, -7.4], [2019.55, -7.08], [2020.082, -6.09]]
---

## Findings

**The finding ends with a puzzle. Its eclipses did not match Gaia's orbit, so it suspected either wrong lines in Gaia's spectra or a hidden third star. The answer is partly both: Gaia's speeds are good, but the names of the two stars were swapped in some visits. And there is a third body.**

**1. Gaia swapped the stars.** The two stars look nearly the same in Gaia's spectra. Gaia DR4 gives both speeds for 27 single visits. At almost the same point of the orbit one visit reads −107 and +84 km/s, another +77 and −91. If we trust Gaia's order, no orbit fits: the worst miss is 107 km/s. If each visit may be in either order, 6 of 27 turn out swapped and the speeds fall on one clean orbit. This is the likely reason for the strange orbit in Gaia DR3 (direction 24 degrees, poor fit).

| Orbit from the repaired speeds | |
|---|---|
| Period | 14.3511 ± 0.0002 days |
| Ovalness | 0.444 ± 0.008 |
| Direction (star 2, the lighter one) | 10 degrees |
| Swing of star 1 and star 2 | 72.5 ± 1.0 and 81.5 ± 1.1 km/s |
| Masses, with the tilt from point 3 | 2.15 ± 0.08 and 1.91 ± 0.07 suns |

**2. It now agrees with the eclipses.** We used no eclipse to find this orbit's shape and direction. Yet it puts the stars in line at phases 0.998 ± 0.003 and 0.767 ± 0.004. The eclipses are at 0 and 0.757. The closest approach falls at phase −0.098. There the finding sees the pair brighten (−0.107).

**3. The companion is not faint.** The finding concluded from the depths, 5.8% and 1.35%, that the second star gives only 2 to 5% of the light. That is not needed. The eclipses only graze, and at the second one the stars are 17% farther apart. We let two stars of *equal* surface brightness circle on the orbit from the speeds:

| | Seen in TESS | Two equal surfaces |
|---|---|---|
| Main eclipse | 5.75%, 5.04 hours | 5.75%, 5.05 hours |
| Second eclipse | 1.40%, 4.20 hours | 1.41%, 4.14 hours |

The stars are then roughly 3.3 and 2.7 times as wide as the sun, and the orbit is tilted by 80.9 degrees.

**4. A third body pulls on the pair.** The speed of the pair as a whole rises steadily, by 5.1 ± 0.5 km/s per 1,000 days from 2014 to 2019 (chart). Both stars show it separately: 4.2 ± 0.7 and 5.9 ± 0.7. Gaia DR4 also lists a curved path on the sky for this star (significance 7), which the finding does not mention.

**The pull did not stay the same.** Had it gone on, the eclipses of 2022 to 2024 would run on a bent clock, by 12 minutes per (1,000 days)². We see 0.6 ± 2.5. So the speed along our line of sight had nearly levelled off by then. This points to an orbit of at least about 10 years.

**5. One of the stars pulsates.** TESS shows fast waves, the strongest 25.68 and 22.10 times a day, each 0.05 to 0.12% strong in most sectors. This is typical of delta Scuti stars. We do not know which of the two it is.

## Small correction

The second eclipse lies at phase 0.7570, not 0.75797. That is 21 minutes earlier. Our fit and six versions of a simple mirror test all give 0.7569 to 0.7570.

## Controls

- **Other pairs.** We ran the same speed fit on 40 other Gaia pairs of similar brightness. The strongest drift is 1.4 km/s per 1,000 days, apart from one weak case of 2.8 ± 1.6. Adding a drift improves their fits by 11.5 at most (chi-squared). Here it is 121.
- **Shuffled visits.** In 300 shuffles the gain was 31 at most.
- **Free choice of names.** Letting each visit choose its order makes a good fit easier. But 27 visits with two speeds each are 54 numbers for 8 free ones, and the eclipses confirm the result independently.
- **Our own eclipse widths.** We measure wider eclipses than the finding, 5.32 and 4.49 hours. Two equal surfaces fit these too, with slightly larger stars (3.5 and 2.9) and a tilt of 80.3 degrees.

## Tests that did not settle anything

- **The third body itself.** Orbits from about 10 to more than 80 years fit, with very different masses. We quote none.
- **Its light.** The pull along our line of sight, 1.85 km/s a year, is about 14 times stronger than the one seen on the sky. Either the body stood almost behind or in front of the pair, or it gives much light and hides part of the motion. We cannot tell which.

## Limits

- The speeds miss the best orbit by about 2 km/s, more than Gaia's errors of 0.8. We added 1.8 km/s of scatter to all errors in points 1 and 4. The pulsation may play a part.
- The speeds place the second line-up 0.010 from the eclipse, about 2.7 times our error.
- The sizes of the stars come from four numbers and a simple model with fixed darkening at the edge. Their light ratio is poorly known: a free ratio fits as well.
- We found no earlier report in one web search of our own, and otherwise relied on the search of the finding.

## Next steps

- Take a spectrum now and every year. It gives the present speed of the pair and could show the third body's lines.
- Anyone using Gaia's two-star speeds of near twins should let the order of the names be free.
