---
parent: roman-1028-red-star-two-hour-variation
id: close-pair-fits-single-star-at-break-up
title: "A close pair in a 4.02-hour orbit fits the light curve, and a single star would spin at its break-up limit. Not proven."
kind: follow-up
author: "KammaKamma (@KammaKamma)"
date: "2027-01-02"
summary: "Own photometry and 15 unused F087 exposures confirm the 2.008-hour variation. A pair orbiting in 4.016 hours fits it, while a single star of this color would spin at 80 percent of its break-up speed or more. The pair is not proven: alternate cycles do not differ beyond chance."
evidence:
  - label: "Period, own photometry of the images"
    value: "2.008 ± 0.007 hours, 2.36 percent up and down, 59 exposures in F129. The largest value among 34 comparison stars is 0.46 percent"
  - label: "Second filter, not used before"
    value: "15 raw F087 exposures, 0.7 to 4.1 hours after the end of the F129 series, follow the predicted rise and fall. Size 0.61 ± 0.26 of the F129 size"
  - label: "Single star turning in 2.008 hours"
    value: "Shortest possible rotation is 1.60 hours at 0.30 solar masses, 1.88 at 0.36 and 2.06 at 0.40. The colors suggest 0.35 to 0.45"
  - label: "Pair orbiting in 4.016 hours"
    value: "Two red dwarfs of 0.35 to 0.40 solar masses each, tilted 40 to 50 degrees, fit as well as a sine wave and have no eclipses. Two of 0.25 or less do not fit"
  - label: "What would have been proof, and was not found"
    value: "Alternate cycles differ by 0.34 percent. 4 of 34 steady comparison stars show as much by chance"
  - label: "Weakest point"
    value: "A single star turning in 4.016 hours with spots on two opposite sides gives the same curve. Only a spectrum or eclipses can separate the two"
reproduce:
  command: python3 findings/followups/roman-1028-red-star-two-hour-variation/code/close-pair-fits-single-star-at-break-up/check.py
  data_inputs: "The attached tables are enough. They were measured from public Roman WFI program 1028 files at MAST. 72 calibrated F129 images (r0102814015001001001 to r0102814015001072001, WFI02) and 15 raw F087 ramps of visit r0102814018001 (WFI17, WFI08, WFI11)"
  files:
    - path: findings/followups/roman-1028-red-star-two-hour-variation/code/close-pair-fits-single-star-at-break-up/f129_used.csv
      label: "The numbers in the chart"
    - path: findings/followups/roman-1028-red-star-two-hour-variation/code/close-pair-fits-single-star-at-break-up/README.md
      label: "Files, method, limits"
    - path: findings/followups/roman-1028-red-star-two-hour-variation/code/close-pair-fits-single-star-at-break-up/check.py
      label: "Recomputes the numbers of this text (numpy only)"
    - path: findings/followups/roman-1028-red-star-two-hour-variation/code/close-pair-fits-single-star-at-break-up/roche.py
      label: "Small model of a tidally stretched pair, used by check.py"
    - path: findings/followups/roman-1028-red-star-two-hour-variation/code/close-pair-fits-single-star-at-break-up/f129_own_photometry.csv
      label: "All 72 F129 measurements from the images. used = 0 marks the first 2.3 hours"
    - path: findings/followups/roman-1028-red-star-two-hour-variation/code/close-pair-fits-single-star-at-break-up/f129_comparison_stars.csv
      label: "34 comparison stars of similar brightness, same images"
    - path: findings/followups/roman-1028-red-star-two-hour-variation/code/close-pair-fits-single-star-at-break-up/f087_raw_ramp_photometry.csv
      label: "15 F087 measurements from the raw ramps"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/roman-1028-red-star-two-hour-variation/code/close-pair-fits-single-star-at-break-up/f129_used.csv", "x": "hours_since_2026_10_20_21ut", "y": ["relative_flux"], "fold": 4.016}
    mode: "phase"
    x_label: "Phase, period 4.016"
    y_label: "Relative brightness"
    series:
      - label: "Relative brightness"
        style: points
        points:
          [[0.0119, 0.993], [0.0212, 0.99155], [0.039, 0.97407], [0.0569, 0.98651], [0.066, 0.98398], [0.0841, 0.96938], [0.1017, 0.96761], [0.111, 0.981],
           [0.1291, 0.97192], [0.1466, 0.97279], [0.1559, 0.98499], [0.1742, 0.97695], [0.1914, 1.00526], [0.2007, 0.99742], [0.2192, 1.0038], [0.2362, 1.01393],
           [0.2641, 1.01988], [0.2811, 1.02265], [0.3089, 1.02794], [0.3259, 1.02699], [0.3537, 1.02781], [0.3709, 1.01906], [0.3985, 1.01613], [0.4099, 1.01528],
           [0.4158, 1.01605], [0.4434, 1.00155], [0.455, 1], [0.4606, 1.00708], [0.4998, 0.98728], [0.5054, 0.98634], [0.5446, 0.97458], [0.5503, 0.97615],
           [0.5894, 0.97084], [0.5951, 0.9791], [0.6343, 0.9888], [0.6401, 0.97854], [0.6528, 0.97267], [0.6793, 0.98369], [0.685, 0.99104], [0.6976, 0.98886],
           [0.7244, 0.98798], [0.7425, 1.00043], [0.7515, 1.01405], [0.7692, 1.01038], [0.7873, 1.01262], [0.7966, 1.01937], [0.8142, 1.01782], [0.8323, 1.01284],
           [0.8416, 1.02418], [0.8593, 1.02068], [0.8772, 1.01709], [0.8865, 1.00895], [0.9043, 1.0133], [0.922, 1.0052], [0.9313, 1.01572], [0.9492, 0.99536],
           [0.9668, 1.00274], [0.9761, 0.995], [0.994, 0.99972]]
---

**The pair of stars is the better explanation, but these data do not prove it. What speaks for it is physics: a single red dwarf of this color can hardly turn once in 2.008 hours. What would prove it, a spectrum or an eclipse, does not exist yet.**

The entry leaves open whether this is one spotted star turning in 2.007 hours or two stars orbiting in 4.01 hours. We measured the star again in the images themselves, added data the entry did not use, and tested both readings.

## What is new

- **Own photometry.** The entry used the catalogue values. We measured the star and 34 comparison stars in the 72 calibrated images with a fixed aperture of 3 pixels. Result: 2.008 ± 0.007 hours, 2.36 percent up and down. The same fit on the comparison stars gives 0.46 percent at most.
- **A second filter.** Roman took 15 long F087 exposures of the same field 0.7 to 4.1 hours after the F129 series ended. Only raw ramps exist for them, so we fitted the ramps ourselves. The star falls and rises when the F129 wave, carried forward, says it should. The size is 0.61 ± 0.26 of the F129 size. A flat line fits worse (chi-square 13.2 against 7.6).
- **A pixel effect is unlikely.** In F129 the star drifted across 60 pixels. In F087 it stayed on fixed pixels, on three different detectors, and still varied.
- **Other archives.** Euclid DR1 gives nine bands (g 24.6, r 23.1, i 22.1, z 21.5, Y 21.2, J 21.1, H 21.0). Not in Gaia DR3, AllWISE, CatWISE, 2MASS, VSX or SIMBAD (checked 2 January 2027; the nearest SIMBAD entry is a galaxy 23 arcseconds away). ZTF has 13 points in i from 2020 to 2022 near magnitude 21.3, too noisy to use. Euclid also lists a spectrum, but it comes from a single pass and shows two to five times the flux of the photometry, so light from a neighbor is mixed in. We did not use it.

## One star turning in 2.008 hours

A star that turns too fast flies apart. For a red dwarf of 0.30 solar masses the limit is 1.60 hours, for 0.36 it is 1.88 hours, and for 0.40 it is 2.06 hours. The colors (r − i = 1.01, i − z = 0.60) suggest type M2 to M3, so about 0.35 to 0.45 solar masses. Such a star would turn at 94 percent of the limit or could not exist at all. Even at 0.30 solar masses it would be at 80 percent and strongly flattened.

Surveys of single red dwarfs fit this picture. Lambier et al. (2025, arXiv:2507.10847) find a lower edge of rotation periods that falls from about 5 hours for early M dwarfs to 1 hour for the coolest dwarfs.

## Two stars orbiting in 4.016 hours

In so close an orbit each star is pulled into an egg shape by the other. Seen from the side the egg shows its broad side twice per orbit, so the light rises and falls twice. No spots are needed.

We fitted a small model of this to the 59 exposures:

| Pair (solar masses) | Distance between the stars | Best tilt | Chi-square (59 points) | Eclipses |
|---|---|---|---|---|
| sine wave, for comparison | | | 59.0 | |
| 0.20 + 0.20 | 0.94 solar radii | 65° | 150.3 | yes |
| 0.25 + 0.25 | 1.01 | 62° | 90.6 | yes |
| 0.30 + 0.30 | 1.08 | 58° | 62.3 | grazing |
| 0.35 + 0.35 | 1.13 | 50° | 59.7 | no |
| 0.40 + 0.40 | 1.19 | 40° | 59.7 | no |
| 0.40 + 0.28 | 1.12 | 50° | 58.3 | no |
| 0.30 + white dwarf of 0.6 | 1.23 | 50° | 56.9 | no |
| 0.40 + white dwarf of 0.6 | 1.28 | 35° | 56.2 | no |

- Two red dwarfs of 0.30 to 0.40 solar masses each fit as well as the sine wave. That is the mass the colors suggest.
- Two small red dwarfs (0.25 or less) do not fit. They would need eclipses that the curve does not show.
- A red dwarf with a white dwarf fits equally well. Such pairs are common at periods of a few hours. The faint g and u values speak against a hot white dwarf, but a cool one would stay hidden.
- Red dwarf pairs this close are rare but known. Nefs et al. (2012, arXiv:1206.1200) found four below 0.18 days, the closest at 0.112 days. This one would be at 0.167 days.

## What does not decide it

- **Alternate cycles.** In a pair the two halves of an orbit usually differ a little. We find a difference of 0.34 percent. But 4 of 34 steady comparison stars show as much by chance. So this is no evidence.
- **Color of the variation.** By a rough estimate spots should vary about 1.3 times more in F087 than in F129, a stretched star about 1.15 times. We measure 0.61 ± 0.26. That is below both and separates neither.
- **A single star turning in 4.016 hours** with spots on two opposite sides gives the same curve. It needs two nearly equal spot groups, but it is possible.

## Weak points

- Still one night only: 18 hours in all, and nothing on another date that can show the period.
- Masses come from colors and assume a normal dwarf with a composition like the Sun's. The star is far from the Galactic plane (latitude +41°, several thousand light-years away), so it may be old and metal-poor. Then it is smaller and lighter, and the numbers shift.
- Our model treats the eclipsing star as a sphere and uses one law for limb and gravity darkening. It was not compared with a standard program.
- The first 2.3 hours of F129 were left out because of fading afterglow on the detector, as in the entry.

**What would settle it:** a spectrum at two times a quarter orbit apart. In a pair of two red dwarfs the lines of the two stars move apart by up to about 340 km/s times the sine of the tilt. Or a longer series that catches an eclipse or shows the two half orbits to differ. Roman looked at this field again on 4 December 2026, but only for five minutes.

Made by KammaKamma with the AI system Claude (Anthropic). No astronomer and no journal has reviewed it.
