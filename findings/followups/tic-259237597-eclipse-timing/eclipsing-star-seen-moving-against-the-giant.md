---
parent: tic-259237597-eclipse-timing
id: eclipsing-star-seen-moving-against-the-giant
title: "TIC 259237597: the eclipsing star is seen in Gaia spectra, moving against the red giant on the same orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The link holds. In 36 Gaia spectra the lines of the brighter eclipsing star follow the 2.53-day orbit and also swing against the giant in 418 days, by 18.8 +- 6.5 km/s (24.8 expected). A pair at rest is ruled out. The result does not depend on the template."
reproduce:
  command: cd findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/tap.py
      label: "Gaia archive query"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/tpl.py
      label: "Template stars"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/spectra.py
      label: "Reads the spectra"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/faint.py
      label: "Free giant spectrum plus a faint star"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/faint.txt
      label: "Output, list of spectra"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/grid.py
      label: "Giant speed and line depth free on each date"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/fast.py
      label: "Fast version; swing maps for nine star types"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/fast.txt
      label: "Output"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/fit.py
      label: "Best swings and blind phases"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/fit.txt
      label: "Output"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/errors.py
      label: "Redrawn dates, star types, halves"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/errors.txt
      label: "Output"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/sims.py
      label: "Made-up spectra"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/sims.txt
      label: "Output"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/prof.py
      label: "Chart data"
    - path: findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/prof.txt
      label: "Output"
  data_inputs: "Gaia DR4 single spectra and speeds of source 2261505172761087872 and of nine template stars (ESA); eclipse period and time from the entry"
evidence:
  - label: "Faint star in the spectra"
    value: "gain 328 in chi-squared; 52 at most in 40 made-up sets without it"
  - label: "Swing of the pair in 418 days"
    value: "18.8 +- 6.5 km/s against the giant; 24.8 expected"
  - label: "Pair at rest"
    value: "worse by 46 in chi-squared; 11 at most in 40 made-up sets with a pair at rest"
  - label: "Swing of the eclipsing star in 2.53 days"
    value: "50 +- 6 km/s; 53 expected"
  - label: "Fifteen versions of the faint spectrum"
    value: "pair swing 17 to 19.5 km/s in all of them"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-259237597-eclipse-timing/code/eclipsing-star-seen-moving-against-the-giant/chart.csv", "x": "x", "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Swing of the pair against the giant (km/s)"
    y_label: "Gain in chi-squared over a pair at rest"
    series:
      - label: "Real spectra"
        style: line
        points:
          [[-42, -218.6], [-36, -215.7], [-30, -193.8], [-24, -175.7], [-18, -127.2], [-12, -78.2], [-6, -35.2], [0, 0],
           [6, 25.5], [12, 40.7], [18, 46.3], [24, 43.1], [30, 32.8], [36, 16.3], [42, -4.6], [48, -28.2],
           [54, -53.1], [60, -77.7], [66, -100]]
      - label: "Made-up spectra with a pair at rest (median of 11)"
        style: line
        points:
          [[-42, -153.9], [-36, -127], [-30, -106.6], [-24, -78.4], [-18, -57.5], [-12, -27.7], [-6, -8], [0, 0],
           [6, -1.4], [12, -6.6], [18, -19.6], [24, -36.6], [30, -56], [36, -74.6], [42, -91.4], [48, -114.5],
           [54, -131.5], [60, -146.3], [66, -155.5]]
---

## Findings

**The link holds. The brighter eclipsing star is visible in Gaia's spectra of the red giant, and it swings against the giant on the same 418-day orbit.** The entry asked for this test. Its own try at it depended on which model spectrum was used. Ours does not.

| | Entry | This check |
|---|---|---|
| Faint star in 36 Gaia spectra | weak signal, score 8.1 (8.1² = 65) | **gain 328 in chi-squared; 52 at most in 40 made-up sets without it** |
| Its swing in the 2.53-day orbit | 43.8 ± 8.4 km/s from spectra, 53 expected | **50 ± 6 km/s** |
| The pair's swing in the 418-day orbit | expected 24.8 km/s against the giant | **18.8 ± 6.5 km/s against the giant** |
| Pair at rest next to a moving giant | not ruled out on its own | **worse by 46; 11 at most when we made such spectra** |
| Mean speed | the giant: −14.0 km/s | **−18.5 ± 4 km/s** |
| Share of the light | 8.6% (from its fit) | 6.1 ± 0.9% at 850 nm |

Errors are at 1 sigma, from drawing the dates again at random.

The giant gives about 94% of the light and its lines hide those of the faint star. The entry removed the giant with model steps. We left the giant's spectrum completely free, and also its speed and line depth on each date. The faint star is a real star observed by Gaia, moved along the orbit. The time of the eclipses comes from the entry; the 418-day orbit comes from Gaia.

The pair weighs 1.5 times as much as the giant by these speeds alone (range 1.1 to 2.3). The entry has 1.14. So the masses agree, but our error is too large to improve them.

## Controls

- **Other star types.** We used five star types from F2 to G2 and three rates of spin. All 15 versions give a swing of 17 to 19.5 km/s for the pair.
- **Blind turn of the 2.53-day orbit.** We moved the phase through a full turn in 12 steps. The best phase is the one from the eclipses. At the opposite phase the signal is gone.
- **Blind turn of the 418-day orbit.** The best phase is the one from Gaia. At nearly all other phases the fit does no better than with a pair at rest.
- **Made-up spectra.** We dealt the real noise out to other dates and planted a faint star, 40 sets each. A pair at rest came back as −1 ± 4 km/s, and a pair at 24.8 came back as 24 ± 5. With another star type planted it was 23 ± 5.
- **Redrawn dates.** In 120 redraws the swing of the pair was never zero or below. The middle 95% is 7 to 30 km/s.

## Tests that did not settle anything

- **Exact shape of the orbit.** The entry lists a second orbit that fits the eclipse clock, with an eccentricity of 0.83. With its size and date left free, the spectra fit it nearly as well as Gaia's shape (318 against 320). But that orbit has the same 418 days too. So it is a question about the shape and not about the link.

## Limits

- The two halves of the data give 11 and 32 km/s for the pair. With such errors that can be chance, but it shows that one half alone is not enough.
- With only the 27 spectra that Gaia marks as clean, the swing of the pair is 25 km/s.
- No single date gives a secure speed of the faint star. The result comes from all dates together.
- We did not time the eclipses again, and we did not check the late secondary eclipses that the entry reports.
- A pair that moves against the giant in 418 days could only be unrelated by a far-fetched chance. We did not put a number on that.

## Next steps

- Two or three high-resolution spectra around the giant's closest approach would measure the pair's swing much better, and so weigh the giant.
- "May be the companion" can become "is the companion".
