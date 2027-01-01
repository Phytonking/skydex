---
parent: tess-independent-search-2-more-candidates-2027
id: all-dips-confirmed-and-no-heavy-companion
title: "TIC 403992654 and TIC 155169961: every dip confirmed, and Gaia rules out a heavy companion"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Our own light curves show all five and all four dips of the two planet candidates. Gaia speeds keep the companions below 4 and 8 Jupiter masses on round orbits, so they are not stars. Our blind search finds only one of the two."
reproduce:
  command: cd findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/tap.py
      label: "Asks the Gaia archive"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/run.sh
      label: "Runs every test"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/cfg.py
      label: "The two stars"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/clock.py
      label: "Sun correction"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/lc.py
      label: "Own TESS light"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/lc_a.txt
      label: "Output, TIC 403992654"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/lc_b.txt
      label: "Output, TIC 155169961"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/dips.py
      label: "Dip strength in two ways"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/dips_a.txt
      label: "Output, TIC 403992654"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/dips_b.txt
      label: "Output, TIC 155169961"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/blind.py
      label: "First blind search"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/blind_a.txt
      label: "Output, TIC 403992654"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/blind_b.txt
      label: "Output, TIC 155169961"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/blind2.py
      label: "Second blind search"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/blind2_a.txt
      label: "Output, TIC 403992654"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/blind2_b.txt
      label: "Output, TIC 155169961"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/phase.py
      label: "Other starting times"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/phase_a.txt
      label: "Output, TIC 403992654"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/phase_b.txt
      label: "Output, TIC 155169961"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/size.py
      label: "Size and length"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/size_a.txt
      label: "Output, TIC 403992654"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/size_b.txt
      label: "Output, TIC 155169961"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/where.py
      label: "Where the light is missing"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/where_a.txt
      label: "Output, TIC 403992654"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/where_b.txt
      label: "Output, TIC 155169961"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/rv.py
      label: "Mass limit from Gaia speeds"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/rv_a.txt
      label: "Output, TIC 403992654"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/rv_b.txt
      label: "Output, TIC 155169961"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/p_fold_a.csv
      label: "Plot: TIC 403992654"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/p_fit_a.csv
      label: "Plot: its model"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/p_fold_b.csv
      label: "Plot: TIC 155169961"
    - path: findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/p_fit_b.csv
      label: "Plot: its model"
  data_inputs: "TESS full-frame cutouts (MAST); Gaia DR4 stars and epoch radial velocities (ESA)"
evidence:
  - label: "Dips seen in own light curves"
    value: "5 of 5 and 4 of 4, at 10 to 13 sigma together"
  - label: "Weakest dip, against all other starting times"
    value: "4.1 and 4.6 sigma against 0.8"
  - label: "Mass of the companions (95%, round orbit)"
    value: "below 4 and below 8 Jupiters"
  - label: "Width"
    value: "4.5 (4.2-4.9) and 4.8 (4.5-5.2) Earths"
  - label: "Blind search"
    value: "36.26 days found; 25.12 days lost in stray light"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tess-independent-search-2-more-candidates-2027/code/all-dips-confirmed-and-no-heavy-companion/chart.csv", "x": "x", "y": ["s1", "s3"], "line": ["s2", "s4"]}
    mode: "scatter"
    x_label: "Hours from the middle of the dip"
    y_label: "Light of the star (parts per million)"
    series:
      - label: "TIC 403992654, five dips"
        style: points
        points:
          [[-11.41, -211], [-10.41, -16], [-9.41, 19], [-8.41, 50], [-7.41, 136], [-6.41, 80], [-5.41, 114], [-4.41, 126],
           [-3.41, -179], [-2.41, -784], [-1.41, -982], [-0.41, -901], [0.59, -1028], [1.59, -806], [2.59, -644], [3.59, -21],
           [4.59, 162], [5.59, 75], [6.59, 19], [7.59, 189], [8.59, 182], [9.59, 214], [10.59, 31], [11.48, 217]]
      - label: "TIC 155169961, four dips"
        style: points
        points:
          [[-11.45, 74], [-10.45, 101], [-9.45, 91], [-8.45, -17], [-7.45, -66], [-6.45, -173], [-5.45, 66], [-4.45, 40],
           [-3.45, 136], [-2.45, -1001], [-1.45, -881], [-0.45, -1157], [0.55, -1053], [1.55, -1032], [2.55, -647], [3.55, -122],
           [4.55, 127], [5.55, -92], [6.55, 107], [7.55, -210], [8.55, 10], [9.55, 36], [10.55, 134], [11.41, -114]]
      - label: "Its planet model"
        style: line
        points:
          [[-12, 0], [-3.6, 0], [-3.4, -86], [-3.2, -366], [-3, -675], [-2.8, -814], [-2.6, -873], [-2.4, -915],
           [-2.2, -947], [-2, -971], [-1.8, -991], [-1.6, -1008], [-1.4, -1021], [-1.2, -1031], [-0.8, -1046], [-0.6, -1051],
           [-0.4, -1054], [0, -1056], [0.4, -1053], [0.6, -1050], [1, -1038], [1.2, -1029], [1.4, -1018], [1.6, -1005],
           [1.8, -988], [2, -967], [2.2, -941], [2.4, -907], [2.6, -862], [2.8, -797], [3, -613], [3.2, -299],
           [3.4, -45], [3.6, 0], [12, 0]]
      - label: "Its planet model"
        style: line
        points:
          [[-12, 0], [-3.4, 0], [-3.2, -72], [-3, -366], [-2.8, -703], [-2.6, -868], [-2.4, -932], [-2.2, -977],
           [-2, -1011], [-1.8, -1037], [-1.6, -1057], [-1.4, -1074], [-1.2, -1086], [-1, -1096], [-0.8, -1104], [-0.6, -1109],
           [-0.4, -1113], [-0.2, -1115], [0.2, -1113], [0.4, -1109], [0.6, -1103], [0.8, -1096], [1, -1086], [1.2, -1073],
           [1.4, -1056], [1.6, -1035], [1.8, -1009], [2, -975], [2.2, -929], [2.4, -863], [2.6, -684], [2.8, -345],
           [3, -60], [3.2, 0], [12, 0]]
---

## Findings

**Both signals hold up. We made our own light curves from the raw TESS images, and every dip that TESS could see is there: five for TIC 403992654 and four for TIC 155169961. New: Gaia's speeds rule out a star or a brown dwarf as the cause on these orbits, if the orbits are close to round.**

| | TIC 403992654 | TIC 155169961 |
|---|---|---|
| Period (the entry's) | 25.12 days | 36.26 days |
| Dips we see | 5 of 5 | 4 of 4 |
| Strength, simple curve | 977 ± 82 ppm (11.9 sigma) | 1107 ± 90 ppm (12.3 sigma) |
| Strength, noise with memory | 930 ± 93 ppm (10.0 sigma) | 1090 ± 82 ppm (13.3 sigma) |
| Depth in the middle (entry) | 1056 ppm (1078) | 1115 ppm (1058) |
| Length (entry) | 6.6 (6.4 to 7.0) h (7.2) | 6.0 (5.8 to 6.4) h (6.5) |
| Width in Earths (entry) | 4.5 (4.2 to 4.9) (4.8) | 4.8 (4.5 to 5.2) (5.0) |
| **Mass of the companion (95%)** | **below 4 Jupiters** | **below 8 Jupiters** |

### The dips line up only at this clock

We kept the period and tried every other starting time, more than 1,100 for each star. Each time we looked at the weakest dip of the set.

| | TIC 403992654 | TIC 155169961 |
|---|---|---|
| Weakest dip at the entry's clock | 4.1 sigma | 4.6 sigma |
| Best of all other starting times | 0.8 sigma | 0.8 sigma |

### New: no heavy companion

Gaia DR4 lists single speeds of both stars, 38 and 73 usable ones. A star or brown dwarf on these orbits (13 Jupiters or more) would make its host swing by about 0.8 km/s or more. We find swings of −0.02 ± 0.17 and 0.23 ± 0.18 km/s, so nothing. This was not in the entry.

## Controls

- **Right star.** The light is lost 4.5 ± 1.5″ east and 1.7 ± 1.5″ north of TIC 403992654, and 0.4 ± 1.7″ west and 0.1 ± 1.7″ south of TIC 155169961. A TESS pixel is 21″ wide. In both fields the target fits clearly better than any neighbour (chi-square better by 67 and 59).
- **Three aperture sizes** give the same strengths within the errors.
- **Half an orbit later** there is nothing (−8 ppm and −70 ppm). So the periods are not half as long, and there is no second eclipse there.
- **Odd and even dips** differ by 1063 against 717 ppm, and 1157 against 990 ppm. We do not count this as a real difference, because the single dips have errors of 140 to 220 ppm.

## Tests that did not settle anything

- **Blind search.** For TIC 155169961 it works: 36.258 days comes first with 11.1 sigma, and 60 shuffled copies reach 9.9 at most. For TIC 403992654 it fails. The period comes only fourth (11.2 sigma). Stray light in this crowded field makes false signals that are just as strong (up to 15.9 in shuffled copies). So we can confirm this clock, but we would not have found it on our own.
- **Star density.** For a round orbit the dips ask for stars of 0.42 (0.13 to 0.55) and 0.76 (0.26 to 1.11) Suns in density. The stars have 0.42 and 0.35. Both fit. The mismatch for the second star that we reported at first was our mistake. (Corrected on 1 January 2027: our formula was wrong by a factor of 4.19, and we first gave 1.8 and 3.2.)
- **Place of the dips.** The 4.5″ shift for TIC 403992654 is 3 sigma from zero. We think stray light causes it, because single dips scatter by up to 9″. But the nearest neighbour of some weight (19″ away) is not ruled out by this shift alone. It would have to fade by 22%.

## Limits

- This is the same TESS data as in the entry. There are no newer sectors for these stars. In sector 41, TIC 403992654 falls off the camera chip.
- **We changed our rules once.** Our first settings accepted only two of the five dips of TIC 403992654. The others lie near gaps or in light flagged for stray light. After seeing them in a plot, we used a shorter window and allowed that flag, for both stars.
- We also wrote a second, sturdier blind search after the first one gave nonsense near the gaps. The results above are from the second one. In the first one neither planet came first.
- The mass limits assume a round orbit. They also say nothing about a pair of faint stars hidden behind the target that eclipse each other. Sharp images are still needed.
- We did not check the two weaker candidates in the entry's table, or its false-alarm odds.

## Next steps

- The next dips, as seen from Earth: TIC 403992654 on 19 January 2027 at 05:01 and 13 February at 07:59 UTC. TIC 155169961 on 31 January at 07:45 and 8 March at 14:02 UTC. The January times agree with the entry within two minutes.
- Speeds good to a few metres per second could weigh the planets. Both stars are bright enough for that.
