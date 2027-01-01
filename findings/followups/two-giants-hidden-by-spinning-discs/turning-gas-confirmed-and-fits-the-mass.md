---
parent: two-giants-hidden-by-spinning-discs
id: turning-gas-confirmed-and-fits-the-mass
title: "Two giants hidden by discs: the turning gas is confirmed, and its speed fits the companions' masses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Our own code finds the same eclipses and the same turning gas in both stars. The companions weigh at least 6.4 and 4.7 Suns. Gas speed, eclipse length and mass fit together, as they should for a disc."
reproduce:
  command: cd findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/chart.csv
      label: The numbers in the chart
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/run.sh
      label: "Runs every test"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/load.py
      label: "Reads spectra and light"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/orb.py
      label: "Orbits without a model star"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/orb.txt
      label: "Its output"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/gas.py
      label: "Extra absorption in each visit"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/gas.txt
      label: "Its output"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/gas.csv
      label: "Gas speed in every visit"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/light.py
      label: "Blind search and shape of the eclipses"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/light.txt
      label: "Its output"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/zero.py
      label: "Zero point and shuffled dates"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/zero.txt
      label: "Its output"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/disc.py
      label: "Mass, size and speed together"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/disc.txt
      label: "Its output"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/spin.py
      label: "Is it only the star turning?"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/spin.txt
      label: "Its output"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/p_A.csv
      label: "Plot: 392-day star"
    - path: findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/p_B.csv
      label: "Plot: 299-day star"
  data_inputs: "Gaia DR4 epoch RVS spectra, velocities and photometry (ESA); ASAS-SN and ASAS-3 light from the entry"
evidence:
  - label: "Visits in eclipse with extra gas"
    value: "6 of 8 and 14 of 14; outside eclipse 1 of 49"
  - label: "Gas speed before and after the middle"
    value: "+74 to -62 and +67 to -77 km/s"
  - label: "Lowest mass of the companions (95%)"
    value: "6.4 and 4.7 Suns"
  - label: "Top speed the mass allows, against the speed seen"
    value: "86-99 against 62, 75-90 against 73 km/s"
  - label: "Nitrogen absorption in eclipse"
    value: "two to three times as strong as outside"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/two-giants-hidden-by-spinning-discs/code/turning-gas-confirmed-and-fits-the-mass/chart.csv", "x": "x", "y": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Days from the middle of the eclipse"
    y_label: "Speed of the extra gas (km/s, plus = away from us)"
    series:
      - label: "392-day star"
        style: points
        points:
          [[-23.3, 74], [-16.1, 70], [-8.3, 54], [1.4, -22], [30.4, -62], [30.5, -58]]
      - label: "299-day star"
        style: points
        points:
          [[-33.6, 67], [-32.8, 59], [-15.9, 55], [-15.8, 55], [-10.4, 39], [-8.7, 39], [-7.4, 35], [0, -13],
           [8.9, -69], [23.2, -73], [32.2, -73], [32.2, -77], [34, -21], [34, -77]]
---

## Findings

**Both discs hold up. With our own code we find the same eclipses, the same turning gas and companions of about the same minimum mass. We also add a new check: the speed of the gas, the length of the eclipses and the mass of the companions fit together, as they should for a disc.**

| | 392-day star | 299-day star |
|---|---|---|
| Period found blind in Gaia's light alone | 391 days | 303 days |
| Period with older data added | 391.70 ± 0.13 days (entry 391.87) | 299.46 ± 0.10 days (entry 299.38) |
| Fainter in the middle | 0.56 mag (entry about 0.6) | 0.31 mag (entry about 0.3) |
| Swing of the star | 57.6 km/s (entry 55 ± 2) | 58.1 km/s (entry 61 ± 1.5) |
| **Lowest mass of the companion (95%)** | **6.4 Suns (entry 5.5)** | **4.7 Suns (entry 5.1)** |
| Visits in eclipse with extra gas | 6 of 8 | 14 of 14 |
| Visits outside eclipse with extra gas | 0 of 17 | 1 of 32 |

### The gas turns

We compared every Gaia spectrum with the star's own mean spectrum from outside the eclipses. No model star is needed. During the eclipses there is extra hydrogen and nitrogen absorption.

| Days from the middle | 392-day star | 299-day star |
|---|---|---|
| Before | +74, +70, +54 km/s | +67 to +35 km/s (7 visits) |
| Middle | −22 km/s | −13 km/s |
| After | −62, −58 km/s | −69 to −77 km/s (5 visits), −21 (1 visit) |

Plus means away from us. If we shuffle the dates, the speeds fall this neatly in 290 of 100,000 tries for the first star and in 2 of 100,000 for the second. Against the entry's own values, ours differ by 8 and 14 km/s (scatter).

### New: the pieces fit together

The length of an eclipse tells us how big the dark body is. The swing gives the mass of the companion. Together they say how fast gas should circle there. We do not know the mass of the visible star, so we tried 1 to 8 Suns.

| | 392-day star | 299-day star |
|---|---|---|
| Mass of the companion | 9.5 to 17 Suns | 6.5 to 13 Suns |
| Radius of the dark disc | 1.0 to 1.4 AU | 0.5 to 0.7 AU |
| Top speed of gas at the place where we see it | 86 to 99 km/s | 75 to 90 km/s |
| Speed we see | 62 km/s | 73 km/s |

The gas never moves faster than the mass allows. In the 299-day star it moves close to the limit. In the 392-day star it is slower, which is normal if we see it partly from the side. The disc also roughly fits into the space that the companion's gravity holds (1.3 and 0.6 AU). It fills nearly all of it.

## Controls

- **Calcium.** The entry left calcium out because it makes the star look too slow. We confirm this: calcium alone gives swings of only 29 and 44 km/s. Nitrogen alone gives 56 and 59, hydrogen alone 59 and 57.
- **Is it only the star turning?** A dark body in front of a turning star also moves the lines first away and then towards us. But these stars turn at no more than about 20 km/s, so this cannot make 60 to 75 km/s. And the nitrogen lines do not just move: they absorb about two to three times as much light in eclipse as outside.
- **Dust or gas colour.** The eclipses are equally deep in Gaia's blue and red light (0.60 and 0.60 mag; 0.23 and 0.24 mag). So fine dust alone does not make them.

## Tests that did not settle anything

- **What sits in the middle.** Our tests give a mass and a disc. They do not tell a hot star from a black hole.
- **Length of the eclipses.** With a simple shape we get 77 and 56 days from first to last contact. The entry says about 90 and 70. The edges are soft, so the answer depends on the shape one draws. Extra gas already shows 54 days before the middle in the 299-day star, outside the dark part.
- **Size of the 299-day star.** The slow start of its eclipse would mean a star 80 to 115 times as wide as the Sun. The entry has 57 times. That is too big for the space the star has, unless it is heavier than about 8 Suns. More likely the edge of the disc is soft.

## Limits

- The spectra and most of the light are the same Gaia data as in the entry. The ASAS-SN and ASAS-3 light comes from the entry's table. We did not check the old Harvard plates.
- We knew the pattern of the gas from the entry before we looked.
- The orbit fits use the time of the eclipse from the entry, with a freedom of a few days. Our mass limits are the lowest of three choices of lines (calcium left out).
- The zero point of the speeds comes from the star's nitrogen lines. Hydrogen gives values about 25 km/s lower, because its broad lines overlap with others. The swing from plus to minus does not depend on this.
- The first star has only 6 usable visits, and their spectra are noisy.

## Next steps

- The next eclipses have their middle on 9 October 2027 (± 2 days) for the 392-day star and on 13 September 2027 (± 2 days) for the 299-day star. Both agree with the entry.
- Sharp spectra every few days from six weeks before to six weeks after would map the gas. A hot star in the disc could show up in the ultraviolet.
