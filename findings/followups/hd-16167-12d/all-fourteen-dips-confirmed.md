---
parent: hd-16167-12d
id: all-fourteen-dips-confirmed
title: "HD 16167: all fourteen dips confirmed, and a blind search finds the 12.42 days first"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Our own light curves from the raw TESS images show all 14 dips that could be measured. A blind search puts 12.421 days first at 12.9 sigma, above all shuffled copies. The light is lost on the star itself, and the planet is about 2.7 Earths wide."
reproduce:
  command: cd findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/chart.csv
      label: The numbers in the chart
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/tap.py
      label: "Asks the Gaia archive"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/cfg.py
      label: "The star and the clock"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/clock.py
      label: "Sun correction"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/lc.py
      label: "Own TESS light"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/lc.txt
      label: "Output"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/dips.py
      label: "Dip strength in two ways"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/dips.txt
      label: "Output"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/blind.py
      label: "Blind search"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/blind.txt
      label: "Output"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/shuf.py
      label: "Shifted copies"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/shuf.txt
      label: "Output"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/blind2.py
      label: "Second, stricter search"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/blind2.txt
      label: "Output"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/phase.py
      label: "Other starting times"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/phase.txt
      label: "Output"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/size.py
      label: "Size and length"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/size.txt
      label: "Output"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/where.py
      label: "Where the light is missing"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/where.txt
      label: "Output"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/rv.py
      label: "Mass limit from Gaia speeds"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/rv.txt
      label: "Output"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/p_fold_a.csv
      label: "Plot: folded light"
    - path: findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/p_fit_a.csv
      label: "Plot: planet model"
  data_inputs: "TESS full-frame cutouts (MAST); Gaia DR4 stars and epoch radial velocities (ESA)"
evidence:
  - label: "Dips seen in own light"
    value: "14 of 14, at 14 to 15 sigma together"
  - label: "Blind search"
    value: "12.421 days first, 12.9 sigma (shuffled copies: 10.0 at most)"
  - label: "Weakest dip"
    value: "2.5 sigma; at any other starting time −0.3 at best"
  - label: "Width of the planet"
    value: "2.7 (2.5 to 3.0) Earths (entry: 2.46 ± 0.15)"
  - label: "Mass"
    value: "below 4 Jupiters (95%, round orbit)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/hd-16167-12d/code/all-fourteen-dips-confirmed/chart.csv", "x": "x", "y": ["s1"], "line": ["s2"]}
    mode: "scatter"
    x_label: "Hours from the middle of the dip"
    y_label: "Light of the star (parts per million)"
    series:
      - label: "Fourteen dips together"
        style: points
        points:
          [[-11.48, -25], [-10.48, -8], [-9.48, 10], [-8.47, -36], [-7.48, 45], [-6.48, -4], [-5.48, 76], [-4.48, 10],
           [-3.48, -67], [-2.48, -183], [-1.48, -402], [-0.48, -412], [0.53, -422], [1.52, -423], [2.52, -145], [3.53, 72],
           [4.53, -46], [5.53, -11], [6.53, 34], [7.53, -2], [8.52, -100], [9.52, -2], [10.52, 49], [11.52, -66]]
      - label: "Planet model"
        style: line
        points:
          [[-12, 0], [-2.8, 0], [-2.6, -96], [-2.4, -225], [-2.2, -328], [-2, -357], [-1.8, -376], [-1.6, -390],
           [-1.4, -401], [-1.2, -409], [-1, -415], [-0.8, -420], [-0.4, -426], [0, -428], [0.2, -428], [0.4, -427],
           [0.6, -425], [0.8, -422], [1, -418], [1.2, -412], [1.4, -405], [1.6, -396], [1.8, -384], [2, -368],
           [2.2, -344], [2.4, -296], [2.6, -160], [2.8, -40], [3, 0], [12, 0]]
---

## Findings

**The signal holds up. We made our own light curves from the raw TESS images of all seven sectors. All 14 dips that we could measure are there, including the two at the edge that the entry did not count. A blind search finds 12.421 days first.**

| | Entry | This check |
|---|---|---|
| Dips measured | 12 | 14 of 14 |
| Strength at the known clock | 11 sigma | 14.9 and 14.0 sigma (two methods) |
| Blind search | 10.2 sigma at 12.4212 days | 12.9 sigma at 12.421 days |
| Mean depth | 326 ± 30 ppm | 359 ± 24 and 352 ± 25 ppm |
| Length | 5.3 (5.1 to 5.4) h | 5.3 (5.1 to 5.6) h |
| Width of the planet | 2.46 ± 0.15 Earths | 2.7 (2.5 to 3.0) Earths |

The first method compares each dip with a smooth curve through the light beside it. The second models noise that remembers its past.

### The dips line up only at this clock

We kept the period and tried 558 other starting times. Each time we looked at the weakest dip of the set.

| | Weakest dip |
|---|---|
| At the entry's clock (14 dips) | 2.5 sigma |
| Best of all other starting times | −0.3 sigma |

So at every other starting time at least one dip is missing. Single dips are weak, but none of them fails.

### The older data

The entry says that sectors 3, 30 and 97 alone could not find the period, because a chance signal at 26.4 days was stronger. In our light, those three sectors put 12.421 days first (9.1 sigma, 7 dips). But shuffled copies of them reach up to 10.2 sigma. So this agrees with the clock, and it is not proof on its own. At the clock of the entry, the older sectors give 9.4 sigma and the 2026 sectors give 9.2. At 400 other starting times, neither half gives more than 3.3.

## Controls

- **Shifted sectors.** We moved every sector by a random time, 60 times. The strongest false signal reached 10.0 sigma with the dips left in and 9.1 with the dips cut out. The real one has 12.9.
- **Upside down.** The strongest signal is 8.5 sigma. With the dips cut out, the right-way-up light gives 7.8.
- **Right star.** The light is lost 2.5 ± 2.0″ west and 0.2 ± 1.9″ north of the star. The neighbour 25″ away would have to lose 118% of its light, which is impossible. The one at 67″ would need 149%.
- **Three aperture sizes** give middle depths of 410, 415 and 404 ppm.
- **Half an orbit later** there is nothing (−16 ppm, −0.5 sigma). Odd and even dips agree (378 and 431 ppm).
- **Gaia speeds.** The star does not move in step with the clock (−0.10 ± 0.19 km/s). That keeps the companion below 4 Jupiter masses (95%, round orbit). The entry gives 6 at 3 sigma.

## Tests that did not settle anything

- **A second blind search** asks that every single dip is above 1.5 sigma in both methods. It misses 12.42 days and finds twice that, 24.84 days, at 6.8 sigma (shuffled copies reach 6.7). The reason is one dip in sector 104, which has only 1.0 sigma in the second method. The rule is too strict for dips this weak. At a period of 24.84 days the dips in between would be unexplained, and they are there.
- **One strong dip.** The dip in sector 107 on BJD 2461275.72 is deeper than the rest (646 ± 78 ppm) and the next one is shallower (214 ± 78). In the small aperture all the dips agree well. We think this is noise. Without that one dip the others still add up to 12 to 13 sigma.
- **Star density.** For a round orbit the dips ask for 0.34 (0.08 to 0.50) times the Sun's density. The star has 0.49. That fits, but it is a weak test. (Corrected on 1 January 2027: our formula was wrong by a factor of 4.19, and we first gave 1.4 (0.35 to 2.1).)

## Limits

- This is the same TESS data as in the entry. There are no other sectors yet. Three more dips fell at gaps or at the edge of the data, where we could not measure them.
- We did not repeat the entry's false-alarm odds. An unseen faint star very close to this one is not ruled out by our tests. Sharp images would help.
- The planet's width uses 1.27 Suns for the star, as in the entry.
- Our noise estimate is the scatter at other moments of the same sector.

## Next steps

- The next dips, as seen from Earth, come on 6 January 2027 at 20:30, 19 January at 06:38 and 31 January at 16:46 UTC. That agrees with the entry within 8 minutes.
- We found no precise speeds of this star in the ESO archive. At magnitude 9.5 it is bright enough for HARPS or ESPRESSO to weigh the planet.
