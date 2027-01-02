---
parent: v0654-cas-eclipses-switched-on
id: third-star-orbit-side-settled
title: "V0654 Cas: speeds and eclipse times agree on the third star orbit, and the pair is weighed"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The entry's eclipse times fit Gaia's 566-day orbit only with near and far side swapped. The star's own speed in Gaia spectra needs the same swap, and Gaia's table does not fix the side: 22 of 32 control stars are swapped too. The pair is of the Algol type, near 7.7 and 1.5 suns."
reproduce:
  command: cd findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/chart.csv
      label: The numbers in the chart
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/run.sh
      label: "Runs every test"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/tap.py
      label: "Gaia archive query"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/sunclock.py
      label: "TESS clock"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/tpl.py
      label: "Template stars"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/tpl.txt
      label: "Output"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/two.py
      label: "Loads the Gaia spectra"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/cool.py
      label: "Lines of the cool star"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/cool.txt
      label: "Output"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/outer.py
      label: "Speed of the whole pair"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/outer.txt
      label: "Output"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/test.py
      label: "Redrawn and shuffled dates"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/test.txt
      label: "Output"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/more.py
      label: "200 more shuffles"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/more.txt
      label: "Output"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/mass.py
      label: "Masses, sizes, third star, tipping"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/mass.txt
      label: "Output"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/lc.py
      label: "Light curves from the TESS images"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/ecl.py
      label: "Time of every eclipse"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/ecl.txt
      label: "Output"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/delay.py
      label: "Eclipse times against the orbit of Gaia"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/delay.txt
      label: "Output"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/sign.py
      label: "Control stars: listed orbit against single speeds"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/sign.txt
      label: "Output"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/sign2.txt
      label: "Output"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/lines.py
      label: "Chart data"
    - path: findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/lines.txt
      label: "Output"
  data_inputs: "TESS full-frame cutouts, sectors 17, 18, 24, 57, 58, 77, 78, 84 and 85 (MAST); Gaia DR4 single spectra, speeds, brightness and orbit tables (ESA); eclipse times from the entry"
evidence:
  - label: "Eclipse times, 37 main eclipses"
    value: "scatter 1.1 minutes with the sides swapped, 5.6 as listed, 3.1 with no orbit"
  - label: "Speed of the pair, 33 Gaia spectra"
    value: "swapped 35 better in chi-squared than no orbit; as listed 72 worse"
  - label: "Control stars, type Orbital"
    value: "10 as listed, 22 swapped"
  - label: "Control stars, type AstroSpectroSB1"
    value: "40 as listed, 0 swapped"
  - label: "Masses"
    value: "about 7.7 and 1.5 suns (good to a third at best); third star about 2.1 if dark"
  - label: "Fastest tipping from the third star"
    value: "about 0.17 degrees a year; the entry needs 0.2 to 0.25"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/v0654-cas-eclipses-switched-on/code/third-star-orbit-side-settled/chart.csv", "x": "x", "y": ["s1"], "line": ["s2", "s3"]}
    mode: "scatter"
    x_label: "Place in the 566-day orbit (0 and 1 = third star nearest the pair)"
    y_label: "Eclipses late (minutes)"
    series:
      - label: "Main eclipses in TESS"
        style: points
        points:
          [[0.0543, 2.028], [0.0631, 1.925], [0.0718, 1.387], [0.0805, 0.945], [0.0893, 0.532], [0.098, -0.053], [0.1067, -0.943], [0.1329, -2.81],
           [0.1727, -4.244], [0.1814, -4.819], [0.1902, -4.977], [0.1989, -5.53], [0.2076, -6.351], [0.7138, 0.382], [0.7225, 0.288], [0.7312, 0.556],
           [0.7574, 1.705], [0.762, 1.627], [0.7707, 1.859], [0.7836, 1.593], [0.7882, 2.158], [0.7924, 1.317], [0.7969, 3.003], [0.8144, 2.832],
           [0.8231, 3.013], [0.8318, 2.119], [0.8323, 4.296], [0.8406, 3.215], [0.8409, 4.43], [0.8493, 3.283], [0.8584, 4.383], [0.8671, 4.341],
           [0.8845, 4.705], [0.8933, 4.696], [0.902, 5], [0.9107, 4.976], [0.9195, 5.444]]
      - label: "Gaia orbit, sides swapped"
        style: line
        points:
          [[0, 2.234], [0.0169, 1.721], [0.0339, 1.165], [0.0508, 0.58], [0.0847, -0.619], [0.1017, -1.206], [0.1186, -1.768], [0.1356, -2.3],
           [0.1525, -2.793], [0.1695, -3.245], [0.1864, -3.651], [0.2034, -4.011], [0.2203, -4.324], [0.2373, -4.59], [0.2542, -4.809], [0.2712, -4.982],
           [0.2881, -5.112], [0.3051, -5.199], [0.322, -5.244], [0.339, -5.25], [0.3559, -5.218], [0.3729, -5.149], [0.3898, -5.046], [0.4068, -4.911],
           [0.4237, -4.744], [0.4407, -4.548], [0.4576, -4.324], [0.4746, -4.075], [0.4915, -3.801], [0.5085, -3.504], [0.5254, -3.187], [0.5424, -2.85],
           [0.5593, -2.497], [0.5763, -2.128], [0.6102, -1.354], [0.6271, -0.952], [0.6949, 0.691], [0.7119, 1.096], [0.7288, 1.491], [0.7458, 1.874],
           [0.7627, 2.239], [0.7797, 2.581], [0.7966, 2.894], [0.8136, 3.174], [0.8305, 3.413], [0.8475, 3.605], [0.8644, 3.742], [0.8814, 3.818],
           [0.8983, 3.825], [0.9153, 3.757], [0.9322, 3.61], [0.9492, 3.382], [0.9661, 3.073], [0.9831, 2.688], [1, 2.234]]
      - label: "Gaia orbit as listed"
        style: line
        points:
          [[0, -2.234], [0.0169, -1.721], [0.0339, -1.165], [0.0508, -0.58], [0.0847, 0.619], [0.1017, 1.206], [0.1186, 1.768], [0.1356, 2.3],
           [0.1525, 2.793], [0.1695, 3.245], [0.1864, 3.651], [0.2034, 4.011], [0.2203, 4.324], [0.2373, 4.59], [0.2542, 4.809], [0.2712, 4.982],
           [0.2881, 5.112], [0.3051, 5.199], [0.322, 5.244], [0.339, 5.25], [0.3559, 5.218], [0.3729, 5.149], [0.3898, 5.046], [0.4068, 4.911],
           [0.4237, 4.744], [0.4407, 4.548], [0.4576, 4.324], [0.4746, 4.075], [0.4915, 3.801], [0.5085, 3.504], [0.5254, 3.187], [0.5424, 2.85],
           [0.5593, 2.497], [0.5763, 2.128], [0.6102, 1.354], [0.6271, 0.952], [0.6949, -0.691], [0.7119, -1.096], [0.7288, -1.491], [0.7458, -1.874],
           [0.7627, -2.239], [0.7797, -2.581], [0.7966, -2.894], [0.8136, -3.174], [0.8305, -3.413], [0.8475, -3.605], [0.8644, -3.742], [0.8814, -3.818],
           [0.8983, -3.825], [0.9153, -3.757], [0.9322, -3.61], [0.9492, -3.382], [0.9661, -3.073], [0.9831, -2.688], [1, -2.234]]
---

## Findings

**The entry left one point open: the eclipse times fit Gaia's 566-day orbit only if its near and far side are swapped. The star's own speed in Gaia's spectra also asks for the swap. Gaia's table does not fix the side for orbits of this type, so there is no conflict.**

| How well each direction fits | As listed by Gaia | Swapped |
|---|---|---|
| 37 main eclipses in TESS, leftover scatter | 5.6 minutes | **1.1 minutes** (no orbit: 3.1) |
| 33 Gaia spectra, chi-squared against no orbit | 72 worse | **35 better** |
| Size of the delay, compared with the listed orbit | – | 1.14 times |
| Size of the speed, compared with the listed orbit | – | 1.56 times (95%: 0.6 to 2.7) |

The two tests use different data and different effects: when the eclipses come, and how fast the pair moves towards us.

**Gaia's table often has the sides swapped.** We took bright stars with a strong orbit of the same type ("Orbital", marked as having used velocities) and compared the listed orbit with Gaia's own single speeds. Of 32 clear cases, 10 go as listed and 22 the other way round. As a check we did the same for orbits that Gaia fitted to positions and speeds together ("AstroSpectroSB1"). There all 40 go as listed. (The archive returns a slightly different set of stars on each request. An earlier set gave 12 as listed and 18 the other way.) So for the "Orbital" type, the mark that velocities were used does not tell you the side.

## The pair itself

**This is a star pair of the Algol type: a hot star, and a cooler, lighter one that fills all the space it can.** Gaia's eclipse model in DR4 already lists this (19,300 and 7,600 degrees, mass ratio 0.196). The entry does not mention it. We found the cool star's lines in the spectra and can now weigh both stars.

| | Outside eclipses (23 spectra) | All 33 spectra |
|---|---|---|
| Swing of the hot star | 42 km/s | 59 km/s |
| Swing of the cool star | 219 km/s | 216 km/s |
| Hot star | 7.7 suns | 8.5 suns |
| Cool star | 1.5 suns | 2.3 suns |
| Third star, if dark | 2.1 suns | 2.4 suns |

We trust the left column more, because its mass ratio (0.19) agrees with Gaia's eclipse model. The two stars are about 26 solar radii apart, and the cool star is about 6.4 solar radii in size.

**Can the third star tip the orbit fast enough?** The entry needs 0.2 to 0.25 degrees a year. It assumed 4 to 8 suns for the pair and got at most about 0.16 to 0.23. With the measured masses we get at most 0.17, for orbits 45 degrees apart, and 0.10 for 17 degrees. So the third star is still somewhat too weak on paper. Both numbers are rough, so this does not rule it out.

## Controls

- **Shuffled dates.** The orbit improves the fit to the spectra by 41.8 in chi-squared, with its size free. We gave the orbit's speeds to the wrong dates 260 times. None did as well, but the best came close (41.6). Nineteen of 20 stayed below 20. So the speeds alone are strong evidence, not proof. The eclipse times asking for the same side make the case.
- **Redrawn dates.** In 48 random redraws of the observing dates, the direction was swapped every time.
- **Outside eclipses only.** With 23 spectra the improvement is 20, and the swapped side still wins (18 better; as listed, 40 worse). Four template stars give the same answer.
- **Gaia's errors.** We varied the listed orbit within its errors 2,000 times. The eclipse times asked for the swapped side in all but 15.
- **Second eclipses.** They are shallow and timed less well, but agree: scatter 3.0 minutes swapped, 6.7 as listed, 4.5 without an orbit.
- **The entry's own times.** They agree with ours within 0.6 minutes, and prefer the swapped side too.

## Limits

- The eclipse times still rest mostly on sector 24 (April and May 2020). Without it the swapped side is still preferred, but the delay falls to 0.48 times the listed size.
- The swapped orbit does not fit the times perfectly. We expect this. The pull of the third star can move the eclipses by roughly 4 minutes, and we did not model it. If we let Gaia's values move to absorb this, both sides can reach a scatter of 0.4 minutes. The listed side then needs a much larger change of Gaia's values (chi-squared 92 against 32).
- The swing of the hot star is the weakest number. It lies between 39 and 74 km/s in the redraws (95%), so the masses can be wrong by a third or more.
- We did not test the growth of the eclipses on old plates, and did not see the tipping directly.

## Next steps

- Ten spectra of good quality, outside the eclipses, would fix the masses. The cool star's lines near 850 nm can be used.
- Main eclipses timed in different months would show the 566-day delay, about 4 minutes either way, and the third star's pull.
- Anyone using "Orbital" solutions from Gaia DR4 should check the near and far side with the single speeds before relying on it.
