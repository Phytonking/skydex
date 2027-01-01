---
parent: tic-162494262-23d
id: own-light-curves-show-the-same-dips
title: "TIC 162494262: own light curves show the same 22.92-day dips, and not at other turns of the star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Our own light curves and two own methods find the dips at 11.8 and 6.2 sigma. A blind search gives 22.918 days. The dips do not come back one turn of the star earlier or later, so spots do not explain them."
reproduce:
  command: cd findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/clock.py
      label: "Sun correction"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/lc.py
      label: "Own TESS light"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/lc.txt
      label: "Its output"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/stars.csv
      label: "Gaia DR4 stars in the field"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/dips.py
      label: "Dip strength in two ways, with the rule"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/dips.txt
      label: "Its output"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/blind.py
      label: "Blind search, halves, turning of the star"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/blind.txt
      label: "Its output"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/shuffle.py
      label: "Shuffled sectors"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/shuffle.txt
      label: "Its output"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/shuffle2.py
      label: "Shuffled sectors without the dips"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/shuffle2.txt
      label: "Its output"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/bump_free.py
      label: "Takes the dips out"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/bump.py
      label: "Bright edges, planted dips, odd and even"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/bump.txt
      label: "Its output"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/size.py
      label: "Size and length of the dip"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/size.txt
      label: "Its output"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/place.py
      label: "Where the light is missing"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/place.txt
      label: "Its output"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/p_fold.csv
      label: "Plot: folded light"
    - path: findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/p_fit.csv
      label: "Plot: planet model"
  data_inputs: "TESS full-frame cutouts of sectors 16, 23, 24, 25, 50, 51, 52 and 77 (MAST), Gaia DR4"
evidence:
  - label: "Strength of the dip"
    value: "967 +- 82 ppm, 9 dips"
  - label: "Blind search"
    value: "22.918 days at 11.4 sigma; 135 noise copies reach 8.2 at most"
  - label: "One to four turns of the star away"
    value: "1.4 sigma at most"
  - label: "Width"
    value: "4.2 (4.0 to 4.6) Earths for a star of 1.23 Suns"
  - label: "Place"
    value: "5.0 +- 2.1 arcsec west, 1.5 +- 2.1 south of the star"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-162494262-23d/code/own-light-curves-show-the-same-dips/chart.csv", "x": "x", "y": ["s1"], "line": ["s2"]}
    mode: "scatter"
    x_label: "Hours from the middle of the dip"
    y_label: "Light of the star (parts per million)"
    series:
      - label: "Nine dips, one-hour means"
        style: points
        points:
          [[-11.47, -72], [-10.47, 27], [-9.47, 18], [-8.47, -60], [-7.47, -7], [-6.47, 91], [-5.47, -81], [-4.47, 35],
           [-3.47, -6], [-2.47, -714], [-1.47, -1044], [-0.47, -1098], [0.53, -1059], [1.53, -1055], [2.53, -668], [3.53, 16],
           [4.53, -50], [5.53, 16], [6.53, -17], [7.53, 35], [8.53, -29], [9.52, 27], [10.54, -6], [11.51, 57]]
      - label: "Planet model"
        style: line
        points:
          [[-12, 0], [-3.2, 0], [-3, -49], [-2.8, -327], [-2.6, -665], [-2.4, -858], [-2.2, -926], [-2, -972],
           [-1.8, -1006], [-1.6, -1033], [-1.4, -1053], [-1.2, -1070], [-1, -1082], [-0.8, -1092], [-0.6, -1099], [-0.4, -1104],
           [0, -1109], [0.2, -1108], [0.4, -1105], [0.8, -1094], [1, -1085], [1.2, -1073], [1.4, -1058], [1.6, -1038],
           [1.8, -1014], [2, -981], [2.2, -938], [2.4, -877], [2.6, -740], [2.8, -411], [3, -106], [3.2, 0],
           [12, 0]]
---

## Findings

**The dips are real. We made new light curves from the raw TESS images and measured the dips with two methods of our own. Both find them at the clock of the entry. One method can measure all nine dips, the other eight, and every single one is a dip. A blind search of our light finds the same period, 22.918 days. The turning of the star does not explain them.**

| | Our result | The entry |
|---|---|---|
| Period found blind | 22.918 days, 11.4 sigma | 22.918 days, 10.0 sigma |
| Strength of the dip (noise with memory) | 967 ± 82 ppm, 9 dips | 738 ± 74 ppm in its raw-image light, flat box |
| Strength of the dip (simple curve) | 1020 ± 164 ppm, 8 dips | 817 ± 156 ppm, star waves, 7 dips |
| Depth in the middle | 1109 ppm | about 1070 ppm |
| Length | 5.8 (5.7 to 6.1) hours | 5.9 (5.5 to 6.0) |
| Width, for a star of 1.23 Suns | 4.2 (4.0 to 4.6) Earths | 4.1 ± 0.3 |
| Clock | 0.03 (−0.02 to 0.06) hours from the entry's | |

Our rule was fixed before we measured any dip: both methods must give 300 to 1,100 ppm with at least 4 sigma. They give 11.8 and 6.2 sigma. The strengths in the two columns are not measured in the same way: the entry uses a flat box, and we use the shape of a transit. So only the depth in the middle can be compared directly.

### It is not the star's turning

The entry names this as the main doubt: ten turns of 2.297 days are almost one orbit. We made a direct test. If spots made the dips, the same dip should come back one turn later and one turn earlier, because such spots usually live longer than one turn.

| Moved by | −4 | −3 | −2 | −1 | **0** | +1 | +2 | +3 | +4 turns |
|---|---|---|---|---|---|---|---|---|---|
| Strength (sigma) | −0.2 | −1.4 | −1.4 | 0.8 | **11.5** | 1.4 | 0.3 | −0.4 | −0.9 |

With any turning period from 2.2 to 2.4 days, the highest value is 2.8.

### Each half shows it

- The entry's clock gives 7.5 sigma in 2019–2020 and 8.8 sigma in 2022–2024. At 400 other clocks the highest is 3.6.
- A blind search of 2022–2024 alone finds 22.918 days first.
- A blind search of 2019–2020 alone does **not**: a signal at 30.27 days is a little stronger (8.2 against 7.5 sigma). The entry finds 22.92 days first there too. So this half is weaker evidence than the entry says.

## Controls

- **Shuffled sectors.** We moved every sector by a random time and searched again. In 135 copies with the dips taken out first, the strongest signal reaches 8.2 sigma (usually 6.7). The real one has 11.4. If the dips stay in the light, 180 copies reach up to 10.3, because some dips line up again by chance.
- **Upside down.** The strongest signal is 6.8 sigma. With the dips cut out it is 6.7.
- **Right star.** The light is lost 5.0 ± 2.1″ west and 1.5 ± 2.1″ south of the star. That is 2.4 sigma from the star itself, but the pixels of TESS are 21″ wide. The only neighbour that matters, 36″ away, fits much worse (chi-square worse by 101).
- **Three aperture sizes** give 954 to 967 ppm.
- **Planted dips.** At 200 other clocks we get the right depth back, and they scatter by 107 ppm. Our usual error is 97 ppm there.
- **Bright edges.** The light looks 450 ppm too bright 5 hours before and after the dips. The entry saw this as well. Our planted dips make the same edges (−437 and −440 ppm), and they vanish when we take the dips out. So the method makes them.
- **No extra dips** half an orbit later (−97 ppm, −1.0 sigma), or at a third, a quarter or a fifth of the period (2.0 sigma at most).

## Tests that did not settle anything

- **Sector 78.** TESS lists this sector for the star, and the entry does not mention it. We hoped for a blind test. But the star falls just off the edge of the camera chip, and the data start a week after the predicted dip.
- **Odd and even dips** have 915 ± 133 and 1169 ± 107 ppm. This is a difference of 1.5 sigma, which is not significant. In the entry they are equal.
- **Star density.** For a round orbit the dips ask for a star of 0.54 (0.18 to 0.76) Suns in density. The star itself has 0.67. These agree. (Corrected on 1 January 2027: our formula was wrong by a factor of 4.19, and we first gave 2.25 (0.75 to 3.17).)

## Limits

- This is the same TESS data as in the entry. We used other light curves and other methods, but no new dips.
- We did not repeat the calculation of the odds or the test of Gaia's speeds. Our tests show that the dips are real and on this star to within a few arcseconds. They do not show that the cause is a planet.
- Our first filter for bad points had a mistake and threw away too much light. We fixed it before we measured any dip.

## Next steps

- The next dips are centred on 7 January 2027 at 09:47, 30 January at 07:48 and 22 February at 05:48 UTC, as seen from Earth (± 9 minutes, from the entry's clock). A dip of 0.1% is hard to see from the ground.
- Speeds would be the best test, but the star turns fast, so they would be rough.
