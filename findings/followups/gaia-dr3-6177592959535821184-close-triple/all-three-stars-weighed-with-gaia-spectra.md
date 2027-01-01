---
parent: gaia-dr3-6177592959535821184-close-triple
id: all-three-stars-weighed-with-gaia-spectra
title: "Gaia spectra show all three stars of this tight triple: about 1.18, 0.94 and 0.82 Suns"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "54 Gaia DR4 spectra, fitted together, show all three stars moving as the model of the entry says. This sets the scale and gives the masses: about 1.18, 0.94 and 0.82 Suns. The brightness at the distance from Gaia agrees."
reproduce:
  command: cd findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/chart.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/nb.py
      label: "Three-body program"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/nb.txt
      label: "Its output, against the published times"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/rv3.py
      label: "Fits three stars to all spectra"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/rv3.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/rvctl.py
      label: "Ranges and controls"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/c_boot.txt
      label: "Ranges, masses"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/c_boot4.txt
      label: "Ranges, separate scales"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/c_part.txt
      label: "Parts of the data"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/c_clock.txt
      label: "Moved dates"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/c_shuf.txt
      label: "Shuffled dates"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/c_sim.txt
      label: "Made-up spectra"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/clock.py
      label: "Sun correction"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/tess3.py
      label: "Own TESS eclipse times"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/tess3.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/bright.py
      label: "Brightness and distance, coming eclipses"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/bright.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/plot.py
      label: "Speeds in groups of dates"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/plot.txt
      label: "Its output"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/p_a.csv
      label: "Plot: star A"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/p_b.csv
      label: "Plot: star B"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/p_c.csv
      label: "Plot: star C"
    - path: findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/p_line.csv
      label: "Plot: perfect match"
  data_inputs: "Model and eclipse times of the entry, Gaia DR4 RVS spectra (ESA), TESS cutouts (MAST), 2MASS"
evidence:
  - label: "Masses"
    value: "1.18 (1.04 to 1.34), 0.94 (0.83 to 1.07), 0.82 (0.73 to 0.94) Suns"
  - label: "Radii"
    value: "1.46, 0.91 and 0.78 Suns"
  - label: "Scale against the 2-Sun guess"
    value: "1.020 (0.978 to 1.064)"
  - label: "Misfit of the spectra"
    value: "32605.5; 33034 or more with shuffled dates"
  - label: "Distance"
    value: "680 to 730 pc expected, 755 from Gaia"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr3-6177592959535821184-close-triple/code/all-three-stars-weighed-with-gaia-spectra/chart.csv", "x": "x", "y": ["s1", "s2", "s3"], "line": ["s4"]}
    mode: "scatter"
    x_label: "Speed expected from the model (km/s)"
    y_label: "Measured speed (km/s)"
    series:
      - label: "Star A"
        style: points
        points:
          [[-83.7, -92.31], [-69.65, -69.26], [-67.5, -64.98], [-65.65, -63.79], [-63.26, -62.98], [-60.3, -56.74], [-56.46, -56.37], [-53.97, -52.5],
           [-52.95, -52.1], [-48.19, -44.01], [-43.91, -45.68], [-36.81, -45.33], [-31.72, -22.66], [-25.01, -26.28], [-12.24, -13.7], [11.35, 8.99],
           [31.73, 28.46], [41.67, 40.81]]
      - label: "Star B"
        style: points
        points:
          [[-69.72, -58.44], [-27.46, -23.85], [4.16, 10.33], [17.43, 32.07], [29.34, 40.7], [39.31, 44.58], [41.83, 28.66]]
      - label: "Star C"
        style: points
        points:
          [[-71.61, -67.96], [-48.01, -51.71], [-43.57, -45.86], [-36.74, -51.87], [-31.71, -21.55], [11.18, 13.44]]
      - label: "Perfect match"
        style: line
        points:
          [[-110, -110], [60, 60]]
---

## Findings

**Gaia's spectra show all three stars of this tight triple, and they move just as the entry's model says. This gives the masses that the entry could not: about 1.18, 0.94 and 0.82 Suns. The brightness of the system at Gaia's distance fits these masses too.**

| Star | Mass (Suns) | 95% range | Radius (Suns) | 95% range |
|---|---|---|---|---|
| A | 1.18 | 1.04 to 1.34 | 1.46 | 1.40 to 1.53 |
| B | 0.94 | 0.83 to 1.07 | 0.91 | 0.88 to 0.95 |
| C (the outer star) | 0.82 | 0.73 to 0.94 | 0.78 | 0.75 to 0.82 |

A and B together have 2.12 Suns (1.87 to 2.41). The entry had assumed 2.0 as a placeholder.

### How it works

Eclipses give the shape of the orbits, but not their true size. Speeds give the size. The entry's model tells how fast each star moves at each moment, except for one common scale. So we need only one number from the spectra. The masses grow with its third power.

Gaia DR4 has 54 spectra of this star. Each is weak (about 7 times the noise per point), so we fitted all of them at once, with three sets of calcium lines.

| Model | Misfit (lower is better) |
|---|---|
| **Three moving stars, one scale** | **32605.5** |
| Three moving stars, four separate scales | 32605.3 |
| Without star C | 32622 |
| Only star A | 32742 |
| No motion | 33100 |

The best scale is 1.020 (0.978 to 1.064).

### The model passes tests it did not have to pass

- **The scales agree.** When each star may have its own scale, the fit does not get better. Star A around B gives 1.01 (0.95 to 1.07), B gives 1.11 (0.87 to 1.39), the pair around C gives 0.92 (0.74 to 1.23), and C gives 1.05 (0.66 to 1.23).
- **The light agrees.** In the spectra, B gives 18% and C gives 12% of the lines. The entry's light model has 20% and 11%.
- **Each star is on its path.** We measured the speeds in groups of dates and compared them with the model (see the plot). The slopes are 0.98 for A, 0.92 for B and 1.02 for C, where 1 is perfect.
- **The brightness agrees.** Stars with these masses and sizes should be 680 to 730 parsecs away. Gaia says 755. Gaia's distance would be met exactly with a pair of 2.2 to 2.3 Suns, which is inside our range.

Stars B and C have normal sizes for their masses. Star A is 20% larger than a young star of its mass, so it is probably several billion years old.

## Controls

| Test | Result |
|---|---|
| 36 random orders of the dates | misfit 33034 at best |
| Dates moved by 1 to 39 days | misfit 32671 or more |
| Speeds upside down | misfit 32787 |
| Even dates, odd dates | scale 1.04, 1.01 |
| First half, second half | scale 0.99, 1.02 |
| Narrow lines for B and C | scale 1.01 |
| Made-up spectra with scale 0.85 | 0.854 ± 0.012 |
| Made-up spectra with scale 1.15 | 1.147 ± 0.012 |

### The model and the eclipses, checked again

- We wrote our own program for three stars that pull on each other and started it with the entry's numbers. It gives all 16 eclipse times of the entry within 3 minutes, and the main ones within 1.3 minutes.
- We made new light curves from the raw TESS images, with our own sun correction. Our 11 main eclipses are within 1.4 minutes of the model. The three clear extra eclipses are within 1, 0.3 and 7 minutes, with errors of 2 to 4 minutes.

## Tests that did not settle anything

- From the spectra alone, the mass ratios are weak: B/A is 0.73 (0.56 to 0.97) and C/pair is 0.35 (0.24 to 0.58). The entry has 0.80 and 0.39, so they agree, but the entry's values are much better.
- Extra eclipses less than 1% deep are too faint in our light curves to time them.

## Limits

- Our masses use the entry's model for the orbits and the mass ratios. If that model were wrong, they would be wrong too. Our ranges do not include its own errors.
- The line shapes are simple, and the same for all three stars apart from their width. The width of star B is poorly known.
- Gaia's given errors are too large by a factor of about 1.5. We used the real scatter in our made-up data.
- For the brightness we assumed a small amount of dust (0.16 mag).
- We did not fit the light and the spectra together. That would be the best next step.

## Next steps

- Larger telescopes could separate the three sets of lines and bring the masses to about 1%.
- The next main eclipses are on 6 January 2027 at 13:50 (A hidden), 13 January at 19:17 (B hidden) and 20 January at 22:12 (A hidden).
- Our program also gives the two extra eclipses that the entry foretells: 16 July 2027 at 12:39 and 23 August at 08:17. All times are in the sun's frame.
