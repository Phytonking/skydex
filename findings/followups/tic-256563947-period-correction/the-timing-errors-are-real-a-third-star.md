---
parent: tic-256563947-period-correction
id: the-timing-errors-are-real-a-third-star
title: "TIC 256563947: the eclipse timing errors are real, and a third star makes them"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The 15.68-day period is right, and the small timing errors of the eclipses are real. 52 eclipses timed to 0.2 minutes draw a smooth curve, as an oval orbit of 5.5 years or more around a third star would. Gaia DR4 also shows a third body. Eclipses in 2027 can fix the orbit."
reproduce:
  command: cd findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/sec.txt
      label: "TESS sectors"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/tap.py
      label: "Gaia archive query"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/nbget.py
      label: "Fetches neighbour stars"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/acc.csv
      label: "Curved path listed in Gaia DR4"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/sunclock.py
      label: "TESS clock"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/ecl.py
      label: "Time and depth of every eclipse"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/ecl.txt
      label: "Output"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/ap.py
      label: "Reads Gaia passes"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/outer.py
      label: "Orbit tools"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/alone.py
      label: "Eclipse times alone and Gaia alone"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/alone.txt
      label: "Output"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/when.py
      label: "Time of the closest approach"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/when.txt
      label: "Output"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/one.py
      label: "One orbit for both"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/one.txt
      label: "Output"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/rand.py
      label: "Random orbits in place of the eclipse times"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/rand.txt
      label: "Output"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/more.py
      label: "Second eclipses, mass limits, forecasts"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/more.txt
      label: "Output"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/rv.py
      label: "Gaia speeds"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/rv.txt
      label: "Output"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/nbl.py
      label: "Curved paths, star and neighbours"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/nbl.txt
      label: "Output"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/stars.py
      label: "Neighbour pairs"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/lcs.py
      label: "Eclipse times of the neighbour pairs"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/lcs.txt
      label: "Output"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/ztf.py
      label: "Times from the ZTF points of the finding"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/ztf.txt
      label: "Output"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/lines.py
      label: "Chart"
    - path: findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/lines.txt
      label: "Output"
  data_inputs: "TESS full-frame cutouts of TIC 256563947 (sectors 14 to 86) and four neighbour pairs (MAST); Gaia DR4 single-pass positions and speeds, 32 neighbour stars, table of curved paths (ESA); ZTF table of the finding"
evidence:
  - label: "Period of the pair"
    value: "15.68133 days, as in the finding"
  - label: "Misfit of 52 main eclipses"
    value: "2,867 with a steady clock, 38 with an outer orbit"
  - label: "Outer period"
    value: "at least about 2,000 days"
  - label: "Closest approach of the third star"
    value: "in 2019"
  - label: "Gain of a curved path in Gaia"
    value: "112; best of 32 neighbour stars 26"
  - label: "Steady neighbour pair"
    value: "within 0.75 minutes of a steady clock"
  - label: "Same third body in both?"
    value: "likely, not proven: 41 of 90 random orbits fit with Gaia as well"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-256563947-period-correction/code/the-timing-errors-are-real-a-third-star/chart.csv", "x": "x", "y": ["s3"], "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Minutes late"
    series:
      - label: "Main eclipses"
        style: points
        points:
          [[2019.571, -6.025], [2019.613, -5.256], [2019.656, -4.694], [2019.742, -3.264], [2019.785, -2.9], [2019.828, -2.131], [2019.871, -2.336], [2020.086, 0.186],
           [2020.129, 0.076], [2020.172, 0.582], [2020.3, 1.191], [2020.343, 1.425], [2020.386, 1.663], [2020.429, 1.755], [2021.588, 3.088], [2021.631, 3.14],
           [2022.018, 3.249], [2022.061, 3.031], [2022.104, 2.948], [2022.147, 2.807], [2022.361, 2.561], [2022.404, 2.37], [2022.447, 2.259], [2022.533, 2.197],
           [2022.576, 2.226], [2022.619, 4.119], [2022.662, 2.241], [2022.705, 2.746], [2022.748, 2.46], [2022.833, 2.033], [2022.876, 1.714], [2022.919, 2.105],
           [2022.962, 2.083], [2023.005, 1.876], [2023.048, 1.63], [2023.95, -0.402], [2024.036, -0.379], [2024.079, -0.309], [2024.164, -0.593], [2024.207, -0.576],
           [2024.25, -1.148], [2024.379, -1.715], [2024.422, -0.921], [2024.465, -1.271], [2024.551, -1.624], [2024.594, -1.808], [2024.637, -1.81], [2024.68, -1.473],
           [2024.723, -1.965], [2024.765, -2.292], [2024.851, -2.548], [2024.894, -2.655]]
      - label: "Outer period 2,300 days"
        style: line
        points:
          [[2019.568, -5.935], [2019.623, -5.238], [2019.734, -3.523], [2019.789, -2.744], [2019.844, -2.067], [2019.9, -1.481], [2019.955, -0.97], [2020.01, -0.521],
           [2020.066, -0.124], [2020.121, 0.231], [2020.176, 0.549], [2020.231, 0.836], [2020.287, 1.095], [2020.342, 1.33], [2020.397, 1.544], [2020.453, 1.738],
           [2020.508, 1.915], [2020.563, 2.076], [2020.674, 2.355], [2020.729, 2.475], [2020.84, 2.683], [2020.95, 2.85], [2021.006, 2.92], [2021.061, 2.982],
           [2021.172, 3.081], [2021.227, 3.121], [2021.338, 3.178], [2021.448, 3.212], [2021.504, 3.219], [2021.669, 3.211], [2021.835, 3.158], [2022.001, 3.066],
           [2022.112, 2.983], [2022.223, 2.886], [2022.444, 2.649], [2022.61, 2.437], [2022.831, 2.112], [2022.997, 1.839], [2023.218, 1.439], [2023.329, 1.225],
           [2023.495, 0.887], [2023.716, 0.408], [2023.882, 0.029], [2024.103, -0.499], [2024.38, -1.188], [2024.877, -2.461], [2025.043, -2.869], [2025.209, -3.246],
           [2025.32, -3.464], [2025.375, -3.558], [2025.43, -3.639], [2025.486, -3.701], [2025.541, -3.74], [2025.596, -3.746], [2025.652, -3.71], [2025.707, -3.611],
           [2025.762, -3.422], [2025.818, -3.1], [2025.873, -2.589], [2025.928, -1.862], [2026.039, -0.145], [2026.094, 0.619], [2026.149, 1.282], [2026.205, 1.856],
           [2026.26, 2.357], [2026.315, 2.798], [2026.371, 3.189], [2026.426, 3.538], [2026.481, 3.851], [2026.537, 4.133], [2026.592, 4.389], [2026.647, 4.621],
           [2026.703, 4.831], [2026.758, 5.023], [2026.813, 5.197], [2026.868, 5.356], [2026.924, 5.5], [2027.034, 5.75], [2027.09, 5.857], [2027.2, 6.041],
           [2027.256, 6.119], [2027.366, 6.248], [2027.422, 6.3], [2027.477, 6.346], [2027.587, 6.415], [2027.698, 6.458], [2027.809, 6.478]]
      - label: "Outer period 4,000 days"
        style: line
        points:
          [[2019.568, -6], [2019.623, -5.192], [2019.678, -4.338], [2019.734, -3.517], [2019.789, -2.77], [2019.844, -2.107], [2019.9, -1.522], [2019.955, -1.006],
           [2020.01, -0.548], [2020.066, -0.14], [2020.121, 0.226], [2020.176, 0.554], [2020.231, 0.85], [2020.287, 1.117], [2020.342, 1.359], [2020.397, 1.578],
           [2020.508, 1.958], [2020.563, 2.122], [2020.674, 2.405], [2020.729, 2.526], [2020.84, 2.734], [2020.895, 2.821], [2021.006, 2.968], [2021.116, 3.08],
           [2021.227, 3.16], [2021.338, 3.213], [2021.448, 3.241], [2021.559, 3.246], [2021.669, 3.229], [2021.78, 3.193], [2021.891, 3.139], [2022.057, 3.027],
           [2022.223, 2.88], [2022.333, 2.765], [2022.499, 2.569], [2022.61, 2.422], [2022.776, 2.182], [2022.942, 1.918], [2023.218, 1.429], [2023.495, 0.886],
           [2023.661, 0.535], [2023.882, 0.042], [2024.214, -0.749], [2024.546, -1.597], [2024.767, -2.191], [2024.933, -2.651], [2025.265, -3.605], [2025.652, -4.771],
           [2025.984, -5.811], [2026.371, -7.068], [2026.703, -8.178], [2027.256, -10.085], [2027.809, -12.043]]
---

## Findings

**The period in the finding is right, and its open question has an answer. The small timing errors of the eclipses are real: a third star makes them. Gaia DR4 shows a third body too, in a table the finding does not mention.**

**1. The period.** We timed the eclipses again from the TESS images with our own program: 52 main and 42 second ones from sectors 14 to 85. The main eclipses repeat every 15.68133 days, as the finding says. Gaia's 6.04 days is wrong.

**2. The timing errors are not noise.** The finding left open whether the scatter of about 3 minutes is real. Our single times are good to about 0.2 minutes, and they draw a smooth curve (chart):

| Time | Main eclipses against a steady clock |
|---|---|
| July 2019 | 6 minutes early |
| March 2020 | on time |
| 2021 | 3 minutes late |
| Late 2024 | 2.7 minutes early |

**3. A third star explains it.** When the pair moves away from us or towards us around a third star, its light takes a longer or shorter way.

| Model for 52 main eclipses | Misfit (chi-squared) |
|---|---|
| Steady clock | 2,867 |
| Steady change of the period | 387 |
| Curve of third order | 133 |
| Curve of fourth order | 53 |
| Oval orbit around a third star | 38 |

From the eclipse times alone:

- The outer orbit takes at least about 2,000 days (5.5 years). There is no upper limit yet.
- It is strongly oval, about 0.75 to 0.9.
- The closest approach was in 2019, between about January and August.
- The third star has at least 0.4 to 0.6 suns, if the pair weighs 2 to 3 suns. Nobody has weighed the pair yet.

**4. The second eclipses agree.** They follow the curve of the main ones with 1.05 ± 0.35 times its size. So the whole pair is early or late, as light travel demands.

**5. Gaia sees a third body on its own.** Gaia DR4 lists a curved path for this star (significance 12). We checked it in 92 single passes. A curved path improves the fit by 112 (in −2 ln likelihood). The best of 32 ordinary neighbours gains 26, the median 4. Gaia alone also wants an outer period of at least about 1,600 days.

## One orbit for both?

Most likely it is the same third star, because one dark star on one orbit fits both sets of data if the outer period is about 4,000 days or longer. **But this is not a proof.** We replaced the eclipse times by those of 90 random outer orbits, and 41 of them fitted together with Gaia as well. Gaia watched from 2014 to 2019 or 2020, most eclipses came later, so the two hardly check each other. We therefore give no single orbit.

## Controls

- **Clock of TESS.** A neighbour pair with a 4.54-day orbit went through a similar program. Its main eclipses stay within 0.75 minutes of a steady clock in 12 sectors. Two other neighbours gave no usable times.
- **Another swinging neighbour.** The fourth one, Gaia DR4 2243686521683999232, swings by about 5 minutes to each side, main and second eclipses together. It may have a third star of its own.
- **Aperture.** A wider aperture changes the main times by 0.5 minutes or less, apart from one eclipse in sector 55 (1.3).

## Tests that did not settle anything

- **A slow turn of the oval orbit.** The second eclipses drift against the main ones by 7.7 ± 1.2 minutes per 1,000 days. This could be a turning orbit. But single second eclipses scatter by 5 minutes, far more than their errors, so star spots may play a part.
- **Gaia's speeds.** 47 single speeds scatter widely, probably because the lines of two stars blend. We could not get masses from them.
- **Ground-based times.** The ZTF points of the finding give yearly times good to several minutes only. They neither confirm nor exclude the curve.

## Limits

- Very near the closest approach the third star also disturbs the pair's own orbit. We model only the travel time of light. So the ovalness and the mass limit are rough.
- We left out sector 19, where the eclipses are cut, and sector 86, where the times are poor.
- One web search, and a look into the files of three papers on eclipse times in this part of the sky, found no earlier report of a third star here.

## Next steps

**One good eclipse in 2027 would settle a lot.** The possible outer orbits now differ strongly:

| Outer period | Main eclipse around 1 March 2027 |
|---|---|
| 2,000 to 2,300 days | 6 to 7 minutes late |
| 2,500 days | 4 minutes late |
| 2,700 days | 2 minutes early |
| 3,200 days or more | 9 to 10 minutes early |

Against the clock BJD 2458691.02179 + 15.681331 days × number.
