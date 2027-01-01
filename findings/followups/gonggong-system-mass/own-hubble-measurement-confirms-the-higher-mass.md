---
parent: gonggong-system-mass
id: own-hubble-measurement-confirms-the-higher-mass
title: "Gonggong: a separate Hubble measurement confirms the higher mass"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "We measured the moon again in all 104 Hubble frames, with Makemake as the star image. The mass is 2.14 ± 0.04 × 10²¹ kg, close to the entry and above the 1.75 of 2019. The lower value comes from the 2017 places. The filters still differ by about 0.17."
reproduce:
  command: cd findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/chart.csv
      label: The numbers in the chart
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/fetch.sh
      label: "Fetches the Hubble frames"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/obs.txt
      label: "List of frames"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/run.sh
      label: "Runs every test"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/lib.py
      label: "Cut-outs and star image"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/prep.py
      label: "Finds the target in every frame"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/psf.py
      label: "Star image from Makemake"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/psf.txt
      label: "Output"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/pcs.py
      label: "Focus changes"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/moon.py
      label: "Joint fit of Gonggong and the moon"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/two.py
      label: "Blind search and fit, two star images"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/two.txt
      label: "Output"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/variants.py
      label: "Other choices"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/places.csv
      label: "Places of the moon for every choice"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/plant.py
      label: "Planted moons"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/plant.txt
      label: "Output"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/planted.csv
      label: "Every planted moon"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/plantf.py
      label: "Planted moons, each filter alone"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/plantf.txt
      label: "Output"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/geo.py
      label: "Distance and direction from JPL Horizons"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/geo.csv
      label: "Table"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/orbit.py
      label: "Orbit code"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/fits.py
      label: "Masses"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/masses.csv
      label: "Mass for every choice"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/checks.py
      label: "Held masses, forecasts, made-up data, filters"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/checks.txt
      label: "Output"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/swap.py
      label: "Paper places against ours"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/swap.txt
      label: "Output"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/curve.py
      label: "Chart data"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/p_all.csv
      label: "Plot: all filters"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/p_wide.csv
      label: "Plot: F350LP"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/p_narrow.csv
      label: "Plot: F606W and F814W"
    - path: findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/p_paper.csv
      label: "Plot: paper places"
  data_inputs: "Hubble WFC3 frames of programmes 15207 and 15500 (MAST); JPL Horizons; places in Kiss et al. (2019) and in the entry"
evidence:
  - label: "System mass"
    value: "(2.14 ± 0.04) × 10²¹ kg; entry 2.11, 2019 paper 1.75"
  - label: "Blind search"
    value: "moon found on all 7 nights, 12.5 to 14.2 sigma"
  - label: "Mass held at 1.75"
    value: "chi-square 145 instead of 15"
  - label: "Paper places of 2017 in our code"
    value: "1.75; our places from the same nights 2.16"
  - label: "Not settled"
    value: "F350LP gives 2.19, F606W and F814W give 2.02"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gonggong-system-mass/code/own-hubble-measurement-confirms-the-higher-mass/chart.csv", "x": "x", "line": ["s1", "s2", "s3", "s4"]}
    mode: "scatter"
    x_label: "System mass (10²¹ kg)"
    y_label: "Chi-square above the best fit"
    series:
      - label: "All filters, this check"
        style: line
        points:
          [[1.95, 28.72], [2, 15.39], [2.05, 6.31], [2.1, 1.27], [2.15, 0.06], [2.2, 2.48], [2.25, 8.36], [2.3, 17.54],
           [2.35, 29.86]]
      - label: "F350LP only"
        style: line
        points:
          [[1.95, 34.52], [2, 21.23], [2.05, 11.31], [2.1, 4.58], [2.15, 0.88], [2.2, 0.06], [2.25, 1.96], [2.3, 6.47],
           [2.35, 13.46], [2.4, 22.82], [2.45, 34.43]]
      - label: "F606W and F814W only"
        style: line
        points:
          [[1.65, 31.33], [1.7, 22.83], [1.75, 15.83], [1.8, 10.22], [1.85, 5.92], [1.9, 2.84], [1.95, 0.91], [2, 0.06],
           [2.05, 0.22], [2.1, 1.34], [2.15, 3.37], [2.2, 6.26], [2.25, 9.97], [2.3, 14.45], [2.35, 19.66], [2.4, 25.58],
           [2.45, 32.15], [2.5, 39.36]]
      - label: "Places of the 2019 paper"
        style: line
        points:
          [[1.5, 10.15], [1.55, 6.65], [1.6, 3.93], [1.65, 1.96], [1.7, 0.69], [1.75, 0.07], [1.8, 0.08], [1.85, 0.67],
           [1.9, 1.82], [1.95, 3.5], [2, 5.67], [2.05, 8.31], [2.1, 11.4], [2.15, 14.91], [2.2, 18.81], [2.25, 23.08],
           [2.3, 27.69], [2.35, 32.6], [2.4, 37.8]]
---

## Findings

**The higher mass holds up. We measured the moon again in all 104 public Hubble frames, with our own code and a different star image. We get (2.14 ± 0.04) × 10²¹ kg. The entry has 2.11 ± 0.05. The 2019 paper has 1.75 ± 0.07. The choice of filter still moves the answer by about 0.17, so the true error is nearer 0.10.**

| | Kiss et al. (2019) | Entry | This check |
|---|---|---|---|
| System mass (10²¹ kg) | 1.75 ± 0.07 | 2.11 ± 0.05 | 2.14 ± 0.04 |
| Period (days) | 25.2207 | 25.2212 | 25.2215 |
| Size of the orbit (km) | 24,021 | 25,665 | 25,809 |
| Stretch | 0.291 | 0.245 | 0.241 |
| Chi-square of the fit | | 6.2 for 11 | 15.0 for 11 |

The numbers are for the prograde orbit. Our error is already widened by 1.17, because our places scatter a bit more than they should. Like the entry, we take the two places of 2009 and 2010 from the paper. Without them we get 2.14 as well.

### The moon is there on all seven nights

The entry removes Gonggong with images of Gonggong from other nights. We used Makemake instead. The same programmes took it with the same camera and filters, on the same part of the detector, with about 25 times more light. We then searched blindly from 200 to 620 mas around Gonggong.

| Night | Our place, east and north (mas) | Strength | Next best spot | Distance from the entry's place (mas) |
|---|---|---|---|---|
| 3 October 2017 | −175, +167 | 14.2 | 7.7 | 14 |
| 11 October 2017 | −249, −429 | 12.8 | 7.5 | 3 |
| 18 October 2017 | +135, −346 | 14.1 | 4.4 | 3 |
| 5 December 2017 | −16, −462 | 12.5 | 6.7 | 3 |
| 24 July 2019 | −306, −109 | 12.8 | 5.7 | 10 |
| 30 July 2019 | −167, −476 | 13.0 | 3.7 | 2 |
| 12 August 2019 | +126, +281 | 13.3 | 5.1 | 10 |

### Why the 2019 paper has a lower mass

It comes from the places of the moon in 2017, not from the orbit fit.

| Places used for 2017 (with 2009 and 2010, no 2019) | Mass |
|---|---|
| The paper's, in our orbit code | 1.75 ± 0.06 |
| The paper's, errors raised to at least 7 mas | 1.77 ± 0.09 |
| The same, with 11 October replaced by ours | 1.96 ± 0.08 |
| The same, with 18 October replaced by ours | 1.97 ± 0.09 |
| Ours, all filters | 2.16 ± 0.07 |
| Ours, only the paper's filters (F606W, F814W) | 1.87 ± 0.12 |
| Ours, only F350LP | 2.30 ± 0.09 |

So the paper's filters alone give a lower mass in our hands too. The entry noted that the paper lists only these filters in its table. This may explain much of the gap.

### The 2019 nights decide

With 2009, 2010 and our 2017 places only, the orbit foretells our 2019 places to 21, 6 and 1 mas. With the paper's 2017 places it misses by 25, 20 and 78 mas. On the last night that is about three times its own error.

## Controls

- **Code check.** With the entry's places, our orbit code gives 2.106 and chi-square 6.2 and 9.1 for the two directions. These are the entry's numbers.
- **Planted moons.** We took the real moon off and put 16 to 18 fake ones per night at the same distance. They were made with the other star image (Gonggong's own). On six nights they came back with a scatter of 3 to 6 mas in each direction, with no shift above 2.5 mas and the right light within 10%. We took our errors from these tests.
- **Made-up data.** With a true mass of 1.75, our fit gave at most 1.86 in 450 runs. With 2.14 it gave 2.14 ± 0.04.
- **Mass held at 1.75.** Chi-square rises from 15 to 145.
- **Gonggong's own star image.** It gives 2.15. For F814W we had to keep Makemake, because only four other frames exist.
- **Frames without the charge-loss correction.** The entry did not test this. They give 2.13, so this effect does not matter here.
- **One night left out at a time.** 2.13 to 2.19. Half of the frames: 2.15 and 2.19.

## Tests that did not settle anything

- **The filters do not fully agree.** F350LP gives 2.19 and the other two give 2.02 ± 0.07. The distances from Gonggong differ by up to 26 mas (11 October 2017, 3.1 sigma). Over all nights, chi-square is 19 for 7. The planted moons show no such shift, so we do not know the cause. Even F606W and F814W alone are worse at 1.75 than at 2.02, by 16 in chi-square.
- **Direction.** Prograde is better by 7 in chi-square (about 5 with our widened errors). The entry has 2.9. This is a lean, not proof.

## Limits

- **3 October 2017 is weak.** The moon was only 240 mas out. There the planted moons were pulled inward by 22 mas on average, and one missed by 88. We gave this night a much larger error. Without it the mass is 2.16.
- **A false spot.** At about 120 mas there is a strong false source in most visits. It always sits 3 pixels to the right of Gonggong on the detector, also when the telescope is turned by 180 degrees. So it is not a moon. After we saw it, we moved the inner edge of our search from 110 to 200 mas. It had also misled our second star image at first.
- Early versions of our star image were wrong, because of two mistakes in our code. We fixed them before we measured any place.
- In one frame (11 October 2017) our code first took a cosmic ray for Gonggong. We set its starting place by hand from the next frame.
- We used the same frames as the entry. A fault in the frames or in Hubble's pixel scale would hit both.
- We did not check the density, the resonance or the later Webb data.

## Next steps

- Find out why the filters differ. Makemake's moon, seen in the same filters, could serve as a test.
- New Hubble places would decide between the two directions and test the mass again.
