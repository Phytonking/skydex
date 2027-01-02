---
parent: compact-triples-gaia-dr4-eclipse-timing
id: tyc-7755-all-three-stars-seen
title: "TYC 7755-1138-1: all three stars are seen in Gaia spectra, and the eclipsing pair moves against the bright star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "TYC 7755-1138-1 is a triple. In 24 Gaia spectra the lines of all three stars are found. The eclipsing pair swings against the bright star in 283 days by 15.6 +- 4 km/s. A pair at rest is ruled out. No eclipse times are needed for this. The other two systems were not tested."
reproduce:
  command: cd findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/chart.csv
      label: The numbers in the chart
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/run.sh
      label: "Runs every test"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/tap.py
      label: "Gaia archive query"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/tpl.py
      label: "Template stars"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/spectra.py
      label: "Reads the spectra"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/faint.py
      label: "Free spectrum of the bright star plus a faint star"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/faint.txt
      label: "Output, list of spectra"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/grid.py
      label: "Speed and depth of the bright star free on each date"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/fast.py
      label: "Swing maps of star A for ten star types"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/fast.txt
      label: "Output"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/three.py
      label: "All three stars at once"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/three.txt
      label: "Output"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/errors3.py
      label: "Redrawn dates, star types, halves, masses"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/errors3a.txt
      label: "Output, star types and halves"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/errors3b.txt
      label: "Output, redrawn dates"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/ctrl3.py
      label: "Blind phases and made-up spectra"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/ctrl3.txt
      label: "Output"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/prof3.py
      label: "Chart data"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/prof3.txt
      label: "Output"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/rave.py
      label: "Single speeds and the RAVE speed of 2005"
    - path: findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/rave.txt
      label: "Output"
  data_inputs: "Gaia DR4 single spectra and speeds of source 3460522568491270784 and of ten template stars (ESA); Gaia DR4 orbit (nss_two_body_orbit); eclipse period and time from the entry; RAVE DR6 speed (VizieR III/283)"
evidence:
  - label: "Brighter eclipsing star"
    value: "gain 1184 in chi-squared, 25% of the light, swing 104 +- 3 km/s in 1.28 days"
  - label: "Fainter eclipsing star"
    value: "gain 55; 14 at most in 45 made-up sets without it"
  - label: "Swing of the pair in 283 days"
    value: "15.6 +- 4 km/s, against the bright star (29.9 +- 1.8)"
  - label: "Pair at rest"
    value: "worse by 50 in chi-squared; 10 at most in 45 made-up sets with a pair at rest"
  - label: "Masses from the swings"
    value: "pair 1.8 (1.5 to 2.2), bright star 0.95 (0.6 to 1.3) suns; the entry has 1.6 and 1.2"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/compact-triples-gaia-dr4-eclipse-timing/code/tyc-7755-all-three-stars-seen/chart.csv", "x": "x", "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Swing of the pair against the bright star (km/s)"
    y_label: "Gain in chi-squared over a pair at rest"
    series:
      - label: "Real spectra"
        style: line
        points:
          [[-8, -62.4], [-4, -28.3], [0, 0], [4, 22.4], [8, 37.8], [12, 47.6], [16, 50.2], [20, 46.5],
           [24, 36.9], [28, 21.5], [32, 1], [36, -23.9], [40, -52.4]]
      - label: "Made-up spectra with a pair at rest (median of 14)"
        style: line
        points:
          [[-8, -18.6], [-4, -4.6], [0, 0], [4, -4.4], [8, -16.4], [12, -35.3], [16, -60.2], [20, -90.4],
           [28, -156.9], [32, -192.3], [36, -230.6], [40, -269.6]]
---

## Findings

**TYC 7755-1138-1 holds up as a compact triple. All three stars are visible in Gaia's spectra. The eclipsing pair swings against the bright star in the 283-day orbit, as the entry says.** This uses no eclipse times, so it does not lean on TESS sectors 63 and 64. We tested only this one of the entry's three systems.

We call the bright star C and the two eclipsing stars A and B. The entry asked for spectra that separate them. Gaia DR4 already has 24, and together they are enough.

| | Entry | This check |
|---|---|---|
| Star A of the pair | not seen | **seen, gain 1184 in chi-squared, about 25% of the light at 850 nm** |
| Star B of the pair | not seen | **seen, gain 55 (14 at most in 45 made-up sets without it), about 5% of the light** |
| Swing of C in 283 days | 25.6 km/s (Gaia, blended lines) | **29.9 ± 1.8 km/s** |
| Swing of the pair in 283 days, against C | 21 ± 6 km/s (our reading of its timing size −2.17 ± 0.6) | **15.6 ± 4 km/s, against C** |
| Swing of A in 1.28 days | – | 104 ± 3 km/s |
| Swing of B in 1.28 days | – | about 137 km/s (82 to 166) |
| Mass of C | about 1.2 suns | 0.95 (0.6 to 1.3) |
| Mass of the pair | about 1.6 suns | 1.8 (1.5 to 2.2) |

Ranges are the middle 68% when we draw the dates again at random.

With the pair at rest the fit is worse by 50 in chi-squared. In 45 made-up sets with a pair at rest, a moving pair gained 10 at most. If the pair moved along with C, the fit would be worse by 370.

The timing size that follows from our swing is 1.6 ± 0.4. The entry measured 2.17 ± 0.6 and expected 2.03 from Gaia's masses. So the two methods agree in direction and, within the errors, in size.

How it works: C's spectrum is left completely free, and it moves on Gaia's 283-day orbit. A and B are real stars observed by Gaia, moved along the 1.28-day orbit. The phase comes from the entry's eclipse times.

## Controls

- **Blind turn of the 1.28-day orbit.** The gain of A is highest at the phase of the eclipses (1182). A twelfth of a turn away it is at most 459, and at the opposite phase there is nothing. B also peaks at the phase of the eclipses, on the opposite side from A.
- **Blind turn of the 283-day orbit.** The pair's motion fits best at Gaia's phase. Over half of the turn it does no better than a pair at rest.
- **Made-up spectra.** We dealt the real leftovers out to other dates and planted the stars, 45 sets each. A swing of 15.6 km/s came back as 15.6 ± 2.7, and a pair at rest as −0.4 ± 2.5.
- **Other star types.** Twelve choices of type and spin for A and B give 14 to 16 km/s for the pair and 124 to 141 for B.
- **Redrawn dates.** In 100 redraws the pair's swing was never below 6.9 km/s.

## Tests that did not settle anything

- **The RAVE speed of 2005.** The entry found it 5 to 15 km/s off the orbit. It still is: RAVE has −52 ± 3 km/s and our orbit gives −66. Gaia's own single speeds seem to lean towards star A by up to a few km/s, though a random phase does nearly as well in some tries. That explains only 3 km/s of the gap. RAVE's sharpness is lower, so the pull may be stronger there, but we did not test this.
- **The size of the orbit on the sky.** With our best swings, C's 70% of the light would make the light centre move at 16 km/s. Gaia's sky orbit gives 9.6. A swing of the pair near 20 km/s and a smaller share for C would remove most of this. 20 km/s costs only 3.7 in chi-squared.

## Limits

- B is weak. Its swing is uncertain, and so are the masses that use it.
- The two halves of the data give 18 and 10 km/s for the pair.
- In the made-up spectra the swing of C was held at 30 km/s.
- The light shares assume lines as deep as in the template stars.
- We took the shape of the 283-day orbit from Gaia. With Gaia's other orbit for this star, the one from speeds, the pair's swing is 15.5 km/s, but the fit is worse by 28.
- We did not measure the eclipses again, and we did not test V572 Lyr or WISE J211609.7+485954.

## Next steps

- Two or three high-resolution spectra near the extremes of the 283-day orbit, at a quarter or three quarters of the 1.28-day orbit, would show all three stars at once and give good masses.
- For this system, "candidate" can be dropped.
