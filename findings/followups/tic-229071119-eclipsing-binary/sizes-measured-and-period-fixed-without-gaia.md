---
parent: tic-229071119-eclipsing-binary
id: sizes-measured-and-period-fixed-without-gaia
title: "TYC 7515-662-1: sizes measured, period fixed without Gaia, weights confirmed"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "Confirmed. Three more eclipses fix the 21.529-day period without Gaia. Measured sizes (1.04 and 0.99 suns) and tilt replace the assumed ones: about 1.12 and 1.07 suns, 0.5% above the lowest values. Raw Gaia speeds have the stars swapped in 12 of 26 visits."
reproduce:
  command: cd findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/getall.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/stars.txt
      label: "Name and place of the star"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/g.csv
      label: "Gaia DR4 row"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/tm.csv
      label: "2MASS brightness"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/sunclock.py
      label: "Barycentric clock"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/lc.py
      label: "Brightness from TESS cutouts"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/rvd.py
      label: "Orbit with and without the star labels"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/rvd.txt
      label: "Output"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/times.py
      label: "Eclipse times and depths, second line-up, apertures"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/times.txt
      label: "Output"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/s29.py
      label: "The eclipse in sector 29"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/s29.txt
      label: "Output"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/kcheck.py
      label: "Planted orbits and subsets of visits"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/kcheck.txt
      label: "Output"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/geo.py
      label: "Sizes, tilt and weights"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/geo.txt
      label: "Output"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/size.py
      label: "Size from brightness and distance"
    - path: findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/size.txt
      label: "Output"
  data_inputs: "Gaia DR4 epoch radial velocities and source row; TESS full-frame cutouts, sectors 2, 29, 69, 96, 106, 107 (MAST); 2MASS"
evidence:
  - label: "Period from five timed eclipses"
    value: "21.528935 +- 0.000002 d"
  - label: "Gap between two eclipses in sector 96"
    value: "21.5290 +- 0.0003 d"
  - label: "Visits with the stars swapped in the raw Gaia speeds"
    value: "12 of 26"
  - label: "Sizes"
    value: "1.04 (0.99 to 1.11) and 0.99 (0.92 to 1.04) suns"
  - label: "Tilt"
    value: "86.9 +- 0.2 degrees"
  - label: "Weights"
    value: "1.12 and 1.07 suns, +- 0.03 from the fit, +- 0.05 from tests"
  - label: "Both sizes together, no eclipse used"
    value: "1.42 +- 0.04 suns (eclipse fit 1.44 +- 0.03)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-229071119-eclipsing-binary/code/sizes-measured-and-period-fixed-without-gaia/chart.csv", "x": "x", "y": ["s2"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Hours from the middle of the eclipse"
    y_label: "Light (1 = outside the eclipse)"
    series:
      - label: "TESS, four eclipses together"
        style: points
        points:
          [[-4.738, 0.9996], [-4.614, 0.99995], [-4.495, 1.00015], [-4.384, 1.00015], [-4.265, 1.00016], [-4.14, 1.0004], [-4.022, 0.99985], [-3.898, 1.00035],
           [-3.772, 1.00048], [-3.661, 1.00027], [-3.543, 0.99975], [-3.425, 0.99986], [-3.307, 1.00013], [-3.176, 0.9999], [-3.05, 0.99968], [-2.939, 1.0002],
           [-2.821, 0.99998], [-2.703, 0.99967], [-2.585, 0.99984], [-2.46, 0.99985], [-2.336, 1.00044], [-2.217, 1.00053], [-2.106, 0.99921], [-1.987, 0.99966],
           [-1.862, 0.99976], [-1.738, 0.99464], [-1.614, 0.9872], [-1.495, 0.97701], [-1.384, 0.96583], [-1.265, 0.95329], [-1.14, 0.93812], [-1.016, 0.92305],
           [-0.898, 0.91042], [-0.772, 0.89608], [-0.661, 0.88439], [-0.543, 0.87304], [-0.425, 0.86421], [-0.307, 0.85681], [-0.176, 0.85187], [-0.05, 0.84902],
           [0.061, 0.84899], [0.179, 0.85156], [0.297, 0.85669], [0.415, 0.86385], [0.54, 0.87377], [0.664, 0.885], [0.783, 0.89707], [0.894, 0.90973],
           [1.013, 0.92379], [1.138, 0.93839], [1.262, 0.95239], [1.386, 0.96561], [1.505, 0.97761], [1.616, 0.98593], [1.735, 0.9947], [1.86, 0.99925],
           [1.978, 0.99833], [2.102, 0.99992], [2.228, 0.99993], [2.339, 1.00006], [2.457, 0.99989], [2.575, 0.99972], [2.693, 0.99982], [2.824, 0.9996],
           [2.95, 1.00026], [3.061, 1.00025], [3.179, 0.99989], [3.297, 0.99982], [3.415, 1.00007], [3.54, 0.99992], [3.664, 0.99976], [3.783, 0.9995],
           [3.894, 1.00003], [4.013, 0.99956], [4.138, 1.00016], [4.262, 0.99999], [4.386, 0.99948], [4.505, 0.9998], [4.616, 1.00015], [4.735, 0.99976]]
      - label: "Two stars on the fitted orbit"
        style: line
        points:
          [[-4.8, 0.99997], [-1.92, 0.99997], [-1.86, 0.99974], [-1.8, 0.99796], [-1.74, 0.99497], [-1.68, 0.99146], [-1.62, 0.98711], [-1.56, 0.98216],
           [-1.5, 0.97702], [-1.38, 0.96524], [-1.32, 0.95862], [-1.26, 0.95221], [-1.2, 0.94524], [-1.08, 0.93162], [-1.02, 0.92433], [-0.96, 0.91737],
           [-0.84, 0.90387], [-0.78, 0.89734], [-0.72, 0.891], [-0.66, 0.88489], [-0.6, 0.87907], [-0.54, 0.87361], [-0.48, 0.86859], [-0.42, 0.86415],
           [-0.36, 0.86021], [-0.3, 0.85669], [-0.24, 0.85389], [-0.18, 0.85178], [-0.12, 0.84995], [-0.06, 0.84895], [0, 0.84861], [0.06, 0.84892],
           [0.12, 0.8499], [0.18, 0.85172], [0.24, 0.8538], [0.3, 0.85658], [0.36, 0.86009], [0.42, 0.86398], [0.48, 0.86842], [0.54, 0.87344],
           [0.6, 0.87889], [0.66, 0.8847], [0.72, 0.8908], [0.78, 0.89713], [0.9, 0.91033], [0.96, 0.91714], [1.02, 0.92407], [1.08, 0.93141],
           [1.2, 0.94498], [1.26, 0.95201], [1.32, 0.9584], [1.38, 0.96506], [1.44, 0.97088], [1.5, 0.97687], [1.62, 0.98698], [1.68, 0.99124],
           [1.74, 0.99486], [1.8, 0.9979], [1.86, 0.99965], [1.92, 0.99997], [4.8, 0.99997]]
---

## Findings

**The finding holds, and its open points can be closed. The period now stands without Gaia's help. The star sizes, which the finding had to assume, can be measured. They make the two stars only 0.5% heavier than its lowest values: about 1.12 and 1.07 suns. Gaia's speeds had the two stars swapped in 12 of 26 visits, but Gaia's own fit had already put that right.**

**1. The speeds.** Gaia DR4 gives two speeds for 26 visits. Within 2 hours on one day the star labels jump: -46 and +37 km/s, then +38 and -43. So we fitted the orbit without trusting the labels. Each visit could be swapped.

| | Labels free | Gaia's published orbit |
|---|---|---|
| Period, speeds alone | 21.5278 d | 21.5278 d |
| Ovalness | 0.500 | 0.498 |
| Swing of the two stars | 56.2 and 58.9 km/s | 56.0 and 58.5 km/s |
| Lowest weights | 1.13 and 1.08 suns | 1.114 and 1.066 suns |

- With the raw labels no orbit fits at all (16 of 26 visits are off by more than 5 errors).
- The 12 visits that our fit swaps are exactly the 12 that Gaia marks as "reordered". So anyone who uses these speeds must use that mark.
- The finding notes that 10 of 36 speeds were not used. There are also exactly 10 visits for which Gaia gives only one speed. In nine of them our orbit puts the two stars at most 50 km/s apart, so their lines ran together. They do not argue against the orbit.

**2. Six eclipses instead of three.** The finding had eclipses in sectors 2, 69 and 96. We add one at the very start of sector 96, one in sector 107 and the one in sector 29.

| Sector | Middle (BTJD) | Off the clock (min) | Depth |
|---|---|---|---|
| 2 | 1369.3208 | 0.0 ± 0.3 | 14.8% |
| 29 | 2101.3048 | +0.5 ± 0.4 | 15.1% |
| 69 | 3199.2802 | 0.0 ± 0.3 | 14.9% |
| 96 | 3909.7350 | -0.1 ± 0.3 | 14.8% |
| 96 | 3931.2640 | 0.0 ± 0.3 | 14.8% |
| 107 | 4275.7270 | +0.1 ± 0.3 | 14.7% |

- The two eclipses in sector 96 are 21.5290 ± 0.0003 days apart. This settles the period. The finding needed Gaia's period to choose between several values.
- Our clock: 1369.32075 + N x 21.528935 ± 0.000002 days (finding 21.528937).
- The sector 29 frames carry a mark for stray light, as the finding says. The eclipse is still clear in them.

**3. Sizes and tilt.** We fitted the shape of the four eclipses with 200-second images together with the speeds. The fit is good (misfit 98 for 100 points).

| | Star 1 (in front) | Star 2 (eclipsed) |
|---|---|---|
| Size (suns) | 1.04 (0.99 to 1.11) | 0.99 (0.92 to 1.04) |
| Weight (suns) | 1.12 ± 0.03 | 1.07 ± 0.03 |

- The two sizes add up to 2.03 ± 0.05 suns. The finding expected about 2.0.
- The tilt is 86.9 ± 0.2 degrees. This adds 0.45 ± 0.05% to the lowest weights. The finding allowed up to 3%.
- **A check that uses no eclipse.** Brightness, color and distance give 1.42 ± 0.04 suns for both stars taken together (the root of the summed squares). The eclipses and speeds give 1.44 ± 0.03.

**4. Why there is only one eclipse.** At the other line-up the stars are three times farther apart. With our tilt they then miss each other by a wide margin: the gap between their centers is 1.7 times the sum of their sizes. In all six sectors we see nothing there (0.003 ± 0.004% on average).

## Controls

- **Planted orbits.** 200 made-up sets of speeds with random swaps gave back 56.3 and 58.9 km/s for a true 56.2 and 58.9.
- **Which visits are used.** Visits drawn at random with repeats give 1.13 ± 0.06 and 1.08 ± 0.05 suns. Visits with widely split speeds give 1.16 and 1.10. Those with less split speeds give 1.06 and 1.04. So ± 0.05 suns is the fairer error for the weights, the same as the finding's.
- **Other periods.** Seven other periods from 3.1 to 43 days all fit the speeds much worse. Gaia DR3's 3.106 days is among them.

## Tests that did not settle anything

- **Which star is larger.** One eclipse alone does not fix this. The size ratio is 0.95 ± 0.10.

## Limits

- The speeds scatter more than Gaia's errors say. We added 1.45 km/s so that the misfit is normal.
- Both stars have the same darkening towards the edge in our fit. Spots and light from other stars are left out.
- The eight chains of the size fit agree only to within 0.6 of the error for the sizes, the tilt and the surface brightness.
- Our first run of the size fit had chains that started outside the allowed range. We repaired this and ran it again.
- The smallest aperture in sector 96 gives a lower depth (13.1%) in our cutouts too, and the larger ones give 14.3 to 14.4%. So the odd 8% in the finding is likely an effect of a small aperture, but we did not trace it.
- One web search found no earlier report of these eclipses.

## Next steps

- A few high-resolution spectra at the largest split would cut the error of the weights to below 1%. That would make this a good test pair for stars like the Sun.
