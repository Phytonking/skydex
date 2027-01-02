---
parent: six-wide-pairs-eclipsing-every-181-days-to-four-years
id: the-181-day-pair-is-two-giants
title: "The 181-day pair weighed: two near-twin red giants, best seen in spectra from 15 to 26 January 2027"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The 181-day pair is two red giants, nearly twins: about 2.5 and 2.3 suns, each about 30 solar radii, on an oval orbit. LAMOST and Gaia spectra show both stars. Their speeds differ most, by about 78 km/s, from 15 to 26 January 2027."
reproduce:
  command: cd findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/chart.csv
      label: The numbers in the chart
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/run.sh
      label: "Runs every test"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/lc2.py
      label: "Reads all light"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/duo.py
      label: "Model of two stars on one orbit"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/shape.py
      label: "Orbit shape from the light"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/shape.txt
      label: "Output"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/c_shape.csv
      label: "Best solutions from the light"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/ecl.py
      label: "Eclipse by eclipse"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/ecl.txt
      label: "Output"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/sb2.py
      label: "Two stars in the Gaia spectra"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/sb2.txt
      label: "Output"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/boot.py
      label: "Errors and wrong dates"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/boot.txt
      label: "Output"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/one.py
      label: "Leaves out one visit at a time"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/one.txt
      label: "Output"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/cal.py
      label: "Tests the errors on invented sets"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/cal.txt
      label: "Output"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/tap.py
      label: "Gaia archive query"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/lamget.py
      label: "Fetches LAMOST spectra"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/tpl.csv
      label: "Comparison giants"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/lam.py
      label: "Two stars in the LAMOST spectra"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/lam.txt
      label: "Output"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/mass.py
      label: "Masses, sizes, next eclipses"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/mass.txt
      label: "Output"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/when.py
      label: "Best dates for spectra"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/when.txt
      label: "Output"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/chart.py
      label: "Chart data"
    - path: findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/chart.txt
      label: "Output"
  data_inputs: "ZTF light curves (IRSA); ASAS-SN Sky Patrol V3; Gaia DR4 photometry, single speeds and single spectra (ESA); LAMOST DR12 medium-resolution spectra"
evidence:
  - label: "Star"
    value: "Gaia DR4 458187596477220608"
  - label: "Period"
    value: "180.981 +- 0.004 d, finding 180.974 +- 0.004 d"
  - label: "Eccentricity"
    value: "0.30 +- 0.01"
  - label: "Masses"
    value: "2.5 +- 0.25 and 2.3 +- 0.25 suns, together 4.8 +- 0.3"
  - label: "Radii"
    value: "29 and 30 suns"
  - label: "Two sets of lines, LAMOST, 17 December 2018"
    value: "gap 54.4 km/s, misfit 3,758 for two stars and 7,214 for one"
  - label: "Largest speed gap"
    value: "about 78 km/s, 15 to 26 January 2027"
  - label: "Next eclipse"
    value: "6 March 2027, 09:00 UTC +- 2 h"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/six-wide-pairs-eclipsing-every-181-days-to-four-years/code/the-181-day-pair-is-two-giants/chart.csv", "x": "x", "y": ["s1"], "line": ["s2", "s3"]}
    mode: "scatter"
    x_label: "Wavelength (Angstrom)"
    y_label: "Light, 1 = no line"
    series:
      - label: "LAMOST, 17 Dec 2018"
        style: points
        points:
          [[6490.081, 1.0193], [6490.211, 1.0164], [6490.34, 0.9881], [6490.47, 0.9724], [6490.6, 0.9718], [6490.73, 0.9746], [6490.86, 0.9708], [6490.99, 0.9604],
           [6491.12, 0.9442], [6491.25, 0.9336], [6491.38, 0.9426], [6491.51, 0.959], [6491.64, 0.9678], [6491.769, 0.9662], [6491.899, 0.9643], [6492.029, 0.9691],
           [6492.159, 0.9685], [6492.289, 0.9521], [6492.419, 0.9386], [6492.549, 0.9379], [6492.679, 0.9444], [6492.809, 0.948], [6492.939, 0.9445], [6493.069, 0.937],
           [6493.199, 0.9259], [6493.329, 0.9053], [6493.459, 0.8764], [6493.589, 0.8616], [6493.719, 0.8737], [6493.849, 0.897], [6493.979, 0.8918], [6494.109, 0.8508],
           [6494.239, 0.8079], [6494.368, 0.7695], [6494.498, 0.7419], [6494.628, 0.7281], [6494.758, 0.7318], [6494.888, 0.754], [6495.018, 0.785], [6495.148, 0.7906],
           [6495.278, 0.7839], [6495.408, 0.7978], [6495.538, 0.8213], [6495.668, 0.8224], [6495.798, 0.7894], [6495.928, 0.7522], [6496.058, 0.757], [6496.188, 0.7833],
           [6496.318, 0.7965], [6496.448, 0.8009], [6496.578, 0.802], [6496.708, 0.8074], [6496.838, 0.8259], [6496.968, 0.8601], [6497.099, 0.8771], [6497.229, 0.846],
           [6497.359, 0.8154], [6497.489, 0.8075], [6497.619, 0.8146], [6497.749, 0.823], [6497.879, 0.8286], [6498.009, 0.838], [6498.139, 0.8541], [6498.269, 0.8664],
           [6498.399, 0.8731], [6498.529, 0.8789], [6498.659, 0.8863], [6498.789, 0.8932], [6498.919, 0.895], [6499.049, 0.8915], [6499.179, 0.8926], [6499.31, 0.8954],
           [6499.44, 0.8871], [6499.57, 0.8693], [6499.7, 0.8617], [6499.83, 0.8796], [6499.96, 0.9092], [6500.09, 0.9067], [6500.22, 0.8858], [6500.35, 0.8884],
           [6500.48, 0.9064], [6500.61, 0.9174], [6500.74, 0.9136], [6500.871, 0.9114], [6501.001, 0.9331], [6501.131, 0.9638], [6501.261, 0.9797], [6501.391, 0.9821],
           [6501.521, 0.972], [6501.651, 0.9572], [6501.781, 0.949], [6501.912, 0.9534], [6502.042, 0.9578], [6502.172, 0.9517], [6502.302, 0.9477], [6502.432, 0.9511],
           [6502.562, 0.9571], [6502.692, 0.9602], [6502.823, 0.9597], [6502.953, 0.9593], [6503.083, 0.9607], [6503.213, 0.9623], [6503.343, 0.9644], [6503.473, 0.9706],
           [6503.603, 0.9813], [6503.734, 0.9892], [6503.864, 0.9832], [6503.994, 0.9652], [6504.124, 0.9631], [6504.254, 0.9738], [6504.384, 0.9787], [6504.515, 0.9748],
           [6504.645, 0.9685], [6504.775, 0.9656], [6504.905, 0.9655]]
      - label: "Two giants"
        style: line
        points:
          [[6490.081, 0.9706], [6490.211, 0.9701], [6490.34, 0.9692], [6490.47, 0.967], [6490.6, 0.963], [6490.73, 0.957], [6490.86, 0.9484], [6490.99, 0.9372],
           [6491.12, 0.9279], [6491.25, 0.9241], [6491.38, 0.9269], [6491.51, 0.9354], [6491.64, 0.9466], [6491.769, 0.9554], [6491.899, 0.9579], [6492.029, 0.9528],
           [6492.159, 0.9429], [6492.289, 0.9339], [6492.419, 0.9294], [6492.549, 0.9309], [6492.679, 0.9358], [6492.809, 0.9384], [6492.939, 0.935], [6493.069, 0.9262],
           [6493.329, 0.8997], [6493.459, 0.8914], [6493.589, 0.8895], [6493.719, 0.8922], [6493.849, 0.8924], [6493.979, 0.8806], [6494.109, 0.8544], [6494.239, 0.8178],
           [6494.368, 0.7785], [6494.498, 0.748], [6494.628, 0.7351], [6494.758, 0.741], [6494.888, 0.7605], [6495.018, 0.7832], [6495.148, 0.8007], [6495.278, 0.8087],
           [6495.408, 0.8054], [6495.538, 0.7913], [6495.668, 0.7723], [6495.798, 0.7588], [6495.928, 0.7554], [6496.188, 0.76], [6496.318, 0.7646], [6496.448, 0.7772],
           [6496.578, 0.7988], [6496.708, 0.8218], [6496.838, 0.8384], [6496.968, 0.8498], [6497.099, 0.8566], [6497.229, 0.8524], [6497.359, 0.8355], [6497.489, 0.8163],
           [6497.619, 0.8093], [6497.749, 0.8176], [6497.879, 0.8347], [6498.009, 0.8531], [6498.139, 0.8686], [6498.269, 0.8812], [6498.399, 0.8903], [6498.529, 0.8928],
           [6498.659, 0.8895], [6498.789, 0.8884], [6498.919, 0.8927], [6499.049, 0.8976], [6499.179, 0.8958], [6499.31, 0.8849], [6499.44, 0.8747], [6499.57, 0.8761],
           [6499.7, 0.8843], [6499.83, 0.8881], [6499.96, 0.8894], [6500.09, 0.8943], [6500.22, 0.8999], [6500.35, 0.9], [6500.48, 0.8967], [6500.61, 0.9013],
           [6500.74, 0.9175], [6500.871, 0.9346], [6501.001, 0.9461], [6501.131, 0.9563], [6501.261, 0.966], [6501.391, 0.9704], [6501.521, 0.9658], [6501.651, 0.9582],
           [6501.781, 0.956], [6501.912, 0.9552], [6502.172, 0.9433], [6502.302, 0.9443], [6502.432, 0.9504], [6502.562, 0.9523], [6502.692, 0.9518], [6502.823, 0.9587],
           [6502.953, 0.9711], [6503.083, 0.9779], [6503.213, 0.9754], [6503.343, 0.9702], [6503.473, 0.969], [6503.603, 0.9713], [6503.734, 0.9696], [6503.864, 0.9651],
           [6503.994, 0.9682], [6504.124, 0.9786], [6504.254, 0.9897], [6504.384, 0.9952], [6504.515, 0.9917], [6504.645, 0.9816], [6504.775, 0.9699], [6504.905, 0.9627]]
      - label: "One giant"
        style: line
        points:
          [[6490.081, 0.9766], [6490.34, 0.9699], [6490.47, 0.9687], [6490.6, 0.9666], [6490.73, 0.9621], [6490.86, 0.9582], [6490.99, 0.9574], [6491.12, 0.9586],
           [6491.25, 0.9589], [6491.38, 0.9574], [6491.51, 0.9565], [6491.64, 0.9559], [6491.769, 0.9492], [6491.899, 0.9345], [6492.029, 0.9172], [6492.159, 0.9042],
           [6492.289, 0.8979], [6492.419, 0.8978], [6492.549, 0.9058], [6492.679, 0.9245], [6492.809, 0.9491], [6492.939, 0.9675], [6493.069, 0.9731], [6493.199, 0.9708],
           [6493.329, 0.9702], [6493.459, 0.9729], [6493.589, 0.9744], [6493.719, 0.9699], [6493.849, 0.9552], [6493.979, 0.9306], [6494.109, 0.9006], [6494.239, 0.8702],
           [6494.368, 0.8442], [6494.498, 0.8274], [6494.628, 0.8235], [6494.758, 0.8342], [6494.888, 0.852], [6495.018, 0.8663], [6495.148, 0.8687], [6495.278, 0.8521],
           [6495.408, 0.813], [6495.538, 0.7798], [6495.668, 0.774], [6495.798, 0.786], [6495.928, 0.8032], [6496.058, 0.8238], [6496.188, 0.8516], [6496.318, 0.8862],
           [6496.448, 0.9091], [6496.578, 0.909], [6496.708, 0.9013], [6496.838, 0.8957], [6496.968, 0.8855], [6497.099, 0.8618], [6497.229, 0.8274], [6497.359, 0.7979],
           [6497.489, 0.7841], [6497.619, 0.7889], [6497.749, 0.8101], [6497.879, 0.8405], [6498.009, 0.8739], [6498.139, 0.908], [6498.269, 0.9411], [6498.399, 0.9651],
           [6498.529, 0.9549], [6498.659, 0.9214], [6498.789, 0.9054], [6498.919, 0.9182], [6499.049, 0.938], [6499.179, 0.9398], [6499.31, 0.9236], [6499.44, 0.9036],
           [6499.57, 0.8868], [6499.7, 0.8749], [6499.83, 0.868], [6499.96, 0.8655], [6500.09, 0.8666], [6500.22, 0.8699], [6500.35, 0.8746], [6500.48, 0.8843],
           [6500.61, 0.9029], [6500.74, 0.9271], [6500.871, 0.9518], [6501.001, 0.9724], [6501.131, 0.9837], [6501.261, 0.9841], [6501.391, 0.9796], [6501.521, 0.9761],
           [6501.651, 0.9722], [6501.781, 0.9655], [6501.912, 0.9566], [6502.042, 0.9467], [6502.172, 0.9377], [6502.302, 0.9327], [6502.432, 0.9337], [6502.562, 0.9382],
           [6502.692, 0.9443], [6502.823, 0.9517], [6502.953, 0.9598], [6503.083, 0.9669], [6503.213, 0.9701], [6503.343, 0.9693], [6503.473, 0.9707], [6503.603, 0.9759],
           [6503.734, 0.9806], [6503.864, 0.9829], [6504.124, 0.9853], [6504.254, 0.9857], [6504.384, 0.9812], [6504.515, 0.9723], [6504.645, 0.965], [6504.775, 0.961],
           [6504.905, 0.9584]]
---

## Findings

**This follow-up covers one of the six stars, Gaia DR4 458187596477220608, the 181-day pair. The clock holds, and the pair is now weighed: two red giants that are nearly twins, about 2.5 and 2.3 suns, each about 30 times the Sun's radius. The best days to take spectra are close: 15 to 26 January 2027, when the two stars differ by about 78 km/s.**

The finding says that giants were assumed from colors and distances, without spectra. Public spectra exist. Gaia DR4 has 45 single spectra of this star, and LAMOST has two nights at medium resolution. We used them together with the light.

| | This work | Finding |
|---|---|---|
| Period | 180.981 ± 0.004 d | 180.974 ± 0.004 d |
| Eccentricity | 0.30 ± 0.01 | not given |
| Tilt | 86.9 ± 0.1° | – |
| Share of the light, star 2 | 0.49 (0.47 to 0.54) | – |
| Speed gap, 17 December 2018 | 54.4 km/s | – |
| Both speed swings together | 66.4 ± 1.6 km/s | – |
| Both masses together | 4.8 ± 0.3 suns | – |
| Star 1 (in front at the first eclipse) | 2.5 ± 0.25 suns, 29 ± 1.3 solar radii | – |
| Star 2 | 2.3 ± 0.25 suns, 30 ± 1.5 solar radii | – |
| Distance between the stars | 227 ± 5 solar radii | – |

**How the numbers were found**

1. **Shape from the light.** ZTF, ASAS-SN and Gaia light (2,865 half-day means) fixes the eccentricity, the tilt and the sizes of the stars relative to the orbit.
2. **Two stars in the LAMOST spectrum.** On 17 December 2018 the lines are clearly double. Two moved copies of a real giant fit with a misfit of 3,758, one copy gives 7,214. So both stars are cool giants with similar spectra. Star 2 gives 0.56 of the light there.
3. **Scale.** The gap on that night and the shape from the light give the sum of both swings. The mean speed of the pair, from 19 Gaia visits when the lines overlap, splits the sum between the stars.

**More eclipses.** ASAS-SN was not used in the finding. All instruments together show 21 first and 18 second eclipses, from August 2015 to 26 December 2026. Each is at least 0.2 mag deep in at least one instrument.

**Dates to watch**

| What | When (UTC) |
|---|---|
| Largest speed gap, about 78 km/s | 20 January 2027 (above 75 km/s from 15 to 26 January) |
| Second eclipse, middle | 6 March 2027, 09:00 ± 2 h |
| First eclipse, middle | 25 June 2027, 21:00 ± 2 h |

The finding gives the same day, 6 March 2027.

## Controls

- **Gaia spectra, on their own.** Each has a signal of only about 5 times the noise. We moved two copies of one unknown spectrum along the orbit, without LAMOST. Best swings: 25.8 and 36.3 km/s, together 62. Drawing the visits again gives 65 (55 to 73) together. This agrees with the 66.4 from LAMOST. At the LAMOST speeds the Gaia fit is almost as good (gain 83 against 85).
- **Two stars or one.** The gain over a star at rest is 85 for two stars. One moving star reaches only 30.
- **Shuffled dates.** In 100 shuffles of the Gaia dates the gain is 10 in the middle case and 36 at most.
- **Wrong dates.** We shifted the orbit by 39 steps of 4.5 days. The middle gain is 26. Shifts of 4.5 and 9 days late do slightly better than the true date (92 and 89). All other shifts do worse. So these spectra know the date of the orbit to about 10 days, and the eclipses know it far better.
- **Invented LAMOST pairs.** With gaps of 20, 35, 50 and 65 km/s we got back 20.2, 34.8, 49.6 and 65.0, within 0.6 to 1.7 km/s.
- **Single giants fitted as pairs.** In 45 tests the misfit drops by a factor of 1.00 in the middle case and 1.55 at most. For this star it is 1.92.
- **Each color arm alone.** The gap is 54.0 km/s in the blue arm and 54.6 in the red arm.
- **Speed scale.** LAMOST and Gaia speeds of 29 other stars from the same night agree within 0.1 km/s in the middle, with a scatter of 1.6 km/s.
- **Gaia's own star fit.** It gives log g 1.82 from colors and distance. Our masses and sizes give 1.87.

## Tests that did not settle anything

- **Which star is heavier.** The mass of star 2 over star 1 is 0.91, with a range from 0.79 to 1.03. Equal masses are possible.
- **Which star is larger.** Two families of solutions fit the light equally well, with star 1 or star 2 slightly larger. Only the sum of the sizes is firm.
- **Second LAMOST night, 12 January 2019.** It is much weaker. It gives a gap of about 31 km/s where the orbit expects 22. Two stars fit only a little better than one (3,627 against 3,699). We did not use it.

## Limits

- The mass scale rests mainly on one good LAMOST night. The Gaia spectra support it, but less precisely.
- The real Gaia spectra scatter more than our invented ones: 10 km/s per swing against 2 to 3. We do not know why. We quote the larger errors.
- The stars are modeled as round. At closest approach each radius is almost a fifth of the distance, so the stars are slightly stretched. That was only followed with a free wave in each color.
- We took 1.3 km/s as the error of the LAMOST gap, from the invented pairs and the spread between ten comparison giants.
- Our first list of LAMOST stars was cut short by a time limit. We fetched a full list for the speed scale. The ten comparison giants still come from the short list. Masses moved by less than 0.04 suns.
- The other five stars were not tested here.

## Earlier work

Kovalev et al. (2024, MNRAS 527, 521) named this star as a candidate with two sets of lines, from LAMOST spectra. They gave no orbit. The period and the eclipses come from the finding.

## Next steps

- Take one spectrum with a resolution of about 10,000 or more between 15 and 26 January 2027. With the mean speed of the pair it gives both masses at once. A second one near 7 to 31 May or in mid July 2027 would check it.
- Image the star every clear night from 25 February to 16 March 2027, in two colors, for the second eclipse.
