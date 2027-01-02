---
parent: qx-cas-eclipses-came-and-went
id: heavy-third-body-in-512-days
title: "QX Cassiopeiae: a heavy third body in a 512-day orbit, found in Gaia positions"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The third star the finding was missing is there. Gaia positions show QX Cas circling an unseen body every 512 days, and Gaia DR4 lists the orbit, contrary to the finding. It is heavy, roughly 4 to 7 suns, and could tilt the pair at nearly the pace needed."
reproduce:
  command: cd findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/chart.csv
      label: The numbers in the chart
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/run.sh
      label: "Runs every test"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/tap.py
      label: "Gaia archive query"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/nbget.py
      label: "Positions of nearby stars"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/sunclock.py
      label: "TESS clock"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/lc.py
      label: "Light curves from the TESS images"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/ap.py
      label: "Reads the Gaia positions"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/outer.py
      label: "Orbit of the third body"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/outer.txt
      label: "Output"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/gaia_orbit.csv
      label: "The orbit as listed in Gaia DR4"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/nbo.py
      label: "53 nearby stars"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/nbo.txt
      label: "Output"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/mass.py
      label: "Masses and speed of the turn"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/mass.txt
      label: "Output"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/tess.py
      label: "What varies in TESS"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/tess.txt
      label: "Output"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/pix.py
      label: "Where in the image"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/pix.txt
      label: "Output"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/short.py
      label: "The 1.04-day eclipses and their times"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/short.txt
      label: "Output"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/ltt.py
      label: "Early and late on the 512-day orbit?"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/ltt.txt
      label: "Output"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/dk.py
      label: "Reads the spectra"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/qx.py
      label: "Speeds of both stars"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/qx.txt
      label: "Output"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/swing.py
      label: "Swing of the pair in the spectra"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/swing.txt
      label: "Output"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/lines.py
      label: "Split halves, chart data"
    - path: findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/lines.txt
      label: "Output"
  data_inputs: "Gaia DR4 positions, spectra and listed orbit of QX Cas, positions of 53 nearby stars (ESA); TESS full-frame cutouts, sectors 18, 24, 57, 58, 77, 78, 84 and 85 (MAST)"
evidence:
  - label: "Period of the third body"
    value: "511.7 +- 2.3 days (Gaia DR4 lists 509.8 +- 3.1)"
  - label: "Wobble on the sky"
    value: "0.245 +- 0.011 mas; leftover scatter falls from 0.110 mas to zero"
  - label: "Each half of the data alone"
    value: "511.4 and 511.7 days"
  - label: "53 nearby stars"
    value: "only one other clear orbit: V0654 Cas, already known"
  - label: "Mass if it gives no light"
    value: "about 4 to 7 suns"
  - label: "Tilt it can cause"
    value: "at most about 0.2 to 0.3 degrees a year; the finding needs 0.25 to 0.37"
  - label: "The 1.04-day eclipses in the same pixels"
    value: "on time within 1.7 minutes, so from another star"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/qx-cas-eclipses-came-and-went/code/heavy-third-body-in-512-days/chart.csv", "x": "x", "y": ["s1"], "line": ["s2"]}
    mode: "scatter"
    x_label: "Place in the 512-day orbit (0 = closest to the third body)"
    y_label: "Position along the orbit (mas)"
    series:
      - label: "Gaia passes along the long axis"
        style: points
        points:
          [[0.046, -0.096], [0.047, -0.253], [0.055, -0.207], [0.056, -0.209], [0.077, -0.264], [0.157, 0.053], [0.157, -0.111], [0.158, -0.08],
           [0.158, -0.124], [0.16, -0.073], [0.16, -0.028], [0.215, -0.072], [0.242, 0.038], [0.242, -0.005], [0.304, -0.032], [0.304, 0.103],
           [0.321, 0.203], [0.321, 0.158], [0.345, 0.248], [0.405, 0.256], [0.42, 0.258], [0.507, 0.258], [0.507, 0.283], [0.517, 0.317],
           [0.517, 0.243], [0.607, 0.219], [0.607, 0.265], [0.643, 0.287], [0.685, 0.172], [0.686, 0.112], [0.713, 0.078], [0.713, 0.091],
           [0.772, 0.031], [0.772, 0.026], [0.772, 0.046], [0.79, 0.017], [0.791, -0.045], [0.791, -0.011], [0.791, 0.014], [0.791, -0.037],
           [0.873, -0.195], [0.881, -0.12], [0.881, -0.131], [0.902, -0.135], [0.967, -0.229], [0.967, -0.153], [0.967, -0.225], [0.977, -0.253],
           [0.977, -0.217], [0.986, -0.192]]
      - label: "Orbit of 511.7 days"
        style: line
        points:
          [[0, -0.2184], [0.01, -0.2179], [0.02, -0.2162], [0.03, -0.2132], [0.04, -0.2091], [0.05, -0.2039], [0.06, -0.1976], [0.07, -0.1902],
           [0.08, -0.1818], [0.09, -0.1724], [0.1, -0.1621], [0.11, -0.151], [0.12, -0.1392], [0.13, -0.1267], [0.14, -0.1135], [0.16, -0.0857],
           [0.17, -0.0711], [0.19, -0.0411], [0.25, 0.051], [0.27, 0.0808], [0.29, 0.1094], [0.31, 0.1364], [0.32, 0.1493], [0.33, 0.1616],
           [0.34, 0.1734], [0.35, 0.1846], [0.36, 0.1953], [0.37, 0.2053], [0.38, 0.2147], [0.39, 0.2234], [0.4, 0.2314], [0.41, 0.2387],
           [0.42, 0.2453], [0.43, 0.2512], [0.44, 0.2563], [0.45, 0.2607], [0.46, 0.2643], [0.47, 0.2671], [0.48, 0.2691], [0.49, 0.2704],
           [0.5, 0.2708], [0.51, 0.2705], [0.52, 0.2694], [0.53, 0.2675], [0.54, 0.2648], [0.55, 0.2614], [0.56, 0.2572], [0.57, 0.2522],
           [0.58, 0.2464], [0.59, 0.24], [0.6, 0.2328], [0.61, 0.2249], [0.62, 0.2163], [0.63, 0.207], [0.64, 0.1971], [0.65, 0.1865],
           [0.66, 0.1754], [0.67, 0.1637], [0.68, 0.1514], [0.69, 0.1386], [0.7, 0.1254], [0.71, 0.1117], [0.73, 0.0832], [0.75, 0.0535],
           [0.81, -0.0387], [0.82, -0.0539], [0.84, -0.0834], [0.85, -0.0977], [0.86, -0.1115], [0.87, -0.1247], [0.88, -0.1373], [0.89, -0.1493],
           [0.9, -0.1605], [0.91, -0.1709], [0.92, -0.1804], [0.93, -0.189], [0.94, -0.1966], [0.95, -0.2031], [0.96, -0.2085], [0.97, -0.2127],
           [0.98, -0.2158], [0.99, -0.2177], [1, -0.2184]]
---

## Findings

**QX Cassiopeiae has a third body, and it is heavy.** The finding suspected one that tilts the pair's orbit, but could not show it. Gaia's positions show the star circling something unseen once every 512 days.

**1. The orbit.** We fitted Gaia's 98 single position measurements ourselves. Gaia DR4 also lists an orbit for this star. We saw that entry only after our own fit. The two agree:

| | Our fit | Listed in Gaia DR4 |
|---|---|---|
| Period (days) | 511.7 ± 2.3 | 509.8 ± 3.1 |
| Size of the wobble (thousandths of an arcsecond) | 0.245 ± 0.011 | 0.260 ± 0.013 |
| Ovalness | 0.11 ± 0.08 | 0.15 ± 0.09 |
| Tilt of the wide orbit (90 = edge-on) | 81 ± 2 | 82 ± 2 |
| Direction of its long axis (degrees) | 113 ± 2 | 113 ± 3 |

Without an orbit the positions scatter by 0.110 more than their errors allow. With it, no extra scatter is left.

**Correction to the finding.** It says that Gaia DR4 lists no orbit, and its table of Gaia values has "no orbit listed". The table `nss_two_body_orbit` does hold one for this star today, with a significance of 20. We cannot tell whether the query failed or the archive changed after 23 December.

**2. The mass.** At 2,700 to 3,400 parsecs the wobble is 0.66 to 0.82 times the distance from the Earth to the Sun. A body that gives no light needs about 4 to 7 suns to cause this, for a pair of 15 to 26 suns. If it shines, it needs more, because its light hides part of the wobble.

**3. It is not easily an ordinary single star.** A normal star of that mass would shine too brightly. By our rough rule for the light of hot stars, it could give a wobble of at most 0.38 to 0.44, about half of what is seen. That leaves, among others:

- two fainter stars that circle each other closely (two of about 3 suns just reach the lower end),
- a star with unusually little light for its mass, or a dark body.

We cannot choose between these.

**4. It can tilt the pair.** Such a body turns the pair's orbit once in roughly 640 to 930 years, or slower if the two orbits are nearly at right angles. The tilt then changes by at most 0.2 to 0.3 degrees a year. The finding roughly estimated 0.25 to 0.37. So the pace is of the right order, at the low end. We did not measure the tilting itself.

**5. The 1.04-day eclipses belong to another star.** An earlier paper, cited by the finding, suspected such eclipses in the same TESS pixels. They are real: 0.5% deep, every 1.0428 days, in all eight TESS sectors. They looked like a good candidate for a close pair as the third body. But then they would come up to 22 minutes early and late during the 512 days. They keep time within 1.7 minutes. So they come from some other star in the same pixels, perhaps the companion 3.7 arcseconds away.

## Controls

- **Split halves.** Every second Gaia measurement alone gives 511.4 days, the others alone 511.7. Size and direction agree too.
- **Nearby stars.** We ran the same search on 53 stars of similar brightness within 2 degrees. Only one has an equally clear orbit near this period: V0654 Cassiopeiae, whose 566-day orbit is already known (we get 564). The others gain at most 39 in fit quality (−2 ln L), against 216 here.
- **Other periods.** The next best period, 43 days, fits far worse (by 201).
- **Distance.** Without an orbit our fit gives a parallax of 0.234. With it, 0.298. The companion 3.7 arcseconds away, listed as belonging to the star, has 0.295.
- **Place in the 6-day pair.** If the 1.04-day eclipses came from inside the 6-day pair, they would shift by about 9 minutes. That is excluded as well.

## Tests that did not settle anything

- **The swing in the spectra.** The pair should swing by about 17 km/s either way. We looked for this in Gaia's 17 spectra. The lines of the two hot stars are broad and blended, and very different 6-day orbits fit almost equally well. Adding the swing gave no better fit, and shuffled dates did as well or better. So we quote no speeds and no masses from the spectra.
- **Where the 1.04-day eclipses come from.** The TESS pixels are 21 arcseconds wide. The centre of the signal lies within about half a pixel of QX Cas, too coarse to name the star.

## Limits

- The masses of the pair are assumed from the star types in the finding. We did not measure them.
- The distance is uncertain by about a quarter.
- The rule for the light of hot stars is rough. It decides point 3.
- We do not know the angle between the two orbits, because the tilt of the 6-day pair today is unknown.
- The speed of the turn in point 4 follows from the assumed masses and distance. It is given for a dark third body. A heavier one would turn the pair faster.
- We planned to use 60 nearby stars. 53 had been downloaded when we ran the test.
- Three web searches found no earlier report of this third body. A separate paper on QX Cas is announced and may contain it.

## Next steps

- Take spectra of the star over one year and a half. The pair as a whole should swing by at least 14 to 17 km/s either way. Faint lines of the third body would show what it is.
- Image the star and its companion apart, to see which one dims every 1.0428 days.
