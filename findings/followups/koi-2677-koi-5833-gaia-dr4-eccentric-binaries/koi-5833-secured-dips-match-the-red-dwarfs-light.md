---
parent: koi-2677-koi-5833-gaia-dr4-eccentric-binaries
id: koi-5833-secured-dips-match-the-red-dwarfs-light
title: "KOI-2677 and KOI-5833: both dips are a red dwarf going behind its star, and KOI-5833 is now secure too"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Both hold. For KOI-5833, 44 Gaia speeds, LAMOST spectra and the dip shape all put the star in front of its red dwarf. In both systems the dip is as deep as the red dwarf is bright. Expected infrared dips: 1.6% and 0.8%."
reproduce:
  command: cd findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/chart.csv
      label: The numbers in the chart
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/run.sh
      label: "Runs every test"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/tap.py
      label: "Gaia archive query"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/orbit.py
      label: "Cleans the Gaia positions"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/sign.py
      label: "Orbit from positions, direction from speeds"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/sign.txt
      label: "Output"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/joint.py
      label: "Orbits, masses and speeds at the dips"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/joint.txt
      label: "Output"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/bins.py
      label: "Star in front or red dwarf in front; shuffles; chart data"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/bins.txt
      label: "Output"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/plate.py
      label: "LAMOST speeds against the other stars"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/plate.txt
      label: "Output"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/lc.py
      label: "Kepler dips"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/lc.txt
      label: "Output"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/shape.py
      label: "Shape of the dips, both cases"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/shape.txt
      label: "Output"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/plant.py
      label: "Planted dips"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/plant.txt
      label: "Output"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/budget.py
      label: "Light of the red dwarfs"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/budget.txt
      label: "Output"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/other.py
      label: "Other meeting point and next dips"
    - path: findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/other.txt
      label: "Output"
  data_inputs: "Gaia DR4 single positions and speeds (ESA); Kepler light curves Q0-Q17 (MAST); LAMOST DR10 table (VizieR V/164); APOGEE DR17 speeds attached to the entry; Pickles spectra (STScI)"
evidence:
  - label: "KOI-5833, 44 Gaia speeds"
    value: "chi-squared 54 with the star in front, 120 with the red dwarf in front"
  - label: "KOI-5833, LAMOST speed change Sept 2014 to May 2015"
    value: "+5.5 +- 2.5 km/s; expected +5.5 (star in front) or -5.5"
  - label: "KOI-5833, shape of the dips"
    value: "chi-squared 85 with the star in front, 111 with a body in front, which would be too small for a star"
  - label: "Light of the red dwarf against the dip"
    value: "KOI-2677 0.18% and 0.17%; KOI-5833 0.06% and 0.07%"
  - label: "Expected infrared (Ks) dips"
    value: "KOI-2677 1.6% (1.4 to 1.8); KOI-5833 0.8% (0.7 to 0.9)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/koi-2677-koi-5833-gaia-dr4-eccentric-binaries/code/koi-5833-secured-dips-match-the-red-dwarfs-light/chart.csv", "x": "x", "y": ["s3"], "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Turn of the 440-day orbit, dip at 0"
    y_label: "Speed of the star (km/s)"
    series:
      - label: "Gaia speeds of KOI-5833, averages"
        style: points
        points:
          [[0.0735, 3.338], [0.1801, 2.066], [0.3367, 5.006], [0.4229, -1.472], [0.561, 4.608], [0.667, -2.842], [0.7926, -4.623], [0.9497, -3.461]]
      - label: "Expected: star in front at the dip"
        style: line
        points:
          [[0, -1.529], [0.0125, -0.818], [0.025, -0.162], [0.0375, 0.436], [0.05, 0.973], [0.0625, 1.451], [0.075, 1.873], [0.0875, 2.244],
           [0.1, 2.568], [0.1125, 2.848], [0.125, 3.089], [0.1375, 3.295], [0.15, 3.469], [0.1625, 3.614], [0.175, 3.734], [0.1875, 3.83],
           [0.2, 3.906], [0.2125, 3.962], [0.225, 4.001], [0.2375, 4.023], [0.25, 4.031], [0.2625, 4.026], [0.275, 4.008], [0.2875, 3.978],
           [0.3, 3.937], [0.325, 3.824], [0.3375, 3.753], [0.3625, 3.585], [0.375, 3.488], [0.4, 3.27], [0.425, 3.019], [0.45, 2.737],
           [0.475, 2.422], [0.4875, 2.252], [0.5125, 1.886], [0.525, 1.69], [0.55, 1.269], [0.5625, 1.044], [0.5875, 0.562], [0.6, 0.304],
           [0.6125, 0.035], [0.625, -0.247], [0.6375, -0.541], [0.65, -0.849], [0.6625, -1.17], [0.675, -1.505], [0.6875, -1.855], [0.7, -2.219],
           [0.7125, -2.598], [0.725, -2.99], [0.7375, -3.395], [0.75, -3.812], [0.7875, -5.094], [0.8, -5.514], [0.8125, -5.916], [0.825, -6.286],
           [0.8375, -6.608], [0.85, -6.864], [0.8625, -7.031], [0.875, -7.088], [0.8875, -7.017], [0.9, -6.803], [0.9125, -6.444], [0.925, -5.946],
           [0.9375, -5.328], [0.95, -4.621], [0.9625, -3.856], [0.9875, -2.284], [1, -1.529]]
      - label: "Expected: red dwarf in front"
        style: line
        points:
          [[0, 1.529], [0.0125, 0.818], [0.025, 0.162], [0.0375, -0.436], [0.05, -0.973], [0.0625, -1.451], [0.075, -1.873], [0.0875, -2.244],
           [0.1, -2.568], [0.1125, -2.848], [0.125, -3.089], [0.1375, -3.295], [0.15, -3.469], [0.1625, -3.614], [0.175, -3.734], [0.1875, -3.83],
           [0.2, -3.906], [0.2125, -3.962], [0.225, -4.001], [0.2375, -4.023], [0.25, -4.031], [0.2625, -4.026], [0.275, -4.008], [0.2875, -3.978],
           [0.3, -3.937], [0.325, -3.824], [0.3375, -3.753], [0.3625, -3.585], [0.375, -3.488], [0.4, -3.27], [0.425, -3.019], [0.45, -2.737],
           [0.475, -2.422], [0.4875, -2.252], [0.5125, -1.886], [0.525, -1.69], [0.55, -1.269], [0.5625, -1.044], [0.5875, -0.562], [0.6, -0.304],
           [0.6125, -0.035], [0.625, 0.247], [0.6375, 0.541], [0.65, 0.849], [0.6625, 1.17], [0.675, 1.505], [0.6875, 1.855], [0.7, 2.219],
           [0.7125, 2.598], [0.725, 2.99], [0.7375, 3.395], [0.75, 3.812], [0.7875, 5.094], [0.8, 5.514], [0.8125, 5.916], [0.825, 6.286],
           [0.8375, 6.608], [0.85, 6.864], [0.8625, 7.031], [0.875, 7.088], [0.8875, 7.017], [0.9, 6.803], [0.9125, 6.444], [0.925, 5.946],
           [0.9375, 5.328], [0.95, 4.621], [0.9625, 3.856], [0.9875, 2.284], [1, 1.529]]
---

## Findings

**Both claims hold. In both systems the star passes in front of a red dwarf, and the dip is the red dwarf's light going out. KOI-5833, which the entry calls a candidate, now looks secure too.**

| KOI-5833: who is in front at the dips? | Star in front | Red dwarf in front |
|---|---|---|
| 44 single Gaia speeds, chi-squared | **54** | 120 |
| LAMOST, speed change from Sept 2014 to May 2015: seen +5.5 ± 2.5 km/s | **+5.5 expected** | −5.5 expected |
| Shape of the Kepler dips, chi-squared for 96 points | **85** | 111 |

| | KOI-2677 | KOI-5833 |
|---|---|---|
| Red dwarf's mass, entry | 0.35 (0.33 to 0.38) Suns | 0.22 (0.21 to 0.24) Suns |
| Red dwarf's mass, this check | 0.36 (0.34 to 0.38) | 0.22 (0.21 to 0.24) |
| Light such a red dwarf gives in Kepler's band | 0.18% (0.15 to 0.22) | 0.06% (0.05 to 0.08) |
| Light that goes out at the dip | **0.17%** | **0.07%** |
| Dip expected in infrared (Ks), entry | 0.7 to 2.0% | 0.5 to 1.4% |
| Dip expected in infrared (Ks), this check | **1.6% (1.4 to 1.8)** | **0.8% (0.7 to 0.9)** |

Ranges are at 1 sigma.

### The speeds of KOI-5833

Gaia's positions give the size of the orbit but not which half is nearer to us. Speeds do. We took the orbit from Gaia's positions, fixed the period and the dip time from Kepler, and then asked Gaia's single speeds for the direction. They give a swing of 4.6 ± 1.2 km/s with the star in front. The positions ask for 5.6 ± 0.3.

LAMOST has spectra from three nights that the entry did not use. Two of the nights, 18 September 2014 and 30 May 2015, used the same fibre for this star. We compared it with the other stars that kept their fibre on both nights. That removes most of the error of the instrument. The two exposures of 30 May 2015 give a rise of 6.5 and 4.9 km/s. Other stars scatter by about 2.5 km/s. The two values share the same first night, so they count as one test. The third night, 20 May 2015, used another fibre and is also higher, by 2 to 4 km/s.

### The light of the red dwarf

Nothing in this test is fitted to the dips. The orbit gives the mass of the red dwarf. The mass gives its infrared brightness, and real spectra of red dwarfs carry that over to Kepler's band. The result matches the depth of the dips in both systems. So the dips are as deep as they should be if nearly the whole red dwarf goes behind the star. For this reason the infrared forecast can be much narrower than in the entry.

The shape says the same. For KOI-5833 the best body in front would have a radius of only 0.05 Suns, far too small for a star of 0.22 Suns. With the star in front and the size left free, the fit gives a hidden body with a radius of 0.19 Suns for KOI-5833 and 0.31 to 0.32 for KOI-2677. Red dwarfs of these masses should have about 0.24 and 0.36. With those sizes the fits are worse by only 1 to 2 in chi-squared.

## Controls

- **Shuffled speeds.** With the speeds of KOI-5833 dealt out at random to the dates, 4 of 5,000 shuffles look as good. For KOI-2677 it is 110 of 5,000, so there the 21 APOGEE speeds decide, not Gaia's.
- **APOGEE, KOI-2677.** Star in front: chi-squared 146 for all data. Red dwarf in front: 19,823.
- **Planted dips.** We put dips of our own into quiet parts of the real Kepler light, 20 sets of each kind. When a red dwarf in front only cuts the edge of the star, both explanations fit about equally well: the difference was 12 at most. The same holds for a small body in front of KOI-5833 (10 at most; 33 for KOI-2677). The real dips differ by 26 for KOI-5833 and by 149 for KOI-2677, in favour of the star in front. So the test can speak for the star in front, but it could not have proved the opposite.
- **Other meeting.** At the other side of the orbit the red dwarf should cross in front of the star, or miss it. For KOI-2677 it misses, and Kepler sees nothing there. For KOI-5833 our geometry gives a 39% chance that it touches the edge. Kepler covered two of these times and no dip deeper than 0.03% is there.
- **Neighbours.** Gaia DR4 lists no other star within 6 arcseconds of either one. The entry measured offsets of 1.3 to 1.8 arcseconds in the dips of KOI-5833, at 2 to 3 sigma. No Gaia star is there to cause them.

## Limits

- The shape is the weakest of the three tests for KOI-5833. It has only three dips. Our first version gave a chi-squared of 191 for the red dwarf in front, but most of that came from penalties on the sizes and not from the light. Our control showed this, and we now leave the size free.
- For KOI-2677 even the better case leaves a chi-squared of 147 for 96 points, against 296 for the other case. Its light has more noise than we assumed.
- The mass of each main star (1.15 and 1.07 Suns, ± 0.09) is from Gaia's table, not measured by us. We also assumed their sizes, 1.8 and 1.6 Suns, from brightness and colour.
- Red dwarfs of the same mass differ in brightness, most of all in visible light. We allowed for about 20 to 25% in total.
- We did not check the Keck, McDonald and TRES speeds that the entry uses.
- TESS did not watch KOI-5833 at any dip time so far. For KOI-2677 only sector 54 did, and the entry already shows it is too noisy.

## Next steps

- The entry lists 9 October 2027 as the next event of KOI-2677. There is an earlier one on **13 February 2027, 17:24 UTC**, low in the morning sky. The October one is centred on 12:18 UTC, ± 0.5 hours, which is evening in East Asia.
- KOI-5833 dips on **1 March 2027, 06:01 UTC**, ± 1.5 hours, and on 14 May 2028. A 0.8% dip in Ks that lasts 12 hours would settle it directly.
- KOI-5833 can move from candidate to secure, next to KOI-2677.
