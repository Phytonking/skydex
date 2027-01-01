---
parent: lithium-rich-halo-stars
id: lithium-confirmed-three-stars-with-hidden-partners
title: "Lithium-rich halo stars: lithium confirmed, and three of them seem to have a hidden partner"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Our own line fits confirm the lithium in all 50 unflagged DESI stars. The extra sodium is real for the group but strong in only half of the stars. Three stars swing in Gaia data as if a hidden partner pulls them; two of these are in no Gaia orbit list."
reproduce:
  command: cd findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/chart.csv
      label: The numbers in the chart
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/dl.py
      label: "Data Lab query"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/tap.py
      label: "Gaia archive query"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/run.sh
      label: "Runs every test"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/pick.py
      label: "Picks 20 twins per star"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/pick.csv
      label: "Stars and twins"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/spec.py
      label: "Fetches DESI spectra"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/lines.py
      label: "Line strengths"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/lines.csv
      label: "Output"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/comp.py
      label: "Stars against twins"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/comp.txt
      label: "Output"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/comp.csv
      label: "Output"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/sodium.py
      label: "Stricter sodium test"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/sodium.txt
      label: "Output"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/sodium_mine.csv
      label: "Sodium of each fast star"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/others.py
      label: "Barium, strontium, carbon"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/others.txt
      label: "Output"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/one.py
      label: "The star with two spectra"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/one.txt
      label: "Output"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/base.py
      label: "Gaia orbits of ordinary stars"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/acc.py
      label: "Bent paths"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/rate.py
      label: "Share with orbits"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/rate.txt
      label: "Output"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/rv.py
      label: "Gaia against DESI speed"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/rv.txt
      label: "Output"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/pm.py
      label: "Change of motion DR3 to DR4"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/pm.txt
      label: "Output"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/epoch.py
      label: "Fetches Gaia passes"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/orbit.py
      label: "Orbit fit"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/wob.py
      label: "Orbit search"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/wob.txt
      label: "Output"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/wob2.py
      label: "Close look at one star"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/wob2.txt
      label: "Output"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/heavy.py
      label: "Long orbit of 1483103545054564736"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/heavy.txt
      label: "Output"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/c_na.csv
      label: "Plot: lithium stars"
    - path: findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/c_twin.csv
      label: "Plot: twins"
  data_inputs: "DESI DR1 spectra (SPARCL, NOIRLab) and stellar table (Astro Data Lab); Gaia DR3 and DR4 source tables, orbits and epoch astrometry (ESA)"
evidence:
  - label: "Lithium above 4 errors"
    value: "all 50 unflagged DESI stars, and 1 of 4 flagged ones"
  - label: "Extra sodium, corrected for metals"
    value: "+171 +- 18 mA; 13 of 26 stars clearly high, twins 4%"
  - label: "Barium, strontium, carbon"
    value: "+3 +- 16, +9 +- 16, -4 +- 3 mA: nothing extra"
  - label: "Changed motion, Gaia DR3 to DR4"
    value: "3 of 55 above 7 errors; matched stars 0.87%"
  - label: "Partner of 3776038734433750784"
    value: "0.50 Suns (0.36 to 0.73), if dark"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/lithium-rich-halo-stars/code/lithium-confirmed-three-stars-with-hidden-partners/chart.csv", "x": "x", "y": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Lithium line (mA)"
    y_label: "Extra sodium (mA)"
    series:
      - label: "Twins"
        style: points
        points:
          [[-6, -57], [19.6, 55], [56.6, 116], [-13.4, -32], [23.4, 7], [22.5, -83], [11.3, -37], [10, -113],
           [29.7, -25], [28.5, -2], [-15.8, 32], [20.6, -127], [26.5, -28], [22.8, 65], [7.6, -34], [36.9, 19],
           [33.4, 98], [29.3, 82], [73.1, -29], [23, -144], [27.1, -249], [-19.2, -81], [85.1, 110], [28.4, -136],
           [67.1, -70], [23.5, -35], [27, 40], [94.7, 134], [63.7, -60], [50.1, -12], [59.2, -116], [-46.3, -249],
           [37.3, -64], [32.1, 161], [42, 46], [32.6, -2], [43.7, 10], [55.9, 126], [-12.8, -59], [45, 170],
           [39.5, 71], [40.6, 90], [-14.1, -37], [24.9, 71], [24.3, 36], [-31.9, -2], [-0.6, 15], [-22.5, 81],
           [11, 9], [10.2, -58], [9.5, -3], [10.8, -19], [13.7, -38], [32.4, 79], [-8.3, -33], [26.2, 278],
           [44.7, 52], [-22.1, 139], [-10.3, 19], [34, 117], [38.8, -135], [-17.2, -118], [38.7, 184], [22.6, -51],
           [9.9, 21], [12.9, 117], [-7.1, 7], [42, -91], [57.2, 30], [23.1, -10], [76.8, -20], [58.5, 52],
           [48.5, -57], [27.5, 64], [41.6, -43], [-4.8, -7], [53.1, -40], [-0.3, 15], [12.1, 115], [-17, 82],
           [17.2, -5], [50.9, 70], [8.9, 0], [-47.6, -8], [-7.3, 70], [34.2, -8], [49.9, -15], [21, -74],
           [-12.8, -1], [82.6, -40], [39.8, -83], [33.1, 28], [53.6, 67], [48, 64], [67.2, 134], [67.7, 59],
           [82.2, 145], [70.7, 17], [45.1, 45], [50.1, -62], [21.5, -55], [8.2, -53], [94, -110], [32.8, 129],
           [90.7, 77], [59.9, 18], [6.5, 31], [33.7, -18], [-17.8, 12], [-53, 57], [9.8, -2], [28.9, 12],
           [23.6, 57], [4.4, -163], [55.9, 34], [-6.9, 114], [9.3, 15], [-34.9, 73], [4.7, 47], [-40.7, -86],
           [7.7, 187], [-7.8, -18], [-37.1, -81], [-42.4, 18], [9.2, -10], [-14, 155], [-19.6, 109], [64.4, 47],
           [6.5, -50], [14.1, -9], [3.6, 81], [-31.1, -73], [-19.2, 46], [-28.9, -231], [-7.5, -73], [-60.7, -93],
           [-20.6, -76], [-16.9, -59], [-103.1, 68], [-4, 137], [-23.5, 104], [35, -38], [38.5, -13], [16.1, 61],
           [18.5, -4], [33.8, -37], [82.6, -132], [-49.4, -47], [-9.8, -7], [51.4, -82], [16, 1], [25.1, -19],
           [-14.4, -62], [-56.1, -32], [-11.3, 49], [-12.4, -45], [39.3, -3], [44.6, -126], [36.6, -74], [-17, -52],
           [30.4, 82], [9.2, 69], [-11.1, 81], [37.5, 47], [17, 103], [-16.4, 30], [-10.9, -22], [19.5, -63],
           [36.9, 201], [-44.1, 84], [4.2, 9], [26.2, -61], [20.3, -26], [6.1, 62], [8.7, 37], [-11.2, 53],
           [-30.8, -49], [87.9, 47], [-6.8, -27], [16.6, 175], [19.8, -34], [77.8, -84], [67, -2], [4.9, -63],
           [81.2, -29], [-11.1, 106], [-3.8, -56], [69.7, -108], [26.5, 71], [21.9, -26], [44.2, -59], [18.4, -159],
           [17.3, 33], [56.9, 36], [27.5, -43], [18.3, -31], [67.3, -317], [23, 28], [29.6, 29], [23.6, 23],
           [44.8, -39], [20.7, -41], [38.2, -10], [46.6, -15], [8.9, -170], [47.4, 13], [31.3, 97], [13.5, -56],
           [-7.2, 0], [52.2, -32], [3.7, 30], [36.9, 37], [48.6, 25], [16.3, 106], [13.3, -102], [54.4, -9],
           [11.4, 13], [68.7, 79], [7.2, -33], [33.1, -26], [24, -50], [39.8, -12], [-73.8, 43], [10.2, -2],
           [35.6, 45], [-13.9, 75], [48, -57], [22.5, -29], [22.3, 50], [-25.1, -4], [-6.4, -6], [0.2, -219],
           [-50.8, 93], [-22.7, 47], [34.8, -8], [-32.4, -28], [-189.1, 27], [58, 72], [88.8, -13], [7.8, 37],
           [-3.2, 222], [49.9, 29], [-27.5, -138], [-14, 98], [-29.9, 18], [40.1, -76], [-35.2, 59], [44.7, -74],
           [9.9, 10], [76.7, 43], [-41.1, 198], [-50.2, -13], [7.6, -72], [-38.5, 6], [79.1, -97], [-6.7, 114],
           [-24.9, 10], [-51.6, -52], [-15.4, 24], [18.4, -7], [-7.5, 64], [-15.3, 12], [2.2, -99], [40.1, 69],
           [4.4, -8], [58.6, -52], [40.9, 19], [-111.4, 152], [-7, 42], [57.5, 168], [7.6, 22], [-14.3, -81],
           [-0.5, -16], [103.2, 26], [62.6, 80], [20.7, -65], [81.4, 30], [-22.4, 33], [107, 138], [0.5, -82],
           [35.5, 183], [17.2, -106], [54.2, 23], [25.2, -95], [58.8, 53], [21.2, 1], [48.1, 123], [35, 11],
           [18.9, -55], [40.1, -41], [-5.5, -23], [73.3, 19], [51.5, 30], [12.8, 2], [87.9, 40], [61.7, -63],
           [54.7, -76], [52.4, -27], [60.6, -16], [-12, -99], [-22.2, 75], [49.8, -14], [70.7, -65], [4.6, 21],
           [29.4, 162], [6.9, -37], [12, -69], [52.7, 31], [-4.2, -228], [48.2, 38], [-7.4, -6], [9.4, 10],
           [20.6, -34], [-16.6, 39], [44.9, 62], [-3.6, 29], [35.6, -2], [30.3, -13], [-1.1, -56], [9.2, -68],
           [11.8, 29], [38, 84], [38, 17], [2, 58], [4.4, 18], [14.1, -101], [29.9, -51], [-34.5, 112],
           [10.6, -45], [29.9, -38], [29.7, -55], [-4.4, 50], [14.8, -37], [-2.8, 110], [6.7, -28], [-75.8, -20],
           [78.2, -98], [0.5, -103], [44.2, -12], [-38.2, -11], [12.1, -58], [26.2, -86], [34.3, -239], [34.3, -24],
           [22.3, -164], [24.6, -216], [20, -71], [107.6, -98], [-3.1, 145], [-19.2, 19], [29.2, 42], [51.5, -7],
           [18.9, 191], [20.2, -10], [13, 25], [-8.7, 12], [-4.4, -56], [50.8, -58], [12.7, 133], [64.7, 4],
           [1.3, -13], [48, 74], [64.8, -114], [38.8, -34], [-28.3, 153], [82.5, -16], [37.7, 41], [-45.4, -6],
           [-28.1, -39], [17.5, 73], [40.5, -107], [18.6, 14], [12.2, 25], [-1.4, 48], [25.7, -117], [49.3, -35],
           [61.3, 15], [71.6, 0], [6.8, 7], [35.6, 61], [17.5, 0], [21.4, -12], [93.5, 56], [20.4, 23],
           [52.9, 61], [11.1, 123], [49.9, 67], [32.4, -9], [32.5, -18], [47.7, -77], [54.9, 22], [28.7, 55],
           [43.4, 26], [37.5, 126], [37.6, -135], [-32.7, -107], [107.6, -37], [11.9, -141], [67.2, -51], [-34.2, -30],
           [32.9, 73], [66.3, -21], [47.4, -58], [44.3, -12], [2.5, -59], [-7.7, 58], [19.9, -77], [4.5, -180],
           [-8.7, 80], [26.3, 506], [45.6, 21], [32.4, 12], [45.8, 102], [66.9, -156], [-1.2, -24], [9.7, 57],
           [9.3, 86], [78.5, -63], [15.4, 105], [51.5, -139], [-12.4, -52], [15.3, -81], [65.3, 108], [64.9, 25],
           [27.2, 75], [39.9, -36], [76.2, -59], [67.7, 17], [36.9, -33], [68.9, 46], [30.3, -94], [20.1, 14],
           [53.7, 0], [73.7, 48], [91.2, 47], [4.8, 212], [54, -124], [30.1, -33], [37.1, -56], [66.1, -119],
           [10.1, -207]]
      - label: "Lithium-rich stars"
        style: points
        points:
          [[185.7, 305], [300.6, 474], [161, -137], [139.6, 285], [179.3, 266], [238.7, 283], [418.6, 8], [186.5, -87],
           [278.1, 129], [232.8, -5], [249.2, 239], [165, -74], [175.9, 213], [174.6, 127], [340.8, 45], [171.9, 243],
           [237.9, 378], [151.7, -3], [130.3, 181], [165.5, 258], [303.5, 171], [255.6, -52], [245.1, 300], [203.5, -100],
           [173.1, 48], [323.7, 87]]
---

## Findings

**The lithium is real in all 50 unflagged DESI stars. The extra sodium is real as a group effect, but it is strong in only about half of the stars. We also find something new: three of the stars move on the sky as if a hidden partner pulls them. Two of these are in no Gaia list of orbits. That fits the nova idea, but it does not prove it.**

| | Entry | This check |
|---|---|---|
| Lithium above 4 times its error | 50 DESI stars | the same 50, plus 1 of the 4 flagged stars |
| Lithium strength | as listed | 1.10 times as strong (our method differs) |
| Stars with more sodium than their twins | 21 of 23 | 22 of 26 |
| Typical extra sodium | 115 and 124 mÅ | 118 ± 18 mÅ |
| The same, after correcting for iron and calcium | not done | 171 ± 18 mÅ |
| Stars with clearly more sodium (over 150 mÅ) | not given | 13 of 26 (4% of the twins) |
| Hidden partners | not tested | 3 stars |

We took the DESI spectra again, with our own line fits and our own 20 twins for each star. We could not test the one SDSS star.

### Lithium

Each of the 50 stars has more lithium than the middle of its twins. At 16 places without a line, we see nothing stronger than 4.0 errors. Of the four stars the entry flags as unclear, one passes (5.1 errors). The others reach 3.2, 3.7 and 4.0. The entry was right to set them aside.

### Sodium

The twins are not perfect. The lithium stars have weaker calcium (−100 ± 27 mÅ) and iron lines (−57 ± 21 mÅ). So they hold a little less metal than their twins, and should have less sodium. We learned from 441 twins how sodium follows calcium, iron, magnesium and temperature. We also fitted the gas between the stars at the same time.

| Stars | Extra sodium (mÅ) | Chance |
|---|---|---|
| All 25 used | +171 ± 18 | below 1 in 20,000 |
| First group of the entry | +218 ± 23 | below 1 in 20,000 |
| All others | +89 ± 23 | 0.0005 |

The entry feared that part of the extra sodium in its repeat group is an offset. Our 16 empty places show +5 mÅ in the middle, so an offset explains little.

One of the 26 stars has odd line strengths, so we left it out of the table.

But the stars differ. 13 of 26 lie above +150 mÅ, and 11 lie between −150 and +90. Three of the five sharpest spectra show no extra sodium: 1915581153757684864, 1216175519498079872 and 1603944339712952960. More lithium does not go with more sodium (rank correlation 0.05). So there may be two kinds of stars here.

### No sign of an old giant partner

A dying giant could also feed a star. It would bring barium, strontium and carbon. We see none of these in the group: barium +3 ± 16 mÅ, strontium +9 ± 16 mÅ, carbon −4 ± 3 mÅ. For scale, 10 times more metal makes the barium lines 211 mÅ stronger.

### Three stars with a hidden partner

A partner makes a star swing. Its motion on the sky then differs between Gaia DR3 and DR4, and its path in the single Gaia passes is not straight.

| Star (Gaia DR3) | Change of motion, in errors | Gain with an orbit | Lithium (mÅ) | Sodium |
|---|---|---|---|---|
| 1483103545054564736 | 16.4 | 119 | 179 | +266 mÅ |
| 1479793461002858368 | 8.0 | 49 | 234 | 612 mÅ, twins 187 (entry) |
| 3776038734433750784 | 7.3 | 95 | 304 | +171 mÅ |

- **3776038734433750784** has an orbit in Gaia DR4: 1851 ± 472 days. Our own search, without that value, gives 1735 days. A dark partner would weigh 0.50 Suns (0.36 to 0.73). That is the mass of a white dwarf, but also of a small normal star.
- **1483103545054564736** has no orbit in Gaia's tables. The period is at least about 1600 days and the partner's mass is open. It could be above 1 Sun, but the orbit is not closed yet.
- **1479793461002858368** has no orbit in Gaia's tables. We see a bend, not a full orbit.

All three seem to have extra sodium.

## Controls

- **Ordinary stars, motion.** Of 11,842 other DESI stars, 0.76% change by more than 7 errors. Of stars with the same brightness and distance, 0.87% do. We have 3 of 55. Luck gives that in 1.1% of cases.
- **Invented single stars.** With the same passes, 120 of them gain at most 37 in the search for an orbit.
- **Planted sodium.** 100 mÅ put into the spectra comes back as 91.
- **Empty places.** The 16 places without a line scatter as expected (0.9 errors).

## Tests that did not settle anything

- **Are partners more common here?** The 1.1% depends on where we cut, and we chose the cut after seeing the stars. At 5 errors it is 5%, at 8 errors 27%. This is a hint only. Gaia's own list has 1 orbit in 55 stars, and luck gives that in 34% of cases.
- **Short wobbles.** 1216175519498079872 also gains 70 with an orbit, but at 95, 47, 32 and 24 days. Gaia's image quality for this star changes with scan direction. That points to a close double or a measuring effect. 1603944339712952960 gains 75, and we did not study it further.
- **A speed change.** Gaia and DESI differ by 46 km/s (4.4 errors) for 1124284350600568832. But 5% of similar stars differ that much.
- **Aluminium.** Our fit next to the strong calcium line does not work, so we do not use it.

## Limits

- The lithium and sodium come from the same DESI spectra as the entry. The Gaia part is independent.
- The sodium of a single star is only good to about 75 mÅ.
- We made the orbit search for 47 of the lithium stars, because the downloads were slow. The motion test covers all 55.
- At first we used a poorer spectrum for some stars that DESI observed twice. One clear star then failed. With the sharpest spectrum it passes at 6.3 errors.

## Next steps

- Speeds from a large telescope, a few times over two years, for the three stars. The first two move by several km/s if the partner is a white dwarf or heavier.
- Ultraviolet images could show a young, hot white dwarf beside them.
- Sharp spectra of stars with and without extra sodium would tell if there are two kinds.
