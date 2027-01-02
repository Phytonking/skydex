---
parent: toi-3908-eclipses-tilting-into-view
id: both-small-stars-seen-in-gaia-spectra
title: "TOI-3908: both small stars of the hidden pair are seen in Gaia spectra, moving as predicted"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The hidden pair is real. In 59 Gaia spectra two small stars move in opposite directions by 80 and 88 km/s every 2.936 days, as the entry predicted. The spectra alone find this period. The dips of TOI-3908 are eclipses of these two stars and not a planet."
reproduce:
  command: cd findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/chart.csv
      label: The numbers in the chart
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/run.sh
      label: "Runs every test"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/tap.py
      label: "Gaia archive query"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/tpl.py
      label: "Template stars"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/spectra.py
      label: "Reads the spectra"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/faint.py
      label: "Setup: free spectrum of the bright star, orbits"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/faint.txt
      label: "Output, list of spectra"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/three.py
      label: "Three stars at once"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/pair.py
      label: "Two equal red dwarfs on the predicted track"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/pair.txt
      label: "Output"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/errs.py
      label: "Swings, masses, redrawn dates, star types"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/errsa.txt
      label: "Output, star types and halves"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/errsb.txt
      label: "Output, redrawn dates"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/ctrl.py
      label: "Turned phases, rival orbit, made-up spectra"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/ctrl.txt
      label: "Output"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/scan.py
      label: "Blind period search, chart data"
    - path: findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/scan.txt
      label: "Output"
  data_inputs: "Gaia DR4 single spectra and speeds of source 1500746446072739200 and of red dwarf template stars (ESA); Gaia DR4 orbit (nss_two_body_orbit); period and time of the dips from the entry"
evidence:
  - label: "Two small stars in the spectra"
    value: "gain 139 in chi-squared; 21 at most in 30 made-up sets without them"
  - label: "Swings in 2.936 days"
    value: "80 +- 9 and 88 +- 10 km/s, opposite; about 80 predicted"
  - label: "Period from the spectra alone"
    value: "2.93615 days, best of 5,564 tried; the TESS dips give 2.93616"
  - label: "One star on a 1.468-day orbit"
    value: "gain 8 at most: out"
  - label: "Pair against the bright star in 248 days"
    value: "25 +- 5 km/s; a pair at rest is worse by 42"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/toi-3908-eclipses-tilting-into-view/code/both-small-stars-seen-in-gaia-spectra/chart.csv", "x": "x", "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Swing of the two small stars, in opposite directions (km/s)"
    y_label: "Gain in chi-squared over no pair"
    series:
      - label: "Real spectra"
        style: line
        points:
          [[0, 0.7], [5, 0.9], [10, 1.4], [15, 2.4], [20, 4.1], [25, 6.6], [30, 10.1], [35, 15.1],
           [40, 22.1], [45, 31.9], [50, 44.3], [55, 58.6], [65, 89.4], [70, 104.1], [75, 116.6], [80, 125.6],
           [85, 129.8], [90, 128.4], [95, 122.4], [100, 113.2], [110, 91.7], [115, 81.4], [120, 72], [125, 63.5],
           [130, 55.7], [135, 48.6], [140, 42.3], [145, 36.6], [150, 31.6], [155, 27.4], [160, 23.6]]
      - label: "Highest of 30 made-up sets without a pair"
        style: line
        points:
          [[0, 5.4], [5, 5.2], [10, 5.3], [15, 5.3], [20, 5.2], [25, 5], [30, 4.6], [35, 5.6],
           [40, 7.8], [45, 9.9], [50, 11.4], [55, 12.3], [60, 12.5], [65, 12.5], [70, 12.1], [75, 11.3],
           [80, 10.2], [85, 8.8], [90, 7.3], [95, 5.7], [100, 4.4], [105, 3.2], [110, 4.2], [115, 5.1],
           [125, 6.3], [130, 6.8], [135, 7.5], [145, 8.7], [150, 8.9], [155, 8.8], [160, 8.4]]
---

## Findings

**The hidden pair is real. Both small stars show up in Gaia's spectra of TOI-3908, moving in opposite directions every 2.936 days, as the entry predicted. So the dips are eclipses of two small stars and not a planet.** The entry named this as the test that would settle it, with new infrared spectra. Gaia DR4 already has 59 spectra, and together they are enough.

| | Entry (prediction) | This check |
|---|---|---|
| Two small stars in the spectra | not seen yet | **seen; gain 139 in chi-squared, 21 at most in 30 made-up sets without them** |
| Swing of each in 2.936 days | about 80 km/s | **80 ± 9 and 88 ± 10 km/s, in opposite directions** |
| True period | 2.936 days, from two alike stars taking turns | **2.9362 days, found from the spectra alone** |
| Swing of the pair in 248 days | against the bright star (about 20 km/s by the entry's masses) | **25 ± 5 km/s, against the bright star** |
| Mass of each small star | about 0.6 suns | 0.74 (0.61 to 0.97) and 0.67 (0.52 to 0.88) |
| Share of the light | 11% for both | about 20% for both at 850 nm, where red stars count for more |

Errors and ranges are the middle 68% when we draw the dates again at random.

How it works: the bright star's spectrum is left completely free and moves on Gaia's 248-day orbit. The two small stars are a real red dwarf observed by Gaia, used twice. The phase comes from the TESS dips. At the track that the entry predicts, with nothing tuned, the gain is already 115 to 136. At most 11 came out there in the made-up sets without a pair.

## Controls

- **Period without the dips.** We tried 5,564 periods from 1.2 to 8 days with the phase free. The best of all is 2.9365 days (gain 119; the next one has 101). A finer search gives 2.93615 days. The TESS dips give 2.93616.
- **One star with the short period.** If only one star moved, in 1.468 days, the gain would be 8 at most. So the short period is out.
- **Phase.** The gain is highest at the phase of the dips (128). A tenth of a turn away it is at most 46, and between 0.15 and 0.3 of a turn it is zero.
- **248-day orbit.** A pair at rest fits worse by 42. A pair that moves with the bright star fits worse by 94.
- **Two stars, not one.** The second star adds 50 to the best fit with one.
- **Made-up spectra.** We dealt the real leftovers out to other dates, 30 sets with a planted pair and 30 without. A planted pair with 78.5 km/s came back with 76 ± 9 and 77 ± 7.
- **Other star types.** Six choices of type and spin for the small stars, from G8 to M2, give 79 to 84 km/s for one and 84 to 90 for the other. Both halves of the data show the pair on their own: 87 and 88 km/s in the first half, 78 and 103 in the second.

## Tests that did not settle anything

- **Mass of the bright star.** The speeds alone give 1.6 suns, with a range from 1.1 to 2.3. The entry uses 0.95. Our error is too large to test it.
- **Are the two stars alike?** One looks a bit brighter than the other (13 ± 2% against 9 ± 2%). That is not enough to say that they differ.

## Limits

- The swings are 8 km/s or more uncertain, so the masses are rough.
- No single spectrum shows the small stars. The result comes from all 59 together.
- We took the period of the dips, the dates and the 248-day orbit as given, and did not measure the dips again. We did not test the growth of the dips, the tilt or the forecast.

## Next steps

- One good dip in red light in 2027 will test the forecast of nearly 8%.
- Two or three spectra of high quality at a quarter of the 2.936-day orbit would give the masses to a few percent.
- TOI-3908.01 can be marked as a false alarm: the source of the dips is now seen.
