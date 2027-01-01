---
parent: hd-44596-companion-likely-two-stars
id: two-stars-found-with-a-five-day-orbit
title: "HD 44596: the companion is two stars, and they circle each other every 5.065 days"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Gaia DR4 spectra show the light of both stars in the companion. They circle each other every 5.065 days and weigh about 1.17 and 0.88 Suns. One gives 14% of the light, the other 5%. A white dwarf in place of the fainter star fits much worse."
reproduce:
  command: cd findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/chart.csv
      label: The numbers in the chart
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/tap.py
      label: "Gaia archive query"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/tpl.py
      label: "Template stars"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/sp.py
      label: "Reads the spectra"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/sep.py
      label: "Free spectrum of the pulsating star"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/second.py
      label: "Adds a second star"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/inner.py
      label: "Blind search of the inner orbit"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/inner.txt
      label: "Output"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/fine.py
      label: "First fit"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/checks.py
      label: "Other swings, orbits, templates, halves"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/ca.txt
      label: "Output: swings, orbits, halves"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/cb.txt
      label: "Output: templates"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/orb.py
      label: "Pulse orbit from the delays"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/orb.txt
      label: "Output"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/fast.py
      label: "Final fit"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/fast.csv
      label: "Final fit, halves and redrawn sets"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/mass.py
      label: "Masses"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/mass.txt
      label: "Output"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/alt.py
      label: "Companion as one star"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/alt.txt
      label: "Output"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/rival.py
      label: "One star with a dark partner"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/rival.txt
      label: "Output"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/alias.py
      label: "Other inner periods"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/alias.txt
      label: "Output"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/plant.py
      label: "Made-up spectra"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/plant.txt
      label: "Output"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/visits.py
      label: "Speeds visit by visit"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/visits.txt
      label: "Output"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/c_a.csv
      label: "Plot: brighter star"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/c_b.csv
      label: "Plot: fainter star"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/c_ma.csv
      label: "Plot: orbit, brighter star"
    - path: findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/c_mb.csv
      label: "Plot: orbit, fainter star"
  data_inputs: "Gaia DR4 single spectra of HD 44596 (33 visits) and of six template stars (ESA); pulse delays from the entry"
evidence:
  - label: "Inner orbit"
    value: "5.065 days, round"
  - label: "The two stars"
    value: "1.17 (1.12 to 1.20) and 0.88 (0.80 to 0.93) Suns, for a pulsating star of 1.59"
  - label: "Share of the light in the spectra"
    value: "14.2 +- 0.6% and 5.2 +- 0.5%"
  - label: "Visits where the brighter one is at the predicted speed"
    value: "33 of 33 (5 by luck)"
  - label: "One star with a dark partner"
    value: "worse by 148 in chi-squared"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/hd-44596-companion-likely-two-stars/code/two-stars-found-with-a-five-day-orbit/chart.csv", "x": "x", "y": ["s3", "s4"], "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Turn of the inner orbit"
    y_label: "Speed around the centre of the pair (km/s)"
    series:
      - label: "Brighter star, 33 visits"
        style: points
        points:
          [[0.9188, 56], [0.0624, 64], [0.4502, -68], [0.5531, -54], [0.1535, 44], [0.9547, 58], [0.6323, -38], [0.1874, 20],
           [0.3305, -30], [0.0239, 66], [0.5359, -60], [0.2154, 22], [0.0023, 58], [0.3023, -26], [0.6808, -20], [0.8474, 40],
           [0.7071, -20], [0.1204, 56], [0.135, 44], [0.7142, -14], [0.7162, -18], [0.6712, -28], [0.5163, -52], [0.3523, -38],
           [0.3884, -50], [0.0168, 54], [0.7867, 22], [0.3479, -36], [0.3625, -44], [0.2545, -6], [0.2691, -10], [0.2231, 8],
           [0.2377, 4]]
      - label: "Fainter star, 33 visits"
        style: points
        points:
          [[0.9188, -128], [0.0624, -70], [0.4502, 76], [0.5531, 114], [0.1535, -58], [0.9547, -92], [0.6323, 28], [0.1874, -24],
           [0.3305, 38], [0.0239, 40], [0.5359, 78], [0.2154, 26], [0.0023, -78], [0.3023, 30], [0.6808, 36], [0.8474, -54],
           [0.7071, 8], [0.1204, 60], [0.135, -70], [0.7142, 20], [0.7162, -78], [0.6712, 32], [0.5163, 104], [0.3523, 14],
           [0.3884, 72], [0.0168, -114], [0.7867, -12], [0.3479, 50], [0.3625, 112], [0.2545, -8], [0.2691, -16], [0.2231, -12],
           [0.2377, -8]]
      - label: "Orbit, brighter star"
        style: line
        points:
          [[0, 63.2], [0.0167, 63.4], [0.0333, 62.9], [0.05, 61.7], [0.0667, 59.8], [0.0833, 57.1], [0.1, 53.8], [0.1167, 49.7],
           [0.1333, 45.1], [0.15, 39.8], [0.1667, 34.1], [0.1833, 27.8], [0.2, 21.2], [0.2167, 14.3], [0.2833, -14.3], [0.3, -21.2],
           [0.3167, -27.8], [0.3333, -34.1], [0.35, -39.8], [0.3667, -45.1], [0.3833, -49.7], [0.4, -53.8], [0.4167, -57.1], [0.4333, -59.8],
           [0.45, -61.7], [0.4667, -62.9], [0.4833, -63.4], [0.5, -63.2], [0.5167, -62.4], [0.5333, -60.8], [0.55, -58.6], [0.5667, -55.9],
           [0.5833, -52.6], [0.6, -48.8], [0.6167, -44.6], [0.6333, -39.9], [0.65, -34.9], [0.6667, -29.5], [0.6833, -23.9], [0.7, -18.1],
           [0.7167, -12.2], [0.7833, 12.2], [0.8, 18.1], [0.8167, 23.9], [0.8333, 29.5], [0.85, 34.9], [0.8667, 39.9], [0.8833, 44.6],
           [0.9, 48.8], [0.9167, 52.6], [0.9333, 55.9], [0.95, 58.6], [0.9667, 60.8], [0.9833, 62.4], [1, 63.2]]
      - label: "Orbit, fainter star"
        style: line
        points:
          [[0, -83.9], [0.0167, -84.2], [0.0333, -83.5], [0.05, -81.9], [0.0667, -79.3], [0.0833, -75.8], [0.1, -71.3], [0.1167, -66],
           [0.1333, -59.8], [0.15, -52.9], [0.1667, -45.2], [0.1833, -36.9], [0.2, -28.1], [0.2167, -19], [0.2833, 19], [0.3, 28.1],
           [0.3167, 36.9], [0.3333, 45.2], [0.35, 52.9], [0.3667, 59.8], [0.3833, 66], [0.4, 71.3], [0.4167, 75.8], [0.4333, 79.3],
           [0.45, 81.9], [0.4667, 83.5], [0.4833, 84.2], [0.5, 83.9], [0.5167, 82.7], [0.5333, 80.7], [0.55, 77.8], [0.5667, 74.2],
           [0.5833, 69.8], [0.6, 64.8], [0.6167, 59.1], [0.6333, 52.9], [0.65, 46.3], [0.6667, 39.2], [0.6833, 31.8], [0.7, 24.1],
           [0.7167, 16.2], [0.7833, -16.2], [0.8, -24.1], [0.8167, -31.8], [0.8333, -39.2], [0.85, -46.3], [0.8667, -52.9], [0.8833, -59.1],
           [0.9, -64.8], [0.9167, -69.8], [0.9333, -74.2], [0.95, -77.8], [0.9667, -80.7], [0.9833, -82.7], [1, -83.9]]
---

## Findings

**The entry is right: the companion is two stars. We found the light of both in Gaia's spectra. They circle each other every 5.065 days. So HD 44596 is a triple, with a close pair going round a pulsating star every 200 days.**

| | Entry | This check |
|---|---|---|
| Companion | 2.0 Suns (1.9 to 2.1) | 2.04 Suns (1.89 to 2.13) |
| Its make-up | two stars of about 1 Sun, or 1.2 Suns and a white dwarf of 0.8 | **1.17 (1.12 to 1.20) and 0.88 (0.80 to 0.93) Suns, both shining** |
| Share of the light | 16% (14 to 18), from the motion of the light | 14.2 ± 0.6% and 5.2 ± 0.5%, together 19%, from the spectra |
| Inner orbit | not known | **5.065 days**, close to round |

The masses assume 1.59 Suns for the pulsating star, as in the entry. Our share is for near-infrared light, where cooler stars count a little more.

### How we found them

Gaia DR4 publishes the spectrum from each of its 33 visits. The pulsating star turns fast, so its lines are wide. A star like the Sun has sharp lines. We left the spectrum of the pulsating star completely free and added real Gaia spectra of Sun-like stars. These moved opposite to it on the 200-day orbit, as the companion must.

One extra star alone explained little. Then we let the extra light split in two and searched all inner periods from 0.5 to 40 days. One stood out.

| What the companion is | Chi-squared | Worse by |
|---|---|---|
| **Two shining stars, 5.065 days** | **25698** | **0** |
| One star with a dark partner, 5.065 days | 25846 | 148 |
| One star, sharp or wide lines | 26781 | about 1080 |
| No light | 26845 | about 1150 |

There are 26619 data points. Gaia's errors are slightly too large, so we scaled them down. The last two rows are from a coarse grid.

We also measured the speeds one visit at a time, over a range of 340 km/s. The brighter star is within 25 km/s of the orbit in **33 of 33 visits**, where luck gives 5. The fainter one is there in 22 of 33. This is the chart.

### Why Gaia's own speed was too low

The entry noticed that the speed orbit from Gaia's spectra is too small: 26.9 km/s, while the pulses need about 34 to 35. It blamed light of the companion mixed into the lines. That is correct. With one star in the fit we get 25 km/s. With all three stars, and without using the pulses, we get **36.9 ± 4.3 km/s**.

The spectra alone also give the shape of the 200-day orbit: stretched by 0.60 ± 0.05. Gaia's positions give 0.58.

### The masses without a star model

The swings of both sides weigh the pulsating star directly. With the pulses and Gaia's tilt it has 1.54 Suns (1.21 to 1.65), and the pair has 1.98 (1.55 to 2.13). This agrees with the values from brightness, but it is less exact.

The inner orbit is tilted by about 73 degrees (68 to 84). The outer one is tilted by 112, which is 68 from the other side. So both may lie in one plane. Eclipses need about 83 degrees or more, and the entry saw none.

## Controls

- **Shuffled dates.** We repeated the blind search eight times with shuffled dates. The best score was 593. The real data reach 817, and 1312 once both stars may differ.
- **Halves.** Odd and even visits both give 5.065 days. So does the first half in time. The second half gives 5.064.
- **Other periods.** The second best, 4.69 days, comes from Gaia's 63-day rhythm. Fitted in full, it is worse by 544.
- **Made-up spectra without the fainter star.** In nine sets, noise gave a false one a gain of 8 at most. The real one gains 227 in the same test.
- **Made-up spectra with it.** In nine sets its share came back as 4.7 to 5.7%, for a planted 5.2%.
- **Templates.** Nine pairs of template spectra, from 4800 to 6550 K, give the same period. The swings change by 2 km/s for the brighter star and 4 for the fainter one.

## Tests that did not settle anything

- **How bright the two should be.** Normal stars of 1.14 and 0.86 Suns have a total absolute magnitude of 3.84. The entry measures about 3.7. This fits, but it is not a sharp test.
- **The fainter star visit by visit.** In 11 of 33 visits noise wins. Its orbit rests on all visits together.
- **The exact tilt between the two orbits.** We cannot tell 68 from 112 degrees for the inner orbit, and we do not know how it is turned on the sky.

## Limits

- All spectra come from Gaia. Each has only about 30 times more signal than noise.
- The ranges come from 15 redrawn sets of visits, so they are rough.
- Mass errors are linked. A heavier pulsating star makes the pair heavier too.
- We held the 200-day period at 200.5 days, between the published 200.3 and the entry's 200.9.
- Our first version of the final fit had an error in the date of the inner orbit. We found it because it disagreed with the earlier fit.

## Next steps

- One spectrum with high resolution should show the sharp lines of both stars. They are farthest apart, by about 150 km/s, twice every 5.065 days.
- Look for a slow change of the inner orbit. The pulsating star comes close every 200 days and should pull on the pair.
