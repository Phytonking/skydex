---
parent: bright-third-stars-two-eclipsing-triples
id: third-stars-confirmed-by-single-speeds
title: "The third star is the bright one in both triples: single speeds agree, and the faint pair is limited"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Gaia single speeds confirm that the third star shines in both triples. In TIC 259168350 the pair gives at most 10% of the light, so the third star has about 1.6 to 2.2 Suns. The published orbit shape of TIC 199632809 does not fit Gaia positions."
reproduce:
  command: cd findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/chart.csv
      label: The numbers in the chart
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/tap.py
      label: "Gaia archive query"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/tpl.py
      label: "Template stars"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/run.sh
      label: "Runs every test"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/orbit.py
      label: "Cleans the Gaia positions"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/wide.py
      label: "Joint orbit, TIC 259168350"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/wide.txt
      label: "Output"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/wide2.py
      label: "Joint orbit, TIC 199632809"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/wide2.txt
      label: "Output"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/side.py
      label: "Which star the speeds follow"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/side.txt
      label: "Output"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/spectra.py
      label: "Reads the spectra"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/faint.py
      label: "Search for the pair in the spectra"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/faint.txt
      label: "Output"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/limit.py
      label: "Limit and planted stars"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/limit.txt
      label: "Output"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/ctrl.py
      label: "Shuffled speeds and planted light"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/ctrl.txt
      label: "Output"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/halves.py
      label: "Parts of the positions"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/halves.txt
      label: "Output"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/chart_data.py
      label: "Data for the chart"
    - path: findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/chart.txt
      label: "Output"
  data_inputs: "Gaia DR4 positions, speeds and single spectra (ESA); template stars (ESA); eclipse-time orbits from arXiv:2604.04004; eclipse phase from TESS light curves (MAST)"
evidence:
  - label: "TIC 259168350, swing of the third star"
    value: "9.45 +- 0.41 km/s, on the third star's side; 0 of 20,000 shuffles as good"
  - label: "TIC 259168350, light of the pair"
    value: "3.4 +- 1.4% at best, not a detection; at most 10%"
  - label: "TIC 259168350, masses"
    value: "third star 1.6 to 2.2 Suns, pair 1.5 to 2.0 in total"
  - label: "TIC 199632809, swing of the third star"
    value: "5.7 +- 1.6 km/s, on the third star's side; 0.08% of shuffles as good"
  - label: "TIC 199632809, shape of the wide orbit"
    value: "0.49 from Gaia; the published 0.33 is worse by 549 in chi-squared"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/bright-third-stars-two-eclipsing-triples/code/third-stars-confirmed-by-single-speeds/chart.csv", "x": "x", "y": ["s3"], "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Turn of the 1,300-day orbit of TIC 259168350, from closest approach"
    y_label: "Speed (km/s)"
    series:
      - label: "Gaia, single speeds"
        style: points
        points:
          [[0.529, -7.8], [0.5292, -8.94], [0.5294, -9.77], [0.5296, -10.17], [0.5297, -6.52], [0.5298, -8.07], [0.5302, -8.84], [0.5304, -7.47],
           [0.5305, -7.46], [0.5306, -8.89], [0.5307, -6.35], [0.5309, -7.86], [0.5309, -13.91], [0.5311, -5.05], [0.5313, -11.39], [0.6617, -10.75],
           [0.6866, -7.16], [0.7882, -12.72], [0.8091, -15.69], [0.8566, -18.96], [0.9041, -20.47], [0.0513, -24.87], [0.1281, -20.31], [0.1281, -20.3],
           [0.147, -19.98], [0.1946, -19.09], [0.2433, -13.96], [0.2928, -12.95], [0.4642, -9.62], [0.4643, -10.74], [0.534, -10.68], [0.5836, -8.4],
           [0.6326, -12.44], [0.661, -10.03], [0.6804, -11.28], [0.7543, -12.53], [0.7757, -11.81], [0.8007, -13.27], [0.8249, -15.84], [0.8744, -21.77],
           [0.9016, -23.47], [0.9017, -22.32], [0.9443, -25.95], [0.9941, -26.96], [0.0429, -23.82]]
      - label: "Third star, joint fit"
        style: line
        points:
          [[0, -27.11], [0.01, -27.12], [0.02, -27], [0.03, -26.76], [0.04, -26.41], [0.05, -25.95], [0.06, -25.42], [0.07, -24.81],
           [0.08, -24.16], [0.09, -23.47], [0.13, -20.6], [0.14, -19.91], [0.15, -19.23], [0.16, -18.57], [0.17, -17.94], [0.18, -17.33],
           [0.19, -16.75], [0.2, -16.2], [0.21, -15.67], [0.22, -15.17], [0.23, -14.7], [0.24, -14.25], [0.25, -13.83], [0.26, -13.43],
           [0.27, -13.05], [0.28, -12.7], [0.29, -12.36], [0.3, -12.05], [0.31, -11.76], [0.33, -11.22], [0.34, -10.98], [0.36, -10.54],
           [0.37, -10.35], [0.39, -10], [0.4, -9.85], [0.42, -9.59], [0.43, -9.48], [0.45, -9.29], [0.46, -9.21], [0.48, -9.09],
           [0.5, -9.02], [0.52, -9], [0.54, -9.03], [0.55, -9.06], [0.57, -9.15], [0.58, -9.22], [0.6, -9.39], [0.61, -9.5],
           [0.63, -9.75], [0.64, -9.9], [0.66, -10.25], [0.67, -10.44], [0.68, -10.66], [0.69, -10.89], [0.7, -11.15], [0.71, -11.42],
           [0.72, -11.71], [0.73, -12.03], [0.74, -12.37], [0.75, -12.73], [0.76, -13.12], [0.77, -13.54], [0.78, -13.98], [0.79, -14.45],
           [0.8, -14.95], [0.81, -15.49], [0.82, -16.05], [0.83, -16.65], [0.84, -17.27], [0.85, -17.93], [0.86, -18.62], [0.87, -19.34],
           [0.88, -20.08], [0.92, -23.14], [0.93, -23.88], [0.94, -24.59], [0.95, -25.24], [0.96, -25.82], [0.97, -26.31], [0.98, -26.69],
           [0.99, -26.96], [1, -27.11]]
      - label: "Where the pair would be"
        style: line
        points:
          [[0, -2.64], [0.01, -2.62], [0.02, -2.75], [0.03, -3.02], [0.04, -3.4], [0.05, -3.9], [0.06, -4.49], [0.07, -5.14],
           [0.08, -5.86], [0.09, -6.61], [0.13, -9.74], [0.14, -10.5], [0.15, -11.24], [0.16, -11.96], [0.17, -12.65], [0.18, -13.31],
           [0.19, -13.94], [0.2, -14.55], [0.21, -15.12], [0.22, -15.66], [0.23, -16.18], [0.24, -16.67], [0.25, -17.13], [0.26, -17.57],
           [0.27, -17.98], [0.28, -18.36], [0.29, -18.73], [0.3, -19.07], [0.31, -19.39], [0.33, -19.98], [0.34, -20.24], [0.36, -20.72],
           [0.37, -20.93], [0.39, -21.31], [0.4, -21.47], [0.42, -21.76], [0.43, -21.88], [0.45, -22.09], [0.46, -22.17], [0.48, -22.3],
           [0.5, -22.37], [0.52, -22.4], [0.54, -22.37], [0.55, -22.34], [0.57, -22.24], [0.58, -22.16], [0.6, -21.98], [0.61, -21.86],
           [0.63, -21.58], [0.64, -21.42], [0.66, -21.04], [0.67, -20.82], [0.68, -20.59], [0.69, -20.33], [0.7, -20.06], [0.71, -19.76],
           [0.72, -19.44], [0.73, -19.1], [0.74, -18.73], [0.75, -18.33], [0.76, -17.9], [0.77, -17.45], [0.78, -16.97], [0.79, -16.45],
           [0.8, -15.9], [0.81, -15.32], [0.82, -14.71], [0.83, -14.06], [0.84, -13.37], [0.85, -12.65], [0.86, -11.9], [0.87, -11.12],
           [0.88, -10.31], [0.92, -6.97], [0.93, -6.16], [0.94, -5.39], [0.95, -4.68], [0.96, -4.05], [0.97, -3.51], [0.98, -3.09],
           [0.99, -2.79], [1, -2.64]]
---

## Findings

**The entry is right: in both triples the light comes mostly from the third star. Gaia's own single speeds show it, without the entry's line-shift method. For TIC 259168350 we also limit the light of the eclipsing pair directly, which narrows the masses. For TIC 199632809 the published shape of the wide orbit does not fit Gaia's positions, so its masses are less certain.**

| | Entry | This check |
|---|---|---|
| TIC 259168350: who shines | the third star, lines move 9 km/s | **confirmed: 9.45 ± 0.41 km/s on the third star's side** |
| TIC 259168350: tilt of the wide orbit | 34 ± 4 degrees | 33 (29 to 37) degrees |
| TIC 259168350: light of the pair | "little" | **at most 10%; best value 3.4 ± 1.4%, not a detection** |
| TIC 259168350: third star | about 2 Suns (1.7 to 2.5) | **1.6 to 2.2 Suns** |
| TIC 259168350: pair in total | about 1.6 Suns | **1.5 to 2.0 Suns** |
| TIC 199632809: who shines | third star, by 2% chance level | **third star: 5.7 ± 1.6 km/s, chance level 0.08%** |
| TIC 199632809: shape (eccentricity) | Gaia 0.49, eclipse times 0.33 | **0.49; 0.33 is worse by 549 in chi-squared** |

### Which star do the speeds follow?

The eclipse times tell us when the pair comes towards us and when it goes away. The third star must do the opposite. We took the published eclipse-time orbit as it is and asked only how large the swing of Gaia's speeds is, and in which direction.

In both systems the swing is on the side of the third star. For TIC 259168350 this is beyond doubt. So the 2024 table that had Gaia following the pair there is wrong, as the entry says.

### How faint is the pair of TIC 259168350?

We searched the 45 spectra for the lines of the two eclipsing stars. The phase comes from the TESS eclipses. The bright star got a completely free spectrum, so that a poor template could not fake a faint star.

Nothing certain was found. With three template stars, the two stars together give 2.7% to 3.8% of the light at best, with an error of about 1.4%. The highest value allowed at three sigma is 7.8% to 9.8%.

This limit helps with the masses. Two ordinary stars that together give 10% of this light would have 0.98 Suns each. So the pair has at most about 2.0 Suns. The pair weighs 0.92 times as much as the third star (0.86 to 0.99 at 95% confidence), a ratio that does not depend on the tilt. So the third star has at most about 2.2 Suns. The lower ends come from the joint orbit.

Positions, speeds and eclipse times together fit one orbit of about 1,300 days. That lies between Gaia's 1,294 and the published 1,322 days. Without the light limit, this orbit allows 2.0 to 3.6 Suns for the third star. The limit is what removes the high masses.

## Controls

- **Shuffled dates.** None of 20,000 shuffles for TIC 259168350 was as good on the third star's side. For TIC 199632809, 15 of 20,000 were.
- **Blind period search.** The 45 speeds of TIC 259168350 alone give 1,242 days, with no period put in. The gain is 533 in chi-squared. The best of 300 shuffled sets reached 361.
- **The opposite swing.** In the spectra, moving the bright star with the pair is worse by 2,369 in chi-squared than moving it with the third star. No motion is worse by 654.
- **Made-up spectra without a pair.** Six sets gave gains up to 6.7. The real spectra gave 4.0 to 6.2. That is why we do not call it a detection.
- **Made-up spectra with a pair.** Two stars of 4% each gave gains of 32 to 62 in all six sets, and two of 2% gave 9 to 26. So a pair with 8% of the light would have been seen.
- **Made-up orbits.** With 0%, 5%, 10%, 20% and 40% of the light from the pair, the joint fit returned the right share within 1%, with a scatter of about 4%.
- **Parts of the data.** For TIC 199632809, odd and even positions and the first and last three quarters all give a shape of 0.48 to 0.50. The value 0.33 fails in each, by at least 183 in chi-squared.

## Tests that did not settle anything

- **Light of the pair from the orbit of TIC 259168350.** The joint fit gives 8.5% (4% to 14%). Zero is only 2.7 worse in chi-squared.
- **Light of the pair in TIC 199632809.** The entry uses 20% and gets 0.73 Suns for the third star. Our joint fit prefers about 0%, and 20% is worse by 5. But this fit has to join two orbit shapes that disagree, so we do not trust it. The entry's brightness argument still favours 20%.

## Limits

- The mass limit assumes that the two eclipsing stars are ordinary and that dust dims the light little.
- The made-up pair stars had the same template as the search. Real stars match less well, so the true limit is a little weaker.
- The single speeds of TIC 199632809 scatter by 4 km/s more than their errors say. We added this to the errors.
- We do not know why the two shapes differ for TIC 199632809. The published eclipse-time fit may be missing something. We did not measure the eclipse times again.
- Our speeds and the entry's line shifts come from the same Gaia spectra. They are two methods, not two data sets.

## Next steps

- Fit the eclipse times of TIC 199632809 again with the shape held at 0.49. If that works, the size of the pair's orbit will change, and so will the masses.
- A few spectra of TIC 259168350 with high resolution should show two weak sets of lines at a few percent of the light.
