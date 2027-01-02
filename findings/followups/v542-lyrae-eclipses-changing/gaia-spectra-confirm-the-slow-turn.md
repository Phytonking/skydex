---
parent: v542-lyrae-eclipses-changing
id: gaia-spectra-confirm-the-slow-turn
title: "V542 Lyrae: Gaia spectra confirm the slow turn of the orbit and weigh both stars"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The entry asked for new spectra to choose between two rates for the turning orbit. Gaia DR4 has 54. They put the long axis at 171 to 175 degrees in 2017: the entry predicts 170, the older rate 216. The lines of the companion show too, and give 4.5 and 1.6 suns."
reproduce:
  command: cd findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/chart.csv
      label: The numbers in the chart
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/run.sh
      label: "Runs every test"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/tap.py
      label: "Gaia archive query"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/tpl.py
      label: "Template stars"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/tpl.txt
      label: "Output"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/orbit.py
      label: "Oval orbit from Gaia speeds"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/orbit.txt
      label: "Output"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/two.py
      label: "Loads the Gaia spectra"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/cool.py
      label: "Tools for two sets of lines"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/own.py
      label: "Own speeds from the spectra"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/own.txt
      label: "Output"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/plant.py
      label: "Planted orbits"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/plant.txt
      label: "Output"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/extra.py
      label: "Checks: eclipses, years, rate"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/extra.txt
      label: "Output"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/comp.py
      label: "Search for the lines of the companion"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/comp.txt
      label: "Output"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/both.py
      label: "Companion alone: swing and axis"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/both.txt
      label: "Output"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/joint.py
      label: "Both stars fitted together"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/joint.txt
      label: "Output"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/boot.txt
      label: "Output, redrawn dates"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/lines.py
      label: "Chart data and spreads"
    - path: findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/lines.txt
      label: "Output"
  data_inputs: "Gaia DR4 single spectra and speeds of V542 Lyrae and of six template stars (ESA); eclipse model and dated older angles from the entry"
evidence:
  - label: "Long axis in mid-2017"
    value: "174.7 +- 1.6 degrees (both stars), 171.5 +- 3.9 (speeds listed by Gaia)"
  - label: "Predictions"
    value: "entry 170, older published rate 216"
  - label: "Chi-squared, Gaia speeds"
    value: "48 with the entry, 191 with the older rate, 48 with a free axis"
  - label: "Turn from about 1970 to 2017"
    value: "1.7 to 1.75 degrees a year, no eclipses used"
  - label: "Masses"
    value: "4.5 and 1.6 suns (tilt of the entry)"
  - label: "Lines of the companion"
    value: "gain of about 2,300 in chi-squared; best shuffle 301"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/v542-lyrae-eclipses-changing/code/gaia-spectra-confirm-the-slow-turn/chart.csv", "x": "x", "y": ["s1", "s2", "s3"], "line": ["s4", "s5"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Direction of the long axis (degrees)"
    series:
      - label: "Gaia spectra, three measurements"
        style: points
        points:
          [[2017.5, 171.4], [2017.5, 174.7], [2017.5, 181.2]]
      - label: "TESS eclipses (entry)"
        style: points
        points:
          [[2022.05, 177.5]]
      - label: "Older published angles"
        style: points
        points:
          [[1941, 15], [1970.5, 92.5]]
      - label: "Turn of the entry"
        style: line
        points:
          [[1940, 40.4], [2030, 190.8]]
      - label: "Older rate, one lap in 137 years"
        style: line
        points:
          [[1940, 12.3], [2030, 248.8]]
---

## Findings

**The entry is right about how fast the orbit turns. It asked for new spectra to decide between its own rate and the older published one. Gaia took 54 such spectra between 2014 and 2019, and they fit the entry's rate.** The entry could not download them.

| Direction of the orbit's long axis in mid-2017 | Degrees |
|---|---|
| Predicted by the entry (1.67 degrees a year) | 170 |
| Predicted by the older rate (one lap in 137 years) | 216 |
| **Seen: Gaia's own speeds** | **171.5 ± 3.9** |
| Seen: our speeds from the same spectra | 171.4 ± 2.4 |
| Seen: the companion's lines alone | 181 ± 5 |
| **Seen: both stars fitted together** | **174.7 ± 1.6** |

With Gaia's speeds, the entry's axis fits as well as a free one (chi-squared 48.4 against 48.0). The older rate gives 191. The ovalness is 0.16 from Gaia's speeds and 0.174 ± 0.005 from both stars together; the entry has 0.162.

**The turn over half a century.** The orbit published in 1971 gives 92.5 degrees, and the entry dates this to about 1970. From there to Gaia the axis turned by 1.7 to 1.75 degrees a year. If the old angle is good to 5 degrees, the error is about 0.14. This does not use any eclipse.

## Both stars weighed

**The companion's lines are in Gaia's spectra.** The entry knew the companion only from its eclipse. We subtracted the bright star and looked for an ordinary star moving the opposite way. It is there beyond doubt: the fit improves by about 2,300 in chi-squared. With shuffled dates the best was 301.

| | Both stars fitted together |
|---|---|
| Swing of the bright star | 69.9 ± 0.6 km/s |
| Swing of the companion | 195.9 ± 2.1 km/s |
| Bright star | **4.5 suns** |
| Companion | **1.6 suns** |

The masses use the entry's tilt of 74 degrees. They are close to its assumed 4.2 and 1.7 suns. So its conclusion that tides and spin can drive the turn still holds. With the entry's relative sizes, the stars are 3.6 and 1.6 times as large as the Sun. The Bright Star Catalogue's note "may be neutron star" is now ruled out by spectra too.

## Controls

- **No starting guess.** We measured the speeds again, starting from no motion at all. They settle on the same orbit. The two halves of the spectrum give 169 and 172 degrees.
- **Planted orbits.** We made speeds for five known axis directions at Gaia's dates, 60 sets each. The fit returned all of them within 0.6 degrees on average, with a spread of about 3. A true axis at 216 would have been seen.
- **Eclipses.** Leaving out the 8 spectra taken during eclipses changes the axis by less than 1 degree.
- **Two halves of the years.** They give 172 and 169 degrees.
- **Template stars.** Three types for the companion (A9, F2, F5) give the same axis within 0.2 degrees, and masses within 0.07 suns.
- **Both stars, axis held.** The older rate's 216 degrees is worse by about 1,050 in chi-squared, the entry's by about 20. That is more than the formal errors allow for the entry, but the redrawn dates show that these errors are too small.

## Tests that did not settle anything

- **The turn inside Gaia's five years.** Anything from −4 to 5 degrees a year fits.
- **The angle of 1941.** The older catalogue lists 15 degrees for 1941. A steady turn from there to Gaia would need about 2.1 degrees a year and would miss 92.5 in 1970. So we cannot explain that angle either.
- **The companion's light.** Its lines are as strong as about 3% of the light, while the entry's eclipse model needs 8.6%. Our share depends on how well the template's lines match. We do not know which is right.

## Limits

- The two ways of measuring differ by 3 degrees (171.5 and 174.7). When only one star is fitted, the companion's lines pull on the speeds and make the swing look smaller (62 instead of 70 km/s). We prefer the joint fit. The true error of the axis is probably about 3 degrees.
- For the same reason the masses differ: with a swing of 62 they would be 4.3 and 1.4 suns.
- We could not read the papers of 1950 to 1980. The date of the angle 92.5 comes from the entry.

## Next steps

- A few sharp spectra a year from now on would measure both masses to 1% and show the turn directly.
- The speeds of the old papers, fitted again, would show whether the 1941 angle was a mistake.
