---
parent: nsvs-1908490-eclipses-switched-on
id: third-star-found-in-181-days
title: "NSVS 1908490: the suspected third star found, in an orbit of 181 days"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The third star suspected by the finding shows up. It circles the pair in 180.9 days: eclipses come early and late by 4.4 minutes in Gaia and TESS, and Gaia positions wobble with the same period. It is heavy enough to tip the orbit. A small telescope can check this in 2027."
reproduce:
  command: cd findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/chart.csv
      label: The numbers in the chart
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/run.sh
      label: "Runs every test"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/tap.py
      label: "Gaia archive query"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/sunclock.py
      label: "TESS clock"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/lc.py
      label: "Light curves from the TESS images"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/times.py
      label: "Eclipse times, block by block"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/times.txt
      label: "Output"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/ctrl.py
      label: "Other eclipsing stars, same sectors"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/ctrl.txt
      label: "Output"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/gaia.py
      label: "Period search in Gaia brightness and TESS"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/gaia.txt
      label: "Output"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/joint.py
      label: "Oval outer orbit"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/joint.txt
      label: "Output"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/ap.py
      label: "Reads the Gaia positions"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/pos.py
      label: "Period search in the positions"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/pos.txt
      label: "Output"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/posctl.py
      label: "23 ordinary stars"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/posctl.txt
      label: "Output"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/three.py
      label: "All data on one orbit"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/three.txt
      label: "Output"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/cross.py
      label: "One set of data against the others"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/cross.txt
      label: "Output"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/errors.py
      label: "Errors, shuffles, masses"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/errors.txt
      label: "Output"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/btpl.py
      label: "B-star templates"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/btpl.txt
      label: "Output"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/dk.py
      label: "Reads the spectra"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/temp.py
      label: "Template tools"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/speed.py
      label: "Speed of the pair"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/speed.txt
      label: "Output"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/triple.py
      label: "Three stars in the spectra"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/triple.txt
      label: "Output"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/lines.py
      label: "Chart data and dates for 2027"
    - path: findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/lines.txt
      label: "Output"
  data_inputs: "TESS full-frame cutouts, sectors 18, 58 and 85 (MAST); Gaia DR4 brightness, positions and single spectra of the star, positions of 23 nearby stars, eclipsing binaries nearby (ESA); clock of the finding"
evidence:
  - label: "Period of the third star"
    value: "180.9 +- 0.2 days; the finding expected 50 to 200"
  - label: "Eclipses early and late"
    value: "by 4.4 +- 0.4 minutes"
  - label: "Gaia positions alone"
    value: "best period 180 to 181 days, wobble 0.118 +- 0.011 mas"
  - label: "Shuffled Gaia brightness"
    value: "best of 120 gains 28.6; real 40.5"
  - label: "Mass of the third star"
    value: "at least 4.6 to 6.8 suns for a pair of 8 to 16"
  - label: "To check in 2027"
    value: "about 9 minutes early around 7 January, on time around 7 April"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/nsvs-1908490-eclipses-switched-on/code/third-star-found-in-181-days/chart.csv", "x": "x", "y": ["s1", "s2"], "line": ["s3"]}
    mode: "scatter"
    x_label: "Place in the 181-day orbit (0 = pair farthest from us)"
    y_label: "Eclipses late (minutes)"
    series:
      - label: "Gaia brightness, groups of visits"
        style: points
        points:
          [[0.188, 1.6], [0.312, -2], [0.438, -3.1], [0.562, -4.3], [0.688, -3.5], [0.812, 1.5], [0.938, 5.4]]
      - label: "TESS, blocks of two orbits"
        style: points
        points:
          [[0.045, 4.341], [0.057, 4.219], [0.07, 3.959], [0.084, 3.565], [0.096, 3.531], [0.109, 3.069], [0.123, 2.942], [0.136, 2.959],
           [0.149, 2.707], [0.163, 2.545], [0.176, 2.167], [0.188, 1.832], [0.071, 4.041], [0.082, 3.779], [0.094, 3.573], [0.109, 3.451],
           [0.122, 3.476], [0.135, 3.296], [0.147, 2.68], [0.188, 1.432], [0.2, 1.092]]
      - label: "Orbit of 180.9 days"
        style: line
        points:
          [[0, 4.42], [0.017, 4.396], [0.033, 4.323], [0.05, 4.204], [0.067, 4.038], [0.083, 3.828], [0.1, 3.576], [0.117, 3.285],
           [0.133, 2.958], [0.15, 2.598], [0.167, 2.21], [0.2, 1.366], [0.217, 0.919], [0.233, 0.462], [0.267, -0.462], [0.283, -0.919],
           [0.3, -1.366], [0.333, -2.21], [0.35, -2.598], [0.367, -2.958], [0.383, -3.285], [0.4, -3.576], [0.417, -3.828], [0.433, -4.038],
           [0.45, -4.204], [0.467, -4.323], [0.483, -4.396], [0.5, -4.42], [0.517, -4.396], [0.533, -4.323], [0.55, -4.204], [0.567, -4.038],
           [0.583, -3.828], [0.6, -3.576], [0.617, -3.285], [0.633, -2.958], [0.65, -2.598], [0.667, -2.21], [0.7, -1.366], [0.717, -0.919],
           [0.733, -0.462], [0.767, 0.462], [0.783, 0.919], [0.8, 1.366], [0.833, 2.21], [0.85, 2.598], [0.867, 2.958], [0.883, 3.285],
           [0.9, 3.576], [0.917, 3.828], [0.933, 4.038], [0.95, 4.204], [0.967, 4.323], [0.983, 4.396], [1, 4.42]]
---

## Findings

**There is a third star. The finding suspected one that slowly tips the pair's orbit, and asked for precise eclipse times or spectra to look for it. It circles the pair once in 181 days.** The finding predicted a period of 50 to 200 days. Two independent signs agree on the same period: the eclipses come early and late in turn, and the star's place in the sky wobbles.

| Data | Best period | What it shows |
|---|---|---|
| Gaia brightness alone, 2014 to 2020 | 181 ± 1 days | eclipses early and late by about 5 minutes |
| TESS, 2022 and 2024 | too short to give a period alone | eclipses drift earlier by 2.3 and 3.1 minutes within one month |
| Gaia positions alone | 180 to 181 days | a wobble of 0.118 ± 0.011 thousandths of an arcsecond |
| **Everything together** | **180.9 ± 0.2 days** | **early and late by 4.4 ± 0.4 minutes** |

The drift in TESS can already be seen in the finding's own table of eclipse times. It was not remarked on there.

**How well each orbit fits, in chi-squared:**

| | Steady clock, no third star | Third star, 181 days |
|---|---|---|
| Gaia brightness, 128 visits | 133 | 77 |
| TESS, 21 blocks, error 0.2 minutes each | 389 | 19 |
| Gaia positions, 121 passes | 116 | 67 |

**The third star is heavy.** The pair moves by 32 km/s and by at least 0.53 times the distance from the Earth to the Sun. If the pair has 8 to 16 suns, the third star has at least 4.6 to 6.8. Its orbit is about 1.5 to 1.8 times as wide as the Earth's. It is nearly round, or moderately oval (ovalness up to about 0.5 fits).

**It can do what the finding needs.** A third star like this turns the pair's orbit once in roughly 240 to 360 years, or slower if the two orbits are strongly tilted against each other. The finding needed 200 to 400 years to explain why the eclipses appeared. This makes its tipping orbit much more likely. We did not see the tipping itself.

## Can this be checked now?

Yes, with a small telescope. Times against the clock of the finding (its table of next eclipses):

| Around | Eclipses come |
|---|---|
| 7 January 2027 | about 9 minutes early |
| 7 April 2027 | on time |
| 7 July 2027 | about 9 minutes early |
| 5 October 2027 | on time |

The dates are good to about 4 days, the times to about a minute. The middle lies 4.5 minutes early because the finding's clock is slightly off.

## Controls

- **One set of data foretells another.** Gaia's brightness alone, without TESS, foretells drifts of −3.2 and −3.6 minutes for the two TESS sectors. Seen were −2.3 and −3.1.
- **Three colours.** Gaia's blue and red light give the same swing and the same timing within 5 days as its main channel.
- **Shuffled brightness.** We mixed Gaia's leftovers among visits at like phases 120 times and searched 60 to 1,000 days. The best gain was 28.6. The real one is 40.5.
- **Clock of TESS.** We timed eight other eclipsing stars nearby in the same sectors with the same code. The three that could be timed best stay within 0.3 minutes. The other five are noisier and jump about, one by 7 minutes in one sector.
- **Half a year?** 181 days is close to half a year, so a yearly fault in the data could pretend to be an orbit. We fitted the same wobble to 23 ordinary stars nearby, seen by Gaia in the same way. 21 of them give at most 0.040. The two others, 0.051 and 0.093, are generally noisy and have better periods elsewhere. One quiet star also peaks near 180 days, but its wobble is only 0.035. Such a fault would not move eclipses in TESS.
- **Timing of the two signs.** Positions and eclipse times were fitted separately. They agree on the phase of the orbit within 11 degrees at 181 days (26 at 180, 16 at 182).

## Tests that did not settle anything

- **The third star's lines.** In 45 noisy Gaia spectra the strongest lines seem to move against the pair at about its speed. This is what a bright third star would do. But 7 of 200 shuffles do as well, so this is only a hint.
- **The angle between the orbits.** The positions give a tilt of 59 ± 9 degrees for the wide orbit. Gaia lists 76.5 for the pair. If the third star is bright, both numbers shift, so we quote no angle.

## Limits

- TESS saw the star for only two useful months. Sector 18 is spoiled by stray light, as the finding says.
- Gaia saw no eclipse phases for about an eighth of the 181-day orbit, because the star is seen at the same times each year.
- The mass of the pair is assumed, as in the finding.
- A hot star of 5 to 8 suns gives much light. Then the pair's own eclipses are deeper than they look, and the tilt of 76.5 degrees, which assumes no third star, needs to be worked out again.
- The eclipses of 1965 to 1993 come 40 to 50 minutes early in the finding. This orbit explains at most 9 of them.
- We found no earlier report of this third star. We relied on the search log of the finding and one web search of our own.

## Next steps

- Time eclipses in January and April 2027. A shift of 9 minutes between them would confirm the orbit.
- Take spectra at the two ends of the orbit. They should show the third star's lines and give all three masses.
