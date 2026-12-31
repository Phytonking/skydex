---
parent: tic-56155818
id: two-sun-like-stars-on-a-slightly-stretched-orbit
title: "TIC 56155818 looks like two Sun-like stars on a slightly stretched orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "New TESS light curves confirm the 9.7998-day cycle, and Gaia sees both eclipses on this star. The orbit has an eccentricity of about 0.07. Two stars of about one solar mass at 3.5 kpc match the eclipses, the colour and the Gaia distance."
reproduce:
  command: cd findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/lc.py
      label: "TESS light curves from raw images"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/lc.txt
      label: "Its output"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/orb.py
      label: "Orbit fit to TESS and Gaia"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/orb.txt
      label: "Its output"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/chk.py
      label: "Checks, eclipse times, neighbours, next eclipses"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/chk.txt
      label: "Its output"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/times.csv
      label: "44 eclipse times"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/stars.py
      label: "Which stars fit"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/stars.txt
      label: "Its output"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/plot.py
      label: "Plot data and control places"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/plot.txt
      label: "Its output"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/p_a.csv
      label: "Plot: eclipse A"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/p_b.csv
      label: "Plot: eclipse B"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/m_a.csv
      label: "Plot: orbit, A"
    - path: findings/followups/tic-56155818/code/two-sun-like-stars-on-a-slightly-stretched-orbit/m_b.csv
      label: "Plot: orbit, B"
  data_inputs: "TESS cutouts (MAST), Gaia DR4 (ESA), dwarf star table (E. Mamajek)"
plot:
  mode: scatter
  x_label: "Hours from the middle of the eclipse"
  y_label: "Light (1 = outside eclipses)"
  series:
    - label: "Eclipse A, TESS"
      color: "#2563EB"
      style: points
      points:
        - [-5.0, 0.987]
        - [-4.75, 1.0517]
        - [-4.5, 0.9945]
        - [-4.25, 0.9793]
        - [-4.0, 0.9814]
        - [-3.75, 1.0111]
        - [-3.5, 1.017]
        - [-3.25, 0.9788]
        - [-3.0, 1.0209]
        - [-2.75, 0.9942]
        - [-2.5, 0.9878]
        - [-2.25, 0.9337]
        - [-2.0, 0.9097]
        - [-1.75, 0.8844]
        - [-1.5, 0.8357]
        - [-1.25, 0.8043]
        - [-1.0, 0.7542]
        - [-0.75, 0.6993]
        - [-0.5, 0.664]
        - [-0.25, 0.6272]
        - [0.0, 0.6436]
        - [0.25, 0.6543]
        - [0.5, 0.693]
        - [0.75, 0.7051]
        - [1.0, 0.7554]
        - [1.25, 0.7916]
        - [1.5, 0.8436]
        - [1.75, 0.8794]
        - [2.0, 0.9141]
        - [2.25, 0.9482]
        - [2.5, 0.9722]
        - [2.75, 1.0018]
        - [3.0, 1.0038]
        - [3.25, 1.0066]
        - [3.5, 0.9894]
        - [3.75, 0.981]
        - [4.0, 1.0174]
        - [4.25, 0.9907]
        - [4.5, 1.0048]
        - [4.75, 0.9854]
        - [5.0, 0.9984]
    - label: "Eclipse B, TESS"
      color: "#D97706"
      style: points
      points:
        - [-5.0, 0.9774]
        - [-4.75, 1.0136]
        - [-4.5, 1.0128]
        - [-4.25, 0.9771]
        - [-4.0, 1.0102]
        - [-3.75, 1.0081]
        - [-3.5, 1.0349]
        - [-3.25, 0.9775]
        - [-3.0, 1.008]
        - [-2.75, 0.9583]
        - [-2.5, 0.9356]
        - [-2.25, 0.9294]
        - [-2.0, 0.8967]
        - [-1.75, 0.8793]
        - [-1.5, 0.8197]
        - [-1.25, 0.7976]
        - [-1.0, 0.7463]
        - [-0.75, 0.7193]
        - [-0.5, 0.6606]
        - [-0.25, 0.6953]
        - [0.0, 0.686]
        - [0.25, 0.6736]
        - [0.5, 0.7143]
        - [0.75, 0.7372]
        - [1.0, 0.7304]
        - [1.25, 0.8034]
        - [1.5, 0.8294]
        - [1.75, 0.8869]
        - [2.0, 0.8694]
        - [2.25, 0.9308]
        - [2.5, 0.9979]
        - [2.75, 0.9794]
        - [3.0, 1.0068]
        - [3.25, 1.0161]
        - [3.5, 0.9986]
        - [3.75, 1.0107]
        - [4.0, 1.0209]
        - [4.25, 1.016]
        - [4.5, 0.993]
        - [4.75, 1.0261]
        - [5.0, 1.0263]
    - label: "Orbit, eclipse A"
      color: "#0F766E"
      style: line
      points:
        - [-5.0, 1.0]
        - [-4.9, 1.0]
        - [-4.8, 1.0]
        - [-4.7, 1.0]
        - [-4.6, 1.0]
        - [-4.5, 1.0]
        - [-4.4, 1.0]
        - [-4.3, 1.0]
        - [-4.2, 1.0]
        - [-4.1, 1.0]
        - [-4.0, 1.0]
        - [-3.9, 1.0]
        - [-3.8, 1.0]
        - [-3.7, 1.0]
        - [-3.6, 1.0]
        - [-3.5, 1.0]
        - [-3.4, 1.0]
        - [-3.3, 1.0]
        - [-3.2, 1.0]
        - [-3.1, 1.0]
        - [-3.0, 1.0]
        - [-2.9, 1.0]
        - [-2.8, 0.9996]
        - [-2.7, 0.996]
        - [-2.6, 0.99]
        - [-2.5, 0.9822]
        - [-2.4, 0.9727]
        - [-2.3, 0.9619]
        - [-2.2, 0.9498]
        - [-2.1, 0.9366]
        - [-2.0, 0.9223]
        - [-1.9, 0.9072]
        - [-1.8, 0.8913]
        - [-1.7, 0.8747]
        - [-1.6, 0.8576]
        - [-1.5, 0.84]
        - [-1.4, 0.822]
        - [-1.3, 0.8039]
        - [-1.2, 0.7857]
        - [-1.1, 0.7675]
        - [-1.0, 0.7496]
        - [-0.9, 0.7322]
        - [-0.8, 0.7153]
        - [-0.7, 0.6993]
        - [-0.6, 0.6843]
        - [-0.5, 0.6708]
        - [-0.4, 0.6591]
        - [-0.3, 0.6494]
        - [-0.2, 0.6422]
        - [-0.1, 0.6377]
        - [-0.0, 0.6362]
        - [0.1, 0.6377]
        - [0.2, 0.6422]
        - [0.3, 0.6494]
        - [0.4, 0.6591]
        - [0.5, 0.6709]
        - [0.6, 0.6844]
        - [0.7, 0.6993]
        - [0.8, 0.7154]
        - [0.9, 0.7322]
        - [1.0, 0.7497]
        - [1.1, 0.7676]
        - [1.2, 0.7858]
        - [1.3, 0.804]
        - [1.4, 0.8221]
        - [1.5, 0.8401]
        - [1.6, 0.8577]
        - [1.7, 0.8748]
        - [1.8, 0.8914]
        - [1.9, 0.9073]
        - [2.0, 0.9224]
        - [2.1, 0.9367]
        - [2.2, 0.9499]
        - [2.3, 0.962]
        - [2.4, 0.9728]
        - [2.5, 0.9822]
        - [2.6, 0.99]
        - [2.7, 0.996]
        - [2.8, 0.9996]
        - [2.9, 1.0]
        - [3.0, 1.0]
        - [3.1, 1.0]
        - [3.2, 1.0]
        - [3.3, 1.0]
        - [3.4, 1.0]
        - [3.5, 1.0]
        - [3.6, 1.0]
        - [3.7, 1.0]
        - [3.8, 1.0]
        - [3.9, 1.0]
        - [4.0, 1.0]
        - [4.1, 1.0]
        - [4.2, 1.0]
        - [4.3, 1.0]
        - [4.4, 1.0]
        - [4.5, 1.0]
        - [4.6, 1.0]
        - [4.7, 1.0]
        - [4.8, 1.0]
        - [4.9, 1.0]
        - [5.0, 1.0]
    - label: "Orbit, eclipse B"
      color: "#7C3AED"
      style: line
      points:
        - [-5.0, 1.0]
        - [-4.9, 1.0]
        - [-4.8, 1.0]
        - [-4.7, 1.0]
        - [-4.6, 1.0]
        - [-4.5, 1.0]
        - [-4.4, 1.0]
        - [-4.3, 1.0]
        - [-4.2, 1.0]
        - [-4.1, 1.0]
        - [-4.0, 1.0]
        - [-3.9, 1.0]
        - [-3.8, 1.0]
        - [-3.7, 1.0]
        - [-3.6, 1.0]
        - [-3.5, 1.0]
        - [-3.4, 1.0]
        - [-3.3, 1.0]
        - [-3.2, 1.0]
        - [-3.1, 0.9984]
        - [-3.0, 0.9946]
        - [-2.9, 0.9892]
        - [-2.8, 0.9826]
        - [-2.7, 0.9749]
        - [-2.6, 0.9661]
        - [-2.5, 0.9565]
        - [-2.4, 0.946]
        - [-2.3, 0.9348]
        - [-2.2, 0.9229]
        - [-2.1, 0.9104]
        - [-2.0, 0.8974]
        - [-1.9, 0.8839]
        - [-1.8, 0.8701]
        - [-1.7, 0.8561]
        - [-1.6, 0.8417]
        - [-1.5, 0.8273]
        - [-1.4, 0.8128]
        - [-1.3, 0.7984]
        - [-1.2, 0.7842]
        - [-1.1, 0.7702]
        - [-1.0, 0.7565]
        - [-0.9, 0.7434]
        - [-0.8, 0.731]
        - [-0.7, 0.7194]
        - [-0.6, 0.7088]
        - [-0.5, 0.6993]
        - [-0.4, 0.6912]
        - [-0.3, 0.6847]
        - [-0.2, 0.6799]
        - [-0.1, 0.6769]
        - [-0.0, 0.6759]
        - [0.1, 0.6769]
        - [0.2, 0.6798]
        - [0.3, 0.6846]
        - [0.4, 0.6911]
        - [0.5, 0.6992]
        - [0.6, 0.7086]
        - [0.7, 0.7192]
        - [0.8, 0.7308]
        - [0.9, 0.7432]
        - [1.0, 0.7563]
        - [1.1, 0.7699]
        - [1.2, 0.7839]
        - [1.3, 0.7981]
        - [1.4, 0.8126]
        - [1.5, 0.827]
        - [1.6, 0.8415]
        - [1.7, 0.8558]
        - [1.8, 0.8699]
        - [1.9, 0.8837]
        - [2.0, 0.8971]
        - [2.1, 0.9101]
        - [2.2, 0.9226]
        - [2.3, 0.9345]
        - [2.4, 0.9458]
        - [2.5, 0.9563]
        - [2.6, 0.966]
        - [2.7, 0.9747]
        - [2.8, 0.9825]
        - [2.9, 0.9891]
        - [3.0, 0.9945]
        - [3.1, 0.9983]
        - [3.2, 1.0]
        - [3.3, 1.0]
        - [3.4, 1.0]
        - [3.5, 1.0]
        - [3.6, 1.0]
        - [3.7, 1.0]
        - [3.8, 1.0]
        - [3.9, 1.0]
        - [4.0, 1.0]
        - [4.1, 1.0]
        - [4.2, 1.0]
        - [4.3, 1.0]
        - [4.4, 1.0]
        - [4.5, 1.0]
        - [4.6, 1.0]
        - [4.7, 1.0]
        - [4.8, 1.0]
        - [4.9, 1.0]
        - [5.0, 1.0]
evidence:
  - label: "Cycle"
    value: "9.7998 days (95%: 9.79978 to 9.79981), second eclipse 2.57 hours after the midpoint"
  - label: "Gaia inside eclipses"
    value: "0.949, 0.893, 0.714, 0.749; orbit 0.949, 0.895, 0.715, 0.746"
  - label: "Eccentricity"
    value: "0.067 (95%: 0.042 to 0.095)"
  - label: "Likely stars"
    value: "two of about 1 solar mass; 3.5 kpc from brightness, 3.6 kpc from Gaia"
  - label: "Third star"
    value: "no wave in 44 eclipse times; 10-minute waves found in 36 of 40 tests"
---

## Findings

**The entry holds. Our own TESS light curves show the same two eclipses and the same 9.7998-day cycle, and Gaia sees both on this star. We add the orbit and the stars: the orbit is slightly stretched (eccentricity about 0.07), and two stars very much like the Sun, about 3.5 kpc away, explain the shape of the eclipses, the colour and the Gaia distance at the same time.**

### Same cycle, same star

We made new light curves from the raw TESS images of all ten sectors. We did not use the entry's tables.

| | Entry | Our fit |
|---|---|---|
| Cycle | 9.79979 days | 9.7998 days (95%: 9.79978 to 9.79981) |
| Second eclipse, after the midpoint | 2.54 hours | 2.57 hours |
| Eclipses measured one by one | 48 | 44 (we ask for good coverage) |

The entry located the first eclipse with Gaia. The second one works too. Four Gaia values lie inside the eclipses (we left out a fifth with an error of 4%):

| Time (BTJD) | Eclipse | Gaia light | Orbit | Neighbours at 12.5 and 20.5 arcsec |
|---|---|---|---|---|
| 85.972 | B | 0.949 | 0.949 | 0.997, 0.995 |
| 938.572 | B | 0.893 | 0.895 | 0.998, 0.996 |
| 1678.398 | A | 0.714 | 0.715 | 1.000, 1.002 |
| 1678.472 | A | 0.749 | 0.746 | 0.994, 0.999 |

The Gaia values are part of the fit. A fit to TESS alone predicts 0.949, 0.892, 0.700 and 0.716. The last one is too deep by 0.03, because TESS alone does not know the true brightness of the star well.

### The orbit

We fitted two stars with darker edges on a stretched orbit.

| Quantity | Best fit | 95% range |
|---|---|---|
| Eccentricity | 0.067 | 0.042 to 0.095 |
| Tilt | 88.7 degrees | 88.6 to 89.9 |
| Sum of both radii / orbit size | 0.083 | 0.080 to 0.084 |
| Ratio of the two radii | 1.0 | 0.73 to 1.40 |
| Surface brightness, second star / first | 0.95 | 0.84 to 0.98 |
| Light at the middle of the eclipses | 0.64 and 0.69 | |

- A round orbit fits far worse (misfit 5,167 against 3,133).
- The uneven timing alone gives only 0.017. Most of the eccentricity comes from the different lengths of the two eclipses. Without that part the misfit rises by 16.
- The long axis does not turn measurably: 0.03 degrees per year (95%: −0.11 to 0.22).

### The stars

The eclipses give the size of the stars only relative to the orbit. For two equal, normal stars this fixes the mass. We used a standard table of dwarf stars. Dust was set from the colour.

| Mass of each star (Suns) | Radii / orbit | Distance from brightness |
|---|---|---|
| 0.90 | 0.073 | 2.8 kpc |
| 0.95 | 0.078 | 3.1 kpc |
| **1.00** | **0.083** | **3.5 kpc** |
| 1.05 | 0.088 | 3.9 kpc |
| 1.20 | 0.100 | 4.7 kpc |
| **Measured** | **0.083** (0.080 to 0.084) | **3.6 kpc** (Gaia, 3.1 to 4.3, with the usual correction of 0.04 mas) |

The size and the distance are independent of each other, and both point to about one solar mass each. This is a model, not a measured mass. Stars that have begun to swell would be a different solution.

### No sign of a third star

The times of 44 single eclipses scatter by 6.4 minutes, with a typical error of 5.8. The best wave in them is weaker than in shuffled times. A planted wave of 10 minutes (periods of 60 to 800 days) was found in 36 of 40 cases, one of 6 minutes only in 19 of 40. So a wave above about 10 minutes is unlikely, and smaller ones stay possible.

## Next eclipses

| Eclipse | Middle (TDB, sun frame) |
|---|---|
| B | 2027-01-02 06:45 |
| A | 2027-01-07 01:47 |
| B | 2027-01-12 01:57 |
| A | 2027-01-16 20:58 |
| B | 2027-01-21 21:09 |
| A | 2027-01-26 16:10 |
| B | 2027-01-31 16:20 |

The fit gives errors of about 2 minutes. The times are on the TDB clock, about 1 minute ahead of UT. Each eclipse lasts about 5 hours and blocks about a third of the light, so a mid-size amateur telescope can see it. It must separate the neighbours at 5.4 and 7.1 arcsec, or take their light into account.

## Controls

- **Other places in the cycle.** At 200 other places, the median light scatters by 0.11 electrons per second. The deepest is −0.30, against −10.7 and −9.2 in the eclipses.
- **Half the cycle.** Folded at 4.90 days, the dips smear out (−6.2 at the centre). So the two eclipses are really unevenly spaced.
- **Edge darkening.** With 0.3 or 0.7 instead of 0.5, the eccentricity stays between 0.063 and 0.065.
- **Halves of the data.** Sectors 8 to 61 give an eccentricity of 0.079, sectors 62 to 111 with Gaia give 0.058. Both lie in our range.

## Limits

- The ratio of the two radii is poorly known, because the eclipses are partial or only just full.
- The TESS brightness scale is free in the fit, and Gaia sets it.
- Gaia measured brightness in a slightly different colour than TESS. We used one set of numbers for both.
- A closer companion that Gaia cannot separate is not excluded. It would dilute the eclipses.
- We assumed equal stars for the mass table.

## Next steps

- Spectra near the largest speeds, between the eclipses. Two Sun-like stars should move by about ±63 km/s each. At magnitude 17.1 this needs a large telescope.
- One well-covered eclipse of each kind from the ground, to fix the ratio of the radii.
