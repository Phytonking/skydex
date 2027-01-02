---
parent: tess-four-eclipsing-binaries-gaia-dr4
id: all-sectors-and-gaia-speeds
title: "Four TESS eclipsing binaries: a new mass, better clocks and one weak link"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "All four are real eclipsing pairs. Gaia speeds give TIC 453098720 a companion of 0.45 suns, and its spots circle the orbit in 405 days. Two periods are corrected. But the single eclipse of TIC 272384235 is a weak test of Gaia's orbit: 28% of random times would pass."
reproduce:
  command: cd findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/getall.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/run.sh
      label: "Runs every test"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/stars.txt
      label: "The four stars"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/sunclock.py
      label: "Barycentric clock"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/lc.py
      label: "Brightness from TESS images"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/times.py
      label: "Eclipse times of the two long orbits"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/times.txt
      label: "Output"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/spot.py
      label: "Eclipse times of the spotted star"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/spot.txt
      label: "Output"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/small.py
      label: "Search for second eclipses"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/small.txt
      label: "Output"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/checks.py
      label: "Eclipse shapes and the hint"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/checks.txt
      label: "Output"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/speeds.py
      label: "Orbits from Gaia speeds"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/speeds.txt
      label: "Output"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/beat.py
      label: "Drift of the spots"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/beat.txt
      label: "Output"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/size.py
      label: "Rough sizes and chart"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/size.txt
      label: "Output"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/rv.py
      label: "Orbit tools"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/chance.py
      label: "How special is the single eclipse"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/chance.txt
      label: "Output"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/behind.py
      label: "Companion in front or behind"
    - path: findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/behind.txt
      label: "Output"
  data_inputs: "TESS full-frame cutouts of all sectors, 1 to 104 (MAST); Gaia DR4 epoch radial velocities and epoch photometry (ESA)"
evidence:
  - label: "TIC 453098720, companion for a main star of 1 sun"
    value: "0.45 suns (0.43 to 0.47), swing 50.0 +- 2.0 km/s"
  - label: "TIC 453098720, drift of the spots"
    value: "once in about 405 days, about six times since 2018"
  - label: "TIC 272470779, period"
    value: "65.822433 +- 0.000011 d from 9 eclipses"
  - label: "TIC 409883914, period"
    value: "22.692773 +- 0.000014 d from 11 eclipses"
  - label: "Companions from speeds on the TESS clocks"
    value: "0.47 and 0.27 suns; finding 0.51 and 0.256"
  - label: "TIC 272384235, random eclipse times that fit as well"
    value: "18 of 64 places"
  - label: "TIC 272384235, period if the orbit is right"
    value: "31.917 +- 0.007 d; Gaia 31.960 +- 0.023"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tess-four-eclipsing-binaries-gaia-dr4/code/all-sectors-and-gaia-speeds/chart.csv", "x": "x", "y": ["s2"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Share of the 3.38-day orbit after the main eclipse, TIC 453098720"
    y_label: "Speed of the main star (km/s)"
    series:
      - label: "Gaia single readings"
        style: points
        points:
          [[0.0269, 25.6], [0.1076, 7.9], [0.1206, 23.6], [0.1797, 0.5], [0.2356, 6.6], [0.2575, -2.9], [0.2736, -3.1], [0.2904, 0],
           [0.3224, 3.1], [0.3648, 8.3], [0.3867, 2.9], [0.4239, 8.9], [0.4274, 26.5], [0.4437, 32.4], [0.4493, 36.1], [0.4767, 35.2],
           [0.516, 44.1], [0.5328, 67.8], [0.5547, 66.9], [0.5848, 71.5], [0.6067, 85.9], [0.6966, 89.2], [0.7173, 81.7], [0.7185, 94.6],
           [0.7404, 84.8], [0.7508, 99.1], [0.7699, 95.9], [0.7868, 101.5], [0.8072, 101.4], [0.8099, 78.7], [0.8278, 90.1], [0.828, 99],
           [0.8599, 93.1], [0.9169, 59.3], [0.9556, 48.5], [0.9614, 78.6]]
      - label: "Round orbit on the TESS clock"
        style: line
        points:
          [[0, 45.6], [0.03, 36.23], [0.05, 30.15], [0.07, 24.31], [0.08, 21.51], [0.09, 18.81], [0.1, 16.21], [0.11, 13.73],
           [0.12, 11.37], [0.13, 9.15], [0.14, 7.07], [0.15, 5.15], [0.16, 3.38], [0.17, 1.78], [0.18, 0.36], [0.19, -0.89],
           [0.2, -1.95], [0.21, -2.83], [0.22, -3.51], [0.23, -4.01], [0.24, -4.3], [0.25, -4.4], [0.26, -4.3], [0.27, -4.01],
           [0.28, -3.51], [0.29, -2.83], [0.3, -1.95], [0.31, -0.89], [0.32, 0.36], [0.33, 1.78], [0.34, 3.38], [0.35, 5.15],
           [0.36, 7.07], [0.37, 9.15], [0.38, 11.37], [0.39, 13.73], [0.4, 16.21], [0.42, 21.51], [0.43, 24.31], [0.44, 27.19],
           [0.46, 33.17], [0.48, 39.33], [0.53, 54.97], [0.55, 61.05], [0.56, 64.01], [0.58, 69.69], [0.59, 72.39], [0.6, 74.99],
           [0.61, 77.47], [0.62, 79.83], [0.63, 82.05], [0.64, 84.13], [0.65, 86.05], [0.66, 87.82], [0.67, 89.42], [0.68, 90.84],
           [0.69, 92.09], [0.7, 93.15], [0.71, 94.03], [0.72, 94.71], [0.73, 95.21], [0.74, 95.5], [0.75, 95.6], [0.76, 95.5],
           [0.77, 95.21], [0.78, 94.71], [0.79, 94.03], [0.8, 93.15], [0.81, 92.09], [0.82, 90.84], [0.83, 89.42], [0.84, 87.82],
           [0.85, 86.05], [0.86, 84.13], [0.87, 82.05], [0.88, 79.83], [0.89, 77.47], [0.9, 74.99], [0.91, 72.39], [0.93, 66.89],
           [0.95, 61.05], [0.97, 54.97], [1, 45.6]]
---

## Findings

**All four stars are real eclipsing pairs. We used every TESS sector since 2018 and Gaia's single speed readings. This gives one new mass, much better clocks and an answer to an open question. One link is weaker than the finding says: the single eclipse of TIC 272384235 does not really test Gaia's orbit.**

| Star | Eclipses in the finding | Used here | Result |
|---|---|---|---|
| TIC 453098720 | 40, no mass | 276 in 42 sectors | companion of 0.45 suns, round orbit |
| TIC 272470779 | 2 | 9, from 2019 to 2026 | confirmed, clock corrected |
| TIC 409883914 | 2 | 11, from 2019 to 2026 | confirmed, clock corrected |
| TIC 272384235 | 1 | 1 (no other sector exists) | Gaia orbit allowed, not confirmed |

**1. TIC 453098720: the companion has 0.45 suns.** Gaia DR4 lists no orbit for this star. But its 37 single speed readings swing in step with the eclipses, by 50.0 ± 2.0 km/s to each side (chart). If the main star weighs 1 sun, the companion weighs 0.45 (0.43 to 0.47). For 0.9 or 1.1 suns it is 0.43 or 0.48.

The second eclipse has a flat bottom. So the companion disappears completely behind the main star. From the lengths of both eclipses we get rough sizes of 1.2 and 0.42 suns. That fits a red dwarf of this mass.

**2. Its orbit is round.** The finding puts the second eclipse at 0.492 of a turn. We find the middle at 0.500, from about 260 events in all sectors. Spots can shift a few events.

**3. Its spots do complete full cycles.** The finding saw half a cycle and asked for more sectors. We followed the brightest side of the star in 84 half sectors. It drifts backwards round the orbit once in about 405 days, and has done so about six times since 2018. Shuffled data never matched this (0 of 300). The finding's 487 days came from a short stretch. The spots then turn in about 3.352 days, and the pair in 3.37981.

**4. Better clocks for the two long orbits.**

| | TIC 272470779 | TIC 409883914 |
|---|---|---|
| Period (days) | 65.822433 ± 0.000011 | 22.692773 ± 0.000014 |
| Period in the finding | 65.8255 | 22.6948 |
| A main eclipse (BTJD) | 3847.1144 ± 0.0002 | 3860.7006 ± 0.0005 |

- For TIC 272470779 the finding's time for the eclipse in sector 93 (3847.1216) is 10 minutes late. That also made its period too long. All nine eclipses fit our clock within 3 minutes.
- The period of 22.6816 days on ExoFOP for the planet candidate around TIC 409883914 is wrong too.

**5. Gaia's speeds agree with both.** We fixed the clock from TESS and fitted only the speeds.

| | TIC 272470779 | TIC 409883914 |
|---|---|---|
| Swing of the main star | 23.5 ± 2.8 km/s | 17.0 ± 0.8 km/s |
| Ovalness | 0.49 (0.39 to 0.60) | 0.05 (0.03 to 0.09) |
| Companion, this check | 0.47 suns (0.41 to 0.52) | 0.27 suns (0.26 to 0.29) |
| Companion, finding | 0.51 ± 0.07 | 0.256 ± 0.018 |

For TIC 272470779 this is a separate test, because Gaia's listed orbit uses only positions.

## The weak link: TIC 272384235

The finding says Gaia's orbit explains this 10.6-hour eclipse. Its own table shows a miss of 4.9 days (2.4 sigma), which the text leaves out. We fitted the speeds and the eclipse together. One orbit can do both, with a period of 31.917 ± 0.007 days instead of 31.960. The misfit rises from 21.1 to 24.8.

But this says little. We moved the eclipse to 64 places through one turn. At 18 of them the fit was as good. **So a random eclipse would pass this test in about 28% of cases.** A companion that passes behind the star is less likely, but not excluded (misfit 30.2). A second eclipse is needed.

Gaia's brightness readings help a little. They show the star at full light at times when some periods predict an eclipse. That leaves 31.911 to 31.9145 and 31.921 to 31.9295 days. If the period is right, the next eclipses come near 17 April 2027 (15 UT to 18 April 01 UT) and 19 May 2027 (13 UT to 20 May 00 UT).

## Controls

- **Wrong clocks.** We moved the eclipse through the turn and fitted the speeds again. The misfit rises from 32 to as much as 459 for TIC 453098720, from 35 to 143 for TIC 272470779, and from 64 to 305 for TIC 409883914. All three are best at or next to the true clock.
- **Empty places.** The same search for weak second eclipses ran at every other place in the orbit. That gives the usual scatter, 0.03 to 0.05%.

## Tests that did not settle anything

- **Second eclipse of TIC 409883914.** There is a hint of 0.17% at 0.460 of a turn. Eight of nine events show it. But the speeds expect 0.489 (0.473 to 0.506), and other places reach 0.11% by chance. We do not claim it.
- **Second eclipse of TIC 272470779.** We found none deeper than about 0.1%. With this oval orbit the second passage can miss the star.
- **A third star near TIC 453098720.** Its times wander by 1 to 2 minutes. The spots can do that.

## Limits

- We left out one speed reading per star that was more than 5 errors off. Gaia does not mark them as bad. The rest still scatter more than Gaia's errors say, by 3 to 6.5 km/s. We added this to the errors.
- The weights of the main stars are assumed: 0.89 and 1.05 suns from the finding, and 1 sun for TIC 453098720.
- Our apertures take in light from neighbours. For TIC 453098720 we measure a depth of 10% where the finding has 13.3%. A star almost as bright lies 42 arcseconds away. For the sizes we used the 13.3%.
- One eclipse of TIC 409883914 (sector 102) came 11 minutes early. It lies at a gap in the data.
- One web search for the four TIC numbers found no earlier report.
