---
parent: theia-1040-eclipsing-triple-tilted-orbits
id: close-orbit-measured-angle-at-least-32
title: "Theia 1040 triple: the close orbit measured, and an angle of at least 32 degrees between the orbits"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The shape of the TESS eclipses alone puts the close orbit within 13 degrees of edge-on, with no assumed star sizes. The two orbits then differ by at least 32 degrees, not 20. Gaia spectra show that the bright star itself is eclipsed, by a companion of about 0.6 suns."
reproduce:
  command: cd findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32 && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/chart.csv
      label: The numbers in the chart
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/run.sh
      label: "Runs every test"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/tap.py
      label: "Gaia archive query"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/sunclock.py
      label: "TESS clock"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/psf.py
      label: "Light of the star alone, field stars fitted"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/psf.txt
      label: "Output"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/lc.py
      label: "Light curves and trends"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/lc.txt
      label: "Output"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/parity.py
      label: "Even and odd eclipses"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/parity.txt
      label: "Output"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/mid.py
      label: "Time of every eclipse in TESS"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/mid.txt
      label: "Output"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/eph.py
      label: "Reads the ZTF light curves"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/times.py
      label: "Eclipse times from ZTF and Gaia"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/times.txt
      label: "Output"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/astro.py
      label: "Wide orbit from the Gaia positions"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/astro.txt
      label: "Output"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/joint.py
      label: "Positions and eclipse times together"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/joint.txt
      label: "Output"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/harsh.py
      label: "Limits on the wide tilt"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/harsh.txt
      label: "Output"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/close.py
      label: "Model of the close pair"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/big.py
      label: "Scan over tilt, size and size ratio"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/big.txt
      label: "Output"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/rob.py
      label: "Checks of the close tilt, planted eclipses"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/rob.txt
      label: "Output"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/two.py
      label: "Loads the Gaia spectra"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/tpl.py
      label: "Template stars"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/spec.py
      label: "Swing and line width of the bright star"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/spec.txt
      label: "Output"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/wide.py
      label: "Speed of the whole pair"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/wide.txt
      label: "Output"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/lines.py
      label: "Chart data and masses"
    - path: findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/lines.txt
      label: "Output"
  data_inputs: "TESS full-frame cutouts, sectors 19, 59, 73 and 86 (MAST); ZTF light curves (IRSA); Gaia DR4 epoch photometry, single spectra and field stars (ESA); the 59 Gaia positions from the table of the entry"
evidence:
  - label: "Close orbit from edge-on (3 sigma)"
    value: "at most 13 degrees, from TESS eclipse shapes (entry: 23.5, assumed sizes)"
  - label: "Angle between the orbits"
    value: "at least 32 degrees from positions; about 40 with the eclipse times (entry: about 20)"
  - label: "Bright star"
    value: "swings by 74 +- 5 km/s in step with the eclipses; 261 in chi-squared, 300 shuffles at most 76"
  - label: "Close companion"
    value: "0.5 to 0.7 suns"
  - label: "Period"
    value: "1.6677 days; even and odd main eclipses differ by 0.0008 +- 0.0005 of the light"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/theia-1040-eclipsing-triple-tilted-orbits/code/close-orbit-measured-angle-at-least-32/chart.csv", "x": "x", "line": ["s1", "s2", "s3"]}
    mode: "scatter"
    x_label: "Distance of the orbit from edge-on (degrees)"
    y_label: "Misfit above the best (9 = 3 sigma)"
    series:
      - label: "Close orbit, TESS eclipses"
        style: line
        points:
          [[4, 12], [6, 4], [7, 1], [8, 0], [9, 0], [10, 1], [12, 9], [14, 22],
           [16, 28], [18, 41], [20, 47], [23, 58]]
      - label: "Wide orbit, positions alone"
        style: line
        points:
          [[36, 26.26], [39, 20.15], [42, 14.98], [45, 10.74], [48, 7.37], [51, 4.78], [54, 2.85], [57, 1.5],
           [60, 0.63], [63, 0.15], [66, 0], [69, 0.1], [72, 0.38], [75, 0.77], [78, 1.2], [81, 1.6],
           [84, 1.92], [87, 2.13], [89, 2.2]]
      - label: "Wide orbit, with eclipse times"
        style: line
        points:
          [[36, 41.94], [39, 33.13], [42, 25.75], [45, 19.65], [48, 14.67], [51, 10.67], [54, 7.51], [57, 5.07],
           [60, 3.23], [63, 1.91], [66, 1.01], [69, 0.44], [72, 0.12], [75, 0], [78, 0], [84, 0.2],
           [87, 0.34], [89, 0.49]]
---

## Findings

**The two orbits are tilted against each other by at least 32 degrees, more than the entry could show. The gain comes from the close orbit, which we measured in TESS data.** The entry had to assume star sizes, and with those the close orbit could lie up to 23.5 degrees from edge-on. The shape of the eclipses in four TESS sectors allows 13 degrees at most, whatever the sizes.

| 3-sigma limits | Entry | This check |
|---|---|---|
| Close orbit, distance from edge-on | 23.5 degrees at most (assumed sizes) | **13 degrees at most (measured)** |
| Wide orbit, distance from edge-on, same 59 positions | 46.5 degrees at least | 46.6 degrees at least |
| The same without the one visit that matters most | 44.6 degrees | 44.6 degrees |
| **Angle between the orbits** | about 20 degrees or more | **32 degrees or more** |
| The same with eclipse times added | – | about 40 degrees or more |
| The same with the tilt and error Gaia lists | 14 degrees | 24 degrees |

**The bright star is the eclipsed star.** The entry could not exclude an unrelated eclipsing pair hidden behind the star. In 34 Gaia spectra the bright star itself swings by 74 ± 5 km/s in step with the eclipses, and is on the far side when the main eclipse happens. Its lines fit a star slightly hotter than the Sun, broadened by 30 to 40 km/s. A star of 1.15 solar radii that always keeps one face to its companion would show 35. So the eclipses belong to this star.

**Period.** The entry left open whether the true period is twice as long. It is not. Even and odd main eclipses differ by 0.0008 ± 0.0005 of the light in TESS, and the bright star swings once in 1.6677 days. The second eclipse, 3 to 4% deep in TESS, comes half a turn later.

**Masses.** With 1.0 to 1.25 suns for the bright star, the close companion has 0.5 to 0.7 suns. The third star has about 0.4 if it gives no light.

## Eclipse times

If the pair circles a third star, its eclipses should come early and late in turn. At the best tilt the delay is only 0.8 minutes either way. An orbit 30 degrees from edge-on would give about 2.5.

We see no delay. All times fit a steady clock (chi-squared 12.8 for 12). This speaks against a wide orbit near edge-on. With 0.3 minutes added to the TESS errors, the wide orbit is at least 52.6 degrees from edge-on. With 0.15 minutes it is 59, with 0.6 it is 49. We do not rest the main result on this, for two reasons: the limit depends on the added error, and three of the four TESS sectors fall at nearly the same point of the wide orbit.

## Controls

- **Single sectors.** Sectors 59, 73 and 86 alone give a close tilt of at least 78.0, 79.5 and 77.0 degrees (90 is edge-on). Sector 19 alone has images of 30 minutes and gives no limit.
- **Other treatments.** A simple aperture gives 78.0. Two other values for the darkening at the edge of the stars give 78.1 and 78.5.
- **Planted eclipses.** We made eclipses with a tilt of 70, 74, 81 and 83 degrees and added the real leftovers, six sets each. At 74 the method gave a lower limit of 74.8 or 74.9, so it can be about one degree too high. Our main limit is 78.1 to 78.9 degrees. We therefore use 77.
- **Speeds.** The swing improves the fit by 261 in chi-squared. In 300 shuffles of the dates the best was 76. Six star types between F2 and G2 give 69 to 77 km/s.

## Tests that did not settle anything

- **Speed of the whole pair.** The pair should swing by about 4 km/s in 342 days at the best tilt, and by 9 if the orbit were edge-on. The spectra are too noisy: the result is 0.1 of the edge-on swing, with a 95% range from −0.9 to 1.8.

## Limits

- We used the entry's 59 positions as they are.
- The sizes of the two stars are not fixed by the eclipses. Size ratios from 0.5 to 2 fit almost equally well. The limit on the tilt covers all of them.
- The star's light varies by about 1% between eclipses, probably from spots. We let a slope run freely around each eclipse, but spots that are crossed during an eclipse are not modelled.
- The angle adds two 3-sigma limits, so it is on the safe side. Only the smallest angle is known. The true one may be much larger.

## Next steps

- About ten spectra good to 1 km/s, spread over one year, would show the pair's swing around the third star, and fix the masses.
- TESS sectors at other points of the 342-day orbit would make the eclipse times a real test.
