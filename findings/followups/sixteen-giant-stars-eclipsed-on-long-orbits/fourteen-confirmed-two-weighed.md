---
parent: sixteen-giant-stars-eclipsed-on-long-orbits
id: fourteen-confirmed-two-weighed
title: "Sixteen eclipsed giants: fourteen confirmed from the ground, two weighed, and HD 60075 due on 20 March 2027"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "Ground light confirms 14 of 16 stars. HD 60075 is two stars of about 1.4 suns; its next eclipse is about 20 March 2027, three days earlier than stated. TYC 3666-1106-1 is two near twins of 1.65 suns. One candidate has a main eclipse that was missed."
reproduce:
  command: cd findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/chart.csv
      label: The numbers in the chart
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/run.sh
      label: "Runs every test"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/tap.py
      label: "Gaia archive query"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/fold.py
      label: "Ground light folded, all stars"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/fold.txt
      label: "Output"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/refine.py
      label: "Search near each Gaia dip, with controls"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/refine.txt
      label: "Output"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/c_refine.csv
      label: "Best dips"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/other.py
      label: "Search for the other eclipse"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/other.txt
      label: "Output"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/table.py
      label: "Periods and next eclipses"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/table.txt
      label: "Output"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/c_table.csv
      label: "Periods of all 16 stars"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/miss.py
      label: "The missed eclipse, pass by pass"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/miss.txt
      label: "Output"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/duo.py
      label: "Model of two stars on one orbit"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/lc2.py
      label: "Helper of the model"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/sp.py
      label: "Reads Gaia single spectra"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/odd.py
      label: "What the second set of lines is"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/odd.txt
      label: "Output"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/two.py
      label: "Light and orbit of the two pairs"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/two.txt
      label: "Output"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/swing.py
      label: "Both speed swings, planted tests"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/swing.txt
      label: "Output"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/mc2.py
      label: "Errors, masses, radii"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/mc2.txt
      label: "Output"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/share.py
      label: "Light share of TYC 3666-1106-1"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/share.txt
      label: "Output"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/twin.py
      label: "Radii at equal shares"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/twin.txt
      label: "Output"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/ap.py
      label: "Reads Gaia positions"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/posi2.py
      label: "Gaia positions against the masses"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/posi2.txt
      label: "Output"
    - path: findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/chart.py
      label: "Chart data"
  data_inputs: "ASAS-SN Sky Patrol V3; ASAS-3; ZTF light curves (IRSA); Gaia DR4 photometry, single spectra, speeds, positions and orbits (ESA)"
evidence:
  - label: "Confirmed with ground light"
    value: "14 of 16, including 6 of 7 candidates"
  - label: "HD 60075, next eclipse"
    value: "20 March 2027, 16:00 UTC +- 6 h, finding about 23 March"
  - label: "HD 60075, masses"
    value: "1.34 +- 0.17 and 1.39 +- 0.09 suns"
  - label: "HD 60075, light path"
    value: "1.373 +- 0.012 mas measured, 1.387 +- 0.062 predicted"
  - label: "TYC 3666-1106-1, masses"
    value: "1.65 and 1.64 suns, each +- 0.03"
  - label: "TYC 3666-1106-1, next deep eclipse"
    value: "14 January 2027, 16:30 UTC +- 3 h"
  - label: "Missed main eclipse"
    value: "Gaia DR4 209705935757083264, 0.29 mag, next about 4 April 2027"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/sixteen-giant-stars-eclipsed-on-long-orbits/code/fourteen-confirmed-two-weighed/chart.csv", "x": "x", "y": ["s1", "s2"], "line": ["s3"]}
    mode: "scatter"
    x_label: "Days from the deep eclipse of HD 60075 (one orbit is 531.27 d)"
    y_label: "Loss of light (mag)"
    series:
      - label: "ASAS-SN"
        style: points
        points:
          [[-11.77, -0.067], [-11.74, 0.015], [-11.13, -0.008], [-10.99, -0.019], [-10.73, -0.045], [-10.72, 0.07], [-10.11, 0.008], [-10.02, -0.025],
           [-9.12, 0], [-9.07, -0.024], [-8.73, 0.02], [-8.72, -0.044], [-8.19, -0.028], [-8.17, 0.012], [-8.09, -0.013], [-8.02, -0.002],
           [-7.7, -0.05], [-7.18, -0.03], [-7.09, -0.015], [-6.54, -0.069], [-6.1, -0.005], [-5.97, -0.015], [-5.94, -0.02], [-5.71, -0.012],
           [-5.1, -0.02], [-4.75, -0.01], [-4.64, 0.002], [-3.99, 0.061], [-3.72, -0.041], [-2.73, 0.053], [-2.69, 0.065], [-2.11, 0.141],
           [-1.73, 0.2], [-1.67, 0.129], [-1.11, 0.192], [-0.64, 0.118], [-0.46, 0.178], [-0.11, 0.209], [-0.08, 0.246], [0.53, 0.212],
           [0.89, 0.2], [0.92, 0.215], [0.94, 0.131], [1.53, 0.187], [1.74, 0.266], [1.88, 0.163], [2.26, 0.147], [2.3, 0.039],
           [2.52, 0.093], [2.88, 0.037], [2.93, -0.022], [3.05, 0.006], [3.29, -0.027], [3.78, -0.026], [3.88, -0.019], [4.28, -0.004],
           [4.33, -0.008], [4.34, -0.136], [4.47, 0.029], [4.8, 0.002], [4.87, 0.019], [4.95, -0.02], [5.42, -0.079], [5.49, 0.029],
           [5.8, -0.004], [5.83, 0.001], [6.15, 0.047], [6.27, -0.031], [6.49, 0.04], [6.87, -0.009], [6.92, -0.035], [7.5, 0.028],
           [7.77, 0.036], [7.81, 0.027], [8.25, 0.006], [8.49, 0.006], [8.8, 0.007], [9.12, 0.021], [10.02, 0.041], [10.91, 0.074],
           [10.99, 0.089], [11.4, 0.032], [11.45, 0.042], [11.93, 0.056], [85.19, -0.053], [85.57, -0.03], [85.62, 0.045], [85.67, -0.044],
           [86.1, -0.024], [86.12, -0.037], [86.18, -0.047], [86.64, -0.002], [86.7, -0.02], [86.74, -0.033], [87.41, -0.085], [87.73, 0.006],
           [87.73, -0.017], [88.11, -0.009], [88.65, 0.004], [88.71, -0.045], [88.73, -0.049], [89.11, -0.048], [89.18, -0.046], [89.22, -0.017],
           [89.66, 0.049], [90.64, -0.03], [91.12, -0.017], [91.12, -0.047], [91.63, -0.009], [91.7, -0.004], [92.12, -0.032], [92.64, 0.015],
           [92.69, -0.042], [93.7, -0.009], [93.71, 0.031], [94.12, 0.021], [94.61, 0.005], [94.64, 0.019], [94.73, 0.011], [95.65, 0.065],
           [95.71, 0.086], [95.71, 0.034], [96.61, 0.086], [96.7, 0.127], [96.86, 0.122], [97.22, 0.125], [97.68, 0.129], [98.62, 0.269],
           [98.66, 0.186], [99.65, 0.155], [100.61, 0.241], [100.69, 0.235], [100.71, 0.238], [101.16, 0.177], [101.66, 0.187], [102.35, 0.205],
           [102.68, 0.105], [103.67, 0.061], [104.24, 0.043], [104.6, 0.051], [104.9, -0.02], [105.13, 0.03], [105.62, 0.055], [105.67, 0.001],
           [106.59, 0.051], [106.67, -0.014], [107.12, 0.007], [107.7, -0.046], [108.04, -0.021], [108.11, -0.067], [108.74, -0.026], [109.18, -0.015],
           [109.66, -0.019], [110.17, -0.013], [110.65, -0.017], [110.86, -0.019], [111.66, -0.035], [111.67, -0.003]]
      - label: "Gaia"
        style: points
        points:
          [[-9.26, 0], [-6.69, -0.002], [-5.04, 0], [0.41, 0.214], [87.34, -0.002], [87.56, -0.004], [89.92, 0.002], [91.02, -0.002],
           [99.1, 0.145], [106.12, -0.001], [111.69, 0.001]]
      - label: "Model, Gaia G"
        style: line
        points:
          [[-12, 0], [-3.5, 0], [-3.25, 0.008], [-3, 0.029], [-2.75, 0.059], [-2.5, 0.094], [-2.25, 0.132], [-2, 0.169],
           [-1.75, 0.199], [-1.5, 0.213], [1.5, 0.213], [1.75, 0.2], [2, 0.171], [2.25, 0.134], [2.5, 0.096], [2.75, 0.06],
           [3, 0.03], [3.25, 0.009], [3.5, 0], [94.5, 0], [94.75, 0.005], [95, 0.012], [95.25, 0.018], [95.5, 0.028],
           [96, 0.05], [96.25, 0.062], [96.5, 0.076], [97, 0.1], [97.25, 0.113], [97.75, 0.129], [98, 0.133], [98.25, 0.138],
           [98.5, 0.138], [98.75, 0.144], [99, 0.141], [99.25, 0.144], [99.75, 0.146], [100.25, 0.142], [100.5, 0.144], [101, 0.136],
           [101.25, 0.135], [101.5, 0.129], [101.75, 0.121], [102, 0.115], [102.25, 0.101], [102.5, 0.09], [102.75, 0.077], [103, 0.063],
           [103.5, 0.041], [103.75, 0.029], [104.5, 0.005], [104.75, 0.001], [105, 0], [111.75, 0]]
---

## Findings

**The finding holds up well. Light from the ground, most of it not used in the finding, shows the predicted eclipses for 14 of the 16 stars, including six of its seven candidates. Two of the bright stars can now be weighed, because Gaia's spectra show both stars. And the next eclipse of HD 60075 comes earlier than stated: about 20 March 2027, not 23 March.**

**1. HD 60075: two stars of about 1.4 suns**

| | This work | Finding |
|---|---|---|
| Period | 531.27 ± 0.01 d | 531.9 d |
| Next eclipse, middle | 20 March 2027, 16:00 UTC ± 6 h | about 23 March 2027 |
| Its length | 10.4 d, so about 15 to 26 March | – |
| Eccentricity | 0.550 ± 0.001 | – |
| Masses | giant 1.34 ± 0.17, partner 1.39 ± 0.09 suns | – |
| Radii | 17.2 ± 0.7 and 6.1 ± 0.4 suns | – |
| Partner's share of the light (Gaia G) | 0.18 ± 0.01 | – |

The finding saw each eclipse of this star on one Gaia visit only. ASAS-3 and ASAS-SN watched eight deep eclipses and nine shallow ones since 2000. The star was dim in seven of the eight and in all nine. The period error comes from these.

**2. TYC 3666-1106-1: nearly twins**

| | This work | Finding |
|---|---|---|
| Period | 221.14 ± 0.01 d | 221.1 d |
| Masses | 1.65 ± 0.03 and 1.64 ± 0.03 suns | – |
| Radii | about 18 and 19 suns, each ± 1 | – |
| Eccentricity | 0.279 ± 0.003 | – |
| Next deep eclipse, middle | **14 January 2027, 16:30 UTC ± 3 h**, 7.5 d long | – |

**3. A missed eclipse that is four times deeper.** For the candidate Gaia DR4 209705935757083264 the finding lists dips of 0.07 mag. The main eclipse is 0.29 mag deep and lies half an orbit away (0.531), where Gaia had no dip. Gaia's speed orbit puts a line-up at exactly that place (0.531). ASAS-SN and ZTF watched 14 of these eclipses from 2014 to November 2026. Each has at least one night more than 0.1 mag faint. The next one is about 4 April 2027, 10:00 UTC.

**4. All sixteen stars, from ground light**

| Star | Finding | Ground eclipses dim / watched | Period (d) | Next |
|---|---|---|---|---|
| HD 60075 | firm | 7 / 8 | 531.27 | 20 Mar 2027 |
| HD 104466 | firm | not clear | – | – |
| TYC 3666-1106-1 | firm | 13 / 13 | 221.14 | 14 Jan 2027 |
| TYC 8342-312-1 | firm | 29 / 31 | 80.747 | 6 Mar 2027 |
| 4265388062393352064 | firm | 9 / 9 | 263.11 | 28 Apr 2027 |
| 3403097756231447552 | firm | 9 / 9 | 244.72 | 9 Jul 2027 |
| 4043032932559303936 | firm | 21 / 26 | 81.002 | 3 Mar 2027 |
| 5313663174180864384 | firm | 9 / 9 | 331.95 | 17 May 2027 |
| 278099755190757504 | firm | 3 / 4 | 497.5 | mid June 2027 |
| 5250058247584782208 | candidate | 22 / 24 | 110.161 | 8 Feb 2027 |
| 209705935757083264 | candidate | 13 / 15 | 150.385 | 4 Apr 2027 |
| 5546801622555843328 | candidate | 6 / 6 | 976.6 | late Jul 2029 |
| 2929292872705134080 | candidate | 7 / 7 | 638.9 | 9 Jul 2027 |
| 2047765163225730176 | candidate | 8 / 8 | 382.3 | 27 Jan 2027 |
| 5234580834711148928 | candidate | 8 / 8 | 244.45 | 1 Jul 2027 |
| 4318628034668576000 | candidate | not confirmed | – | – |

"Next" is the eclipse that was best seen from the ground. There may be another one earlier. The counts use the same eclipse, except for 209705935757083264, where they belong to the shallow one.

So we would move six candidates to firm. The weakest of the six is 2047765163225730176, with a signal of 8.7 against 4.8 for the best of 24 control places.

## How the two pairs were weighed

- **Shape from the light.** A model of two round stars on one orbit was fitted to ASAS-SN, ASAS-3 and Gaia light.
- **Speeds from the spectra.** We moved two unknown spectra along the orbit until they matched all of Gaia's single spectra (52 and 48). Swings: 22.4 ± 0.1 and 21.7 ± 1.4 km/s for HD 60075, 27.1 ± 0.2 and 27.2 ± 0.2 km/s for TYC 3666-1106-1.

**A warning about Gaia's listed speeds of HD 60075.** Gaia lists speeds for two stars. Both move in the same direction at the same time, which two stars circling each other cannot do. The fit to the raw spectra shows the partner moving the opposite way. Do not use the listed pair of speeds for masses.

## Controls

- **Positions of HD 60075, not used in the fit.** Our masses and light shares ask for a light path of 1.387 ± 0.062 mas. Gaia's positions give 1.373 ± 0.012 mas. The misfit falls from 1,505 to 49 for 113 passes. Seventeen wrong dates give 815 or more.
- **Invented pairs.** For HD 60075 we planted partners with swings of 5, 15, 25 and 35 km/s and found 4.1, 14.7, 25.0 and 34.9.
- **Starting the wrong way.** A fit that starts with both stars moving the same way ends at the same answer. Holding the partner at rest is worse by 1,346.
- **A normal star.** HD 104466, treated the same way, looks like an invented single star. It shows no second set of lines.
- **Strength of the partner's lines.** In HD 60075 it is 0.185 of the total, close to its share of the light from the eclipses.
- **Ground light.** For each star we made the same search at 21 to 24 other places in the orbit. Some of those places hit the other eclipse, so we also looked at the best place away from both.

## Tests that did not settle anything

- **Which star of HD 60075 is heavier.** The errors overlap.
- **HD 104466.** It is too bright for ASAS-SN. Dips as strong as the predicted one appear at other places too. The three Gaia dips stand, but we cannot add to them.
- **4318628034668576000.** Three ground nights look faint, but at a depth of 0.29 mag where Gaia had 0.03, and with a period 19 days off. We do not trust it.

## Limits

- **The light alone cannot split TYC 3666-1106-1.** Any share from 0.25 to 0.60 for star 2 fits equally well. Our first error estimate missed this and gave radii of 22 and 13 suns. Gaia's positions showed that it was wrong: it asked for a light path of 0.22 mas and Gaia has 0.035 ± 0.008. That needs a share of 0.46 or 0.53. The line strengths (0.55) also point to nearly equal stars. The radii above use this. The old values are still in the attached output `mc2.txt`.
- The partner's swing in HD 60075 depends on how strongly the spectra are smoothed: 21.7 and 21.8 for light smoothing, 18.8 for strong. We widened its error by 1.2 km/s by hand for this.
- HD 60075 is near the bright limit of ASAS-SN. We allowed the depth there to differ from Gaia's.
- The period errors of the stars in the big table are not listed here. They are in the attached `c_table.csv`. One is zero there, because the steps were too coarse.

## Next steps

- Image TYC 3666-1106-1 every night from 10 to 19 January 2027. It is at magnitude 10 and well placed in the north.
- Image HD 60075 every night from 12 to 29 March 2027.
- Take two spectra of each pair near their largest speed gap, with a resolution above 20,000, to check the masses.
