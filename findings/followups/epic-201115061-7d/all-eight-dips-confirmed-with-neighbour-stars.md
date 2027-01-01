---
parent: epic-201115061-7d
id: all-eight-dips-confirmed-with-neighbour-stars
title: "EPIC 201115061: all eight dips confirmed in a new light curve"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "We made a new light curve from the K2 pixels, with the pointing taken from 35 neighbour stars. All eight dips are there, 1,149 ± 126 ppm deep. A blind search finds the same period, and 68 neighbour stars show nothing at these times."
reproduce:
  command: cd findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/chart.csv
      label: The numbers in the chart
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/fetch.sh
      label: "Fetches the K2 pixel files"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/near.py
      label: "Finds the neighbour stars"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/near.txt
      label: "List of neighbour stars"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/run.sh
      label: "Runs every test"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/cache.py
      label: "Turns the pixel files into small files"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/lib.py
      label: "Light and position of each star"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/base.py
      label: "Pointing from the neighbour stars"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/base.txt
      label: "Output"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/fit.py
      label: "Joint fit of trend, pointing and dips"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/main.py
      label: "Depth of every dip, five pixel circles"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/main.txt
      label: "Output"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/tests.py
      label: "Other phases, blind search, neighbours, early data, clock"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/t_phase.txt
      label: "Output, other phases"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/t_blind.txt
      label: "Output, blind search"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/t_near.txt
      label: "Output, neighbour stars"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/t_early.txt
      label: "Output, ninth dip"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/t_ephem.txt
      label: "Output, clock"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/neighbours.csv
      label: "Every neighbour star"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/where.py
      label: "Place of the lost light"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/where.txt
      label: "Output"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/p_fold.csv
      label: "Plot: folded light"
    - path: findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/p_model.csv
      label: "Plot: dip"
  data_inputs: "K2 target pixel files of campaign 10, parts c101 and c102 (MAST), for the star and 69 neighbours"
evidence:
  - label: "Mean depth"
    value: "1,149 ± 126 ppm; entry 1,039 ± 117"
  - label: "Blind search"
    value: "7.437 days first, strength 9.0; 100 scrambled copies reach 8.0 at most"
  - label: "68 neighbour stars at the same times"
    value: "strongest 1.8 sigma"
  - label: "Place of the lost light"
    value: "on the star, with an error of about 0.5 pixels (2 arcsec)"
  - label: "Ninth dip in unused early data"
    value: "2,305 ± 530 ppm, not proof: similar stars scatter by 690"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/epic-201115061-7d/code/all-eight-dips-confirmed-with-neighbour-stars/chart.csv", "x": "x", "y": ["s2"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Hours from the middle of the dip"
    y_label: "Change of light (ppm)"
    series:
      - label: "Eight dips folded, this check"
        style: points
        points:
          [[-9.6, -93], [-9.1, -207], [-8.6, 197], [-8.1, 129], [-7.6, 18], [-7.1, 680], [-6.6, -3], [-6.11, 49],
           [-5.61, -35], [-5.11, 346], [-4.61, -497], [-4.11, 204], [-3.61, -13], [-3.11, 105], [-2.61, -186], [-2.11, -33],
           [-1.61, -369], [-1.11, -1068], [-0.61, -1265], [-0.12, -941], [0.38, -1363], [0.88, -1176], [1.38, -356], [1.88, 277],
           [2.38, -110], [2.88, 135], [3.38, -184], [3.88, -193], [4.38, 285], [4.88, 76], [5.38, -173], [5.88, 245],
           [6.37, -75], [6.87, 298], [7.37, 6], [7.87, 193], [8.37, 135], [8.87, 30], [9.37, -77]]
      - label: "Dip of 1,149 ppm"
        style: line
        points:
          [[-9.6, 0], [-1.92, 0], [-1.68, -80], [-1.44, -581], [-1.2, -1077], [-0.96, -1149], [0.96, -1149], [1.2, -1077],
           [1.44, -581], [1.68, -80], [1.92, 0], [9.6, 0]]
---

## Findings

**The dips are real. We made a new light curve from NASA's pixels and corrected the pointing with 35 neighbour stars, not with the star itself. All eight dips show up at the entry's times. A blind search finds the same period first. None of 68 neighbour stars shows dips at these times.**

| | Entry (public light) | This check |
|---|---|---|
| Mean depth (ppm) | 1,039 ± 117 | 1,149 ± 126 |
| Period (days) | 7.437 ± 0.004 | 7.435 ± 0.003 |
| Middle of a dip (BJD − 2457000) | 626.826 ± 0.008 | 626.821 ± 0.005 |
| Best length of the dips | 3.0 h | 3.0 h |
| Strength in the period search | 8.9 | 9.0 |
| Strongest of 100 scrambled copies | 7.3 | 8.0 |

Both checks use the same K2 pixels. So this tests the way the light was cleaned, not the telescope.

### The dips one by one

The error comes from the noise of the light curve.

| BJD − 2457000 | Depth (ppm) |
|---|---|
| 589.64 | 1,251 ± 355 |
| 604.51 | 1,413 ± 363 |
| 611.95 | 1,155 ± 336 |
| 619.39 | 878 ± 376 |
| 626.83 | 1,489 ± 376 |
| 634.26 | 1,339 ± 335 |
| 641.70 | 965 ± 342 |
| 649.14 | 652 ± 372 |

The dip at 604.51 comes soon after the 15-day gap. It is missing in the public K2SFF light curve, and the entry calls this a main doubt. In our light it is there. So is the dip at 589.64 before the gap, which the public light curves do not cover.

### A ninth dip that the entry did not use

K2 also took six days of data before the main part of the campaign (file c101, 6 to 13 July 2016). The entry does not mention them. One more dip should fall there, at 582.20, and six exposures cover it. We find a dip of 2,305 ± 530 ppm. But this does not count as proof, see below.

## Controls

- **Neighbour stars.** We measured 68 stars within 20 arcminutes at the same eight times, in the same way. The strongest reaches 1.8, and the middle one 0.06. So the dips are not a shared fault of the camera.
- **Other phases.** At 397 other phases of the orbit the mean depth scatters by 193 ppm and never passes 412. By this stricter measure the dips are 6.0 sigma.
- **Scrambled light.** We took the dips out and shuffled pieces of two days, 100 times. The strongest signal was 8.0. The real one is 9.0. Upside down, the real light gives 6.3.
- **Odd and even dips.** 1,184 ± 202 and 1,120 ± 161 ppm. Half an orbit later: 254 ± 132 ppm, which is 1.3 times the scatter at other phases.
- **Size of the pixel circle.** From 1.5 to 3.5 pixels, the depth stays between 1,095 and 1,260 ppm. We chose 2.0 pixels because it has the lowest noise.
- **Which star.** The lost light lies on the star. It is off by 0.1 to 0.4 pixels (up to 1.5 arcsec) in each direction, with an error of about 0.5 pixels (2 arcsec) in the better version. Of 230 dips planted on the star itself, 62 to 97% land as far off or further, depending on the settings.

## Tests that did not settle anything

- **The ninth dip.** In the early data the star sits at the edge of its stamp, and part of its light is cut off. We measured 21 stars of similar brightness at the same time. They show a false dip of 456 ppm in the middle, with a scatter of 690. So the star stands out by less than 3 sigma. With other settings its dip is 1,200 to 3,200 ppm deep. The smallest pixel circle (1.5) is useless here. The data lean toward a ninth dip, no more.
- **A second way to place the lost light.** We compared exposures one thruster cycle (5.9 hours) apart. The star moves too much for this. The noise is 8,700 ppm.

## Limits

- It is still one telescope and one campaign.
- We did not repeat the odds of 2% for a false alarm, the size of the star, or the planet fit. Our depth is 11% larger than the entry's. That would make the planet about 5% wider, well within the entry's errors.
- An unseen star within about 2 arcsec would still fit the data.
- Our first period search used steps that were too coarse and preferred half the period. Our first neighbour test lost half of the stars because of a file error. A first version of the position test seemed to put the lost light 1.3 pixels off the star, because it divided by a depth that was too small. We fixed all three and ran everything again.

## Next steps

- A sharp image of the star would show or rule out a close companion.
- The early data could be used better with a model of the star's image that allows for the cut edge.
