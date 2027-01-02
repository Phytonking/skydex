---
parent: mnic-v69-eclipses-come-and-go
id: tipping-orbit-and-both-stars-weighed
title: "MNIC V69: the orbit is tipping, and Gaia spectra weigh both stars"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "Tilt fits the fading in TESS far better than extra light, and predicts the ASAS-SN depths of 2016-2018. Gaia spectra show both stars: about 2.4 and 2.05 suns. If the eclipse wobble lasts 189 days, it is not light travel time; at 94 days the spectra cannot tell."
reproduce:
  command: cd findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/chart.csv
      label: The numbers in the chart
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/run.sh
      label: "Runs every test"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/tap.py
      label: "Gaia archive query"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/sunclock.py
      label: "TESS clock"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/psf.py
      label: "Light of the star alone, all field stars fitted"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/psf.txt
      label: "Output"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/lc.py
      label: "Light curves and trends"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/lc.txt
      label: "Output"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/tilt.py
      label: "Tilt against extra light"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/tilt.txt
      label: "Output"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/sims.py
      label: "Made-up eclipses"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/sims.txt
      label: "Output"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/seasons.py
      label: "Prediction for ASAS-SN and WISE; swings over a century"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/seasons.txt
      label: "Output"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/lines.py
      label: "Chart data, other star models"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/lines.txt
      label: "Output"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/two.py
      label: "Loads the Gaia spectra; first try with two free spectra"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/twin.py
      label: "Both stars in the Gaia spectra"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/twin.txt
      label: "Output"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/robust.py
      label: "Errors of the masses"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/robust.txt
      label: "Output"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/outer.py
      label: "Shift of the pair date by date, blind period search"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/outer.txt
      label: "Output"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/jit.py
      label: "Extra scatter of the spectra"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/jit.txt
      label: "Output"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/wob.py
      label: "Wobble of the eclipse times"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/wob.txt
      label: "Output"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/share.py
      label: "Is the wobble light travel time?"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/share.txt
      label: "Output"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/theory.py
      label: "Masses and rough third-star numbers"
    - path: findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/theory.txt
      label: "Output"
  data_inputs: "TESS full-frame cutouts, sectors 16, 17, 56, 57, 76, 77, 83 and 84 (MAST); Gaia DR4 single spectra and field stars (ESA); depths and eclipse times from the tables of the entry"
evidence:
  - label: "Tilt against extra light (TESS)"
    value: "tilt fits better by 2,985 in chi-squared (by 490 in the gentler test)"
  - label: "Rate of the tilt"
    value: "-0.43 degrees a year; 86.1 degrees in late 2019, 84.0 in late 2024"
  - label: "Main eclipse 2016, 2017, 2018"
    value: "40.6, 39.4, 36.5% predicted from TESS alone; ASAS-SN 39.8, 39.2, 35.6%"
  - label: "Masses"
    value: "2.4 +- 0.3 and 2.05 +- 0.25 suns, from 34 Gaia spectra"
  - label: "189-day wobble as light travel time"
    value: "excluded: 0 of 40 made-up sets look like the real spectra"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/mnic-v69-eclipses-come-and-go/code/tipping-orbit-and-both-stars-weighed/chart.csv", "x": "x", "y": ["s1", "s2", "s3"], "line": ["s4"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Light lost in the main eclipse (%)"
    series:
      - label: "ASAS-SN"
        style: points
        points:
          [[2016.82, 39.8], [2017.4, 39.2], [2018.72, 35.6], [2019.56, 33.5], [2020.69, 31.1], [2021.62, 30.7], [2022.73, 28.2], [2023.67, 25.2],
           [2024.75, 25], [2025.9, 20.4], [2026.52, 20.8]]
      - label: "WISE"
        style: points
        points:
          [[2010.52, 42.8], [2015.51, 36.5], [2018.74, 35.6], [2020.8, 28.8], [2023.49, 27.9]]
      - label: "Photographic plates"
        style: points
        points:
          [[1929.1, 47.7], [1937, 23.3], [1945.5, 9.8], [1961.1, 7.3], [1982.2, 11.3]]
      - label: "Predicted by the tilt from TESS alone"
        style: line
        points:
          [[1976, 0], [1979, 0], [1980, 0.07], [1981, 0.49], [1982, 1.15], [1983, 1.98], [1984, 3], [1985, 4.1],
           [1986, 5.29], [1987, 6.65], [1988, 8.13], [1989, 9.68], [1990, 11.31], [1991, 13.01], [1992, 14.77], [1993, 16.61],
           [1995, 20.43], [1997, 24.47], [2000, 30.75], [2003, 37.17], [2005, 41.6], [2006, 43.62], [2007, 45.89], [2009, 49.82],
           [2010, 51.64], [2011, 52.24], [2012, 50.56], [2013, 48.59], [2015, 44.51], [2016, 42.33], [2018, 38.14], [2020, 33.76],
           [2023, 27.34], [2025, 23.22], [2026, 21.22], [2027, 19.23], [2028, 17.31], [2029, 15.45], [2030, 13.65], [2031, 11.93],
           [2032, 10.28], [2033, 8.73], [2034, 7.26], [2035, 5.88], [2036, 4.57], [2037, 3.38], [2038, 2.38], [2039, 1.46],
           [2040, 0.72], [2041, 0.2], [2042, 0], [2044, 0]]
---

## Findings

**The eclipses of MNIC V69 fade because its orbit is tipping, by 0.43 degrees a year. Both stars show in the spectra of Gaia DR4. They weigh about 2.4 and 2.05 suns.** The entry called a tipping orbit probable and left the cause open. We measured the TESS images in our own way, let extra light compete with tilt, and used 34 Gaia spectra, which the entry did not use. (Gaia has 35; we left out one taken during the main eclipse.)

| What changes from sector to sector | Misfit (chi-squared, 1,920 points) |
|---|---|
| Nothing | 305,925 |
| Extra light | 6,119 |
| **Tilt** | **3,134** |
| Both | 3,097; the extra light then stays between −3 and 3% |

| | Entry | This check |
|---|---|---|
| Cause of the fading | not settled, probably a tipping orbit | **tipping orbit; extra light ruled out as the main cause** |
| Tilt, late 2019 to late 2024 | 86.1 to 83.9 degrees (illustration) | **86.1 to 84.0 degrees** |
| Main eclipse in 2016, 2017 and 2018, predicted from TESS alone | – | **40.6, 39.4 and 36.5%; ASAS-SN saw 39.8 ± 1.8, 39.2 ± 1.8 and 35.6 ± 1.4%** |
| Masses | not measured | **2.4 ± 0.3 and 2.05 ± 0.25 suns** |
| Wobble of the eclipse times | 94 or 189 days, maybe a third star | same two periods, from the entry's own times; **the 189-day one is not light travel time** |

**Prediction.** The tilt comes only from TESS, 2019 to 2024. It gives the main eclipse in all 11 ASAS-SN seasons from 2016 to 2026 with chi-squared 5.0 and nothing adjusted. A steady depth gives 159.

**Masses.** The stars swing at 104 and 121 km/s. They are 16.5 solar radii apart, and each is about 1.9 solar radii wide from centre to edge. The star hidden in the main eclipse is the heavier one.

**Wobble.** The entry found that both eclipses run early and late together. If this were light travel time, the whole pair would swing by 15 km/s (94 days) or 11 km/s (189 days), and the eclipse times say when. We looked for that swing in the spectra. The number below is the swing seen divided by the swing expected: 1 means light travel time, 0 means no swing.

| Period | Real spectra | Made-up, with the swing (40 sets) | Made-up, without (40 sets) |
|---|---|---|---|
| 190 days | **−0.3** | 0.4 to 2.2 | −0.7 to 0.9 |
| 94 days | **0.2** | −0.4 to 1.8 | −0.6 to 0.7 |

With the entry's two sets of eclipse times taken one by one, the real value is −0.1 and −0.4. So light travel time is excluded for a round 190-day orbit; it would have needed a third star of at least 0.9 suns. At 94 days the spectra cannot tell. A third star can also shift eclipses by its pull, without a large swing. A light star can do that: by a rough estimate, 0.3 suns at 94 days would swing the pair by 5 km/s or less. It could tip the orbit at the seen rate if the two orbits are about 9 degrees apart. We have no sign of such a star beyond the wobble.

## Controls

- **Made-up eclipses.** We made eclipses that fade by extra light or by tilt, with the real leftovers added, 20 sets each. The fit named the right cause every time, by 2,398 or more.
- **Gentler test.** With the part of the misfit taken out that is the same in all sectors, tilt is still better, by 490. Two other values for the darkening at the edge of the stars give 473 and 488. A simple aperture gives only 78.
- **Clock of the spectra.** With the eclipse clock moved by a tenth, a quarter or half a turn, the two stars fit worse by 22 to 118. The nearest is half a turn (22), which only swaps two similar stars.
- **Masses.** Redrawn dates give 2.28 (2.03 to 2.56) and 2.00 (1.80 to 2.26) suns. The first and second half of the dates give 2.08 and 1.83, and 2.49 and 2.03. Other light shares change them by 0.02.
- **Extra scatter.** The pair's speed jumps by about 10 km/s from date to date, more than the errors allow. Two spectra of the same day can differ too, so this is at least partly not real motion. We added this scatter to the made-up spectra of the wobble test. Our first version without it looked more certain than it should.

## Tests that did not settle anything

- **Length of the swing.** We fitted one swing to and fro to TESS, ASAS-SN, WISE and the plates. 80 to 90 years fits best (chi-squared 61 and 56 for 43 points), close to the entry's 90 years. But 160 to 300 years is only a little worse (69 to 75), and the sizes of some errors are our choice. So the length is open.
- **End of the eclipses.** At a steady rate the last ones come about 2042, and in the simple aperture about 2039. Some of the swings fitted above never end them.
- **Free period search in the spectra.** Nothing stands out. The best periods (229 and 284 days among them) gain no more than many others.

## Limits

- **The second eclipse fits less well.** In ASAS-SN it is 13% shallower than predicted in all seasons (chi-squared 81 for 9 seasons, 2.8 after one scale). ASAS-SN sees bluer light than TESS, and the second star is a bit cooler, so a difference is expected, but we did not model it.
- **WISE fits badly.** Its main eclipse is 13% shallower than predicted, and in 2015 it is 36.5 ± 1.2% against 43%. Light of neighbours may cause this. A tilt that changed more slowly before 2016 would do it too.
- The depths of ASAS-SN, WISE and the plates, and the eclipse times, are those of the entry. We did not measure them again.
- In the spectra both stars share one spectrum shape. With two free spectra the speeds came out at 61 and 122 km/s, with a mass ratio of one half. We do not trust that: most spectra were taken in the same half of the orbit, and free spectra can hide a shift.
- The wobble test assumes a round outer orbit and a steady wobble from 2014 to 2024.

## Next steps

- Eight or more spectra over 100 days, good to 2 km/s, spread over both halves of the 3.69-day orbit. They would give the masses to a few percent and test the 94-day period.
- Eclipse times over one full season, good to half a minute, to choose between 94 and 189 days.
