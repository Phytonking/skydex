---
parent: tic-222878893
id: two-stars-weighed-with-gaia-spectra
title: "Gaia spectra show both stars of TIC 222878893: about 1.19 and 1.07 solar masses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "43 weak Gaia DR4 spectra, fitted together, show two stars moving at 44.6 and 49.7 km/s. With the eclipses this gives about 1.19 and 1.07 solar masses and an eccentricity of 0.386. Wrong clocks and shuffled dates fit much worse."
reproduce:
  command: cd findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/lc.py
      label: "Light curves from raw images"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/phot.py
      label: "Fits all eclipses"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/phot.txt
      label: "Its output"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/pboot.py
      label: "Ranges of the eclipse fit"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/pboot.txt
      label: "Its output"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/tess.py
      label: "Clock"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/lines.py
      label: "Reads the spectra, orbit shape"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/rv.py
      label: "Fits both stars to all spectra"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/rv.txt
      label: "Its output"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/rvboot.txt
      label: "Ranges of the speeds"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/rvctl.txt
      label: "Shuffled dates and made-up spectra"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/clock.py
      label: "Wrong clocks and periods, plot data"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/clock.txt
      label: "Its output"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/sep.py
      label: "Parts of the data"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/sep.txt
      label: "Its output"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/free.py
      label: "Free line shapes, first version"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/free.txt
      label: "Its output"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/free2.py
      label: "Free line shapes, final version"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/free2_real.txt
      label: "Real data"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/free2_sim.txt
      label: "Made-up data"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/extra.py
      label: "Masses, sizes, distance, next eclipses"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/extra.txt
      label: "Its output"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/groups.csv
      label: "Speeds in groups of dates"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/p_v1.csv
      label: "Plot: star 1"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/p_v2.csv
      label: "Plot: star 2"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/p_m1.csv
      label: "Plot: model 1"
    - path: findings/followups/tic-222878893/code/two-stars-weighed-with-gaia-spectra/p_m2.csv
      label: "Plot: model 2"
  data_inputs: "TESS cutouts (MAST), Gaia DR4 epoch photometry and RVS spectra (ESA), ZTF and ASAS-SN tables of the entry, 2MASS"
plot:
  mode: scatter
  x_label: "Place on the orbit (cos(angle + w) + e cos w)"
  y_label: "Speed along our line of sight (km/s)"
  series:
    - label: "Star 1"
      color: "#2563EB"
      style: points
      points:
        - [-0.667, -31.915]
        - [-0.618, -31.308]
        - [-0.499, -18.735]
        - [-0.437, -23.767]
        - [-0.349, -14.542]
        - [-0.261, -9.514]
        - [0.33, 11.133]
        - [1.059, 42.898]
        - [1.304, 56.409]
    - label: "Star 2"
      color: "#D97706"
      style: points
      points:
        - [-0.667, 32.006]
        - [-0.618, 31.061]
        - [-0.499, 27.469]
        - [-0.437, 21.649]
        - [-0.349, 22.472]
        - [-0.261, 9.826]
        - [0.33, -13.649]
        - [1.059, -52.958]
        - [1.304, -62.792]
    - label: "Orbit, star 1"
      color: "#2563EB"
      style: line
      points:
        - [-0.674, -30.687]
        - [-0.57, -26.016]
        - [-0.465, -21.345]
        - [-0.361, -16.673]
        - [-0.256, -12.002]
        - [-0.152, -7.33]
        - [-0.047, -2.659]
        - [0.057, 2.012]
        - [0.162, 6.684]
        - [0.266, 11.355]
        - [0.371, 16.027]
        - [0.475, 20.698]
        - [0.58, 25.369]
        - [0.685, 30.041]
        - [0.789, 34.712]
        - [0.894, 39.384]
        - [0.998, 44.055]
        - [1.103, 48.726]
        - [1.207, 53.398]
        - [1.312, 58.069]
    - label: "Orbit, star 2"
      color: "#D97706"
      style: line
      points:
        - [-0.674, 32.902]
        - [-0.57, 27.717]
        - [-0.465, 22.531]
        - [-0.361, 17.345]
        - [-0.256, 12.16]
        - [-0.152, 6.974]
        - [-0.047, 1.789]
        - [0.057, -3.397]
        - [0.162, -8.583]
        - [0.266, -13.768]
        - [0.371, -18.954]
        - [0.475, -24.14]
        - [0.58, -29.325]
        - [0.685, -34.511]
        - [0.789, -39.697]
        - [0.894, -44.882]
        - [0.998, -50.068]
        - [1.103, -55.254]
        - [1.207, -60.439]
        - [1.312, -65.625]
evidence:
  - label: "Masses"
    value: "1.19 (0.98 to 1.37) and 1.07 (0.91 to 1.23) Suns"
  - label: "Radii"
    value: "1.37 (1.24 to 1.49) and 1.22 (1.06 to 1.33) Suns"
  - label: "Eccentricity"
    value: "0.386 from eclipses, 0.387 from the spectra alone"
  - label: "Misfit of the spectra"
    value: "26314 with the right clock, 26541 or more with wrong clocks"
  - label: "Distance"
    value: "513 to 540 pc expected, 533 from the Gaia parallax"
---

## Findings

**This is a real pair of stars, and Gaia's spectra show both of them. We measured how fast each star moves and weighed them: about 1.19 and 1.07 times the Sun. The orbit is an ellipse with eccentricity 0.386. The entry had shown the eclipses and suggested an ellipse, but it had no masses and no orbit shape.**

| | Star 1 (hidden in the 11.5-hour eclipse) | Star 2 |
|---|---|---|
| Mass (Suns) | 1.19 (0.98 to 1.37) | 1.07 (0.91 to 1.23) |
| Radius (Suns) | 1.37 (1.24 to 1.49) | 1.22 (1.06 to 1.33) |
| Speed on the orbit, K (km/s) | 44.6 (41.5 to 47.2) | 49.7 (45.0 to 53.3) |

Ranges are 95%.

### The eclipses give the shape

We fitted two round stars to all eclipses at once: our own light from the raw TESS images, Gaia DR4, and the ZTF and ASAS-SN tables of the entry.

| Quantity | Value | 95% range |
|---|---|---|
| Period | 33.2779 days | 33.2778 to 33.2780 |
| Eccentricity | 0.386 | 0.373 to 0.403 |
| Direction of the ellipse (star 1) | −35.3° | −38.9 to −31.5 |
| Tilt | 89.6° | 89.5 to 89.7 |
| Distance between the stars (mean) | 57.3 solar radii | 54.5 to 59.8 |

One solution is far better than all others (misfit 2759, the next family 4357). The ranges come from 45 fits with redrawn data.

### The spectra give the speeds

Gaia DR4 has 43 usable spectra of this star. Each one is weak, with a signal of about 7 times the noise per point. We fitted all of them together: two sets of three calcium lines that move in opposite directions. The clock and the orbit shape came from the eclipses.

| Model | Misfit (lower is better) |
|---|---|
| **Two moving stars, right clock** | **26314** |
| No motion | 26595 |
| Clock moved by 0.1 to 0.9 of a cycle | 26541 to 26613 |
| 27 random orders of the dates | at best 26556 |
| Half, two thirds or double the period | 26562 to 26595 |
| Period 1% longer or shorter | 26580, 26591 |

Two results did not have to agree with the eclipses, but they do:

- We let the spectra choose the orbit shape by themselves. They give an eccentricity of 0.387 and a direction of −40.7°.
- Star 2 gives 42% of the line strength. That means it is 0.73 times as bright as star 1. The eclipses give 0.74 in Gaia light.

### The brightness fits too

Normal stars with these masses and our radii should have a colour of about 0.73. Gaia sees 1.17, so dust makes the pair redder and fainter, by about 0.84 mag. With that, the pair should be 540 parsecs away from its Gaia brightness and 513 from its infrared brightness (2MASS). Gaia's parallax gives 533.

Both stars are 7 to 9% larger than typical stars of their mass. That would fit stars which are no longer young, but it is within our errors.

## Controls

| Test | K1 | K2 (km/s) |
|---|---|---|
| Even dates | 45.6 | 49.4 |
| Odd dates | 42.9 | 50.5 |
| Only the line at 8500 Å | 46.9 | 49.5 |
| Only the line at 8544 Å | 44.1 | 52.1 |
| Only the line at 8664 Å | 44.9 | 46.7 |
| Each star has its own line strengths | 44.7 | 49.6 |
| 18 made-up data sets with 48 and 56 | 47.9 ± 0.9 | 56.5 ± 1.4 |

### A second method with free line shapes

We also solved for the two spectra without any assumed line shape.

- On made-up data with 44.7 and 49.6 it found 45.9 ± 2.5 and 49.5 ± 2.7 (5 sets). With 49 and 42 it found 50.1 ± 1.3 and 42.1 ± 2.8 (4 sets).
- On the real data it gives 50 and 51. Nine versions of the method gave 45 to 57 for star 1 and 49 to 52 for star 2.
- So star 2 agrees well. For star 1 this method prefers a higher speed, by about twice its own error. If that were right, both stars would be a little heavier and almost equal.

Our first version of this method gave 49 and 41.5. It took the brightness level of each spectrum from the first model and kept it fixed. When we let the level free, the speed of star 2 went back to 51. We do not use the first version.

## Limits

- The masses are only good to about 17% (95% range). Which star is heavier is likely but not certain: the mass ratio is 0.90, with a range of 0.79 to 1.03.
- In TESS, star 2 looks slightly brighter per area than star 1 (1.10). In Gaia it looks slightly fainter (0.92). Both cannot be right for simple stars. We suspect leftover sky or neighbour light in TESS.
- TESS saw the pair in only two sectors, so most of the shape comes from two complete eclipses.
- Gaia's given errors for the spectra are too large by a factor of about 1.6. We used the real scatter for our made-up data.
- The mass ranges combine two separate sets of redrawn fits. The spectral fits kept the orbit shape fixed.
- The dust estimate uses the normal colour of such stars and a standard dust law. The distance test is therefore not fully independent of the assumed star type.

## Next steps

- A few sharp spectra near the closest approach, when the lines are more than 100 km/s apart, would bring the masses to 1 or 2%.
- The next eclipses are on 21 January 2027 at 23:40 (star 2 hidden), 31 January at 21:30 (star 1 hidden) and 24 February at 06:20 UT, good to about 15 minutes.
