---
parent: koi-2275-16d
id: dip-is-on-the-star-with-a-hint-of-an-offset
title: "KOI-2275.01: the dip is on its star, with a hint of a half arcsecond offset"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Official Kepler star images put the lost light on KIC 7124026, not on the giant or the faint star beside it. The transit is clean and 13.5 hours long. But the light seems lost 0.5 arcsec west of the star, a hint of 2 to 3 sigma, so a hidden star stays possible."
reproduce:
  command: cd findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/chart.csv
      label: The numbers in the chart
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/tap.py
      label: "Gaia archive query"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/run.sh
      label: "Runs every test"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/lc.py
      label: "Strength of the dip"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/lc.txt
      label: "Output"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/shape.py
      label: "Length and track"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/shape.txt
      label: "Output"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/edge.py
      label: "Steepness of the edges"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/edge.txt
      label: "Output"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/blind.py
      label: "Blind search"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/blind.txt
      label: "Output"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/pix.py
      label: "Which star loses the light"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/pix.txt
      label: "Output"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/where.py
      label: "Tests of the half arcsecond"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/where.txt
      label: "Output"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/why.py
      label: "Orbit and hidden star"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/why.txt
      label: "Output"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/count.py
      label: "Chance of a hidden star"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/count.txt
      label: "Output"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/rv.py
      label: "Swing in Gaia speeds"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/rv.txt
      label: "Output"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/c_fold.csv
      label: "Plot: folded light"
    - path: findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/c_fit.csv
      label: "Plot: fitted transit"
  data_inputs: "Kepler light curves, target pixel files and official PRF star images (MAST); Gaia DR4 stars and epoch speeds (ESA)"
evidence:
  - label: "Bright giant as the source"
    value: "excluded: fit worse by 302; planted dips look different"
  - label: "Faint star at 1.9 arcsec"
    value: "excluded: fit worse by 137"
  - label: "Place of the lost light"
    value: "0.5 arcsec west of the star, 2 to 3 sigma"
  - label: "Length"
    value: "13.5 h (95%: 13.0 to 14.5); round orbit allows 8.1"
  - label: "Partner in Gaia speeds"
    value: "none above about 70 Jupiters"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/koi-2275-16d/code/dip-is-on-the-star-with-a-hint-of-an-offset/chart.csv", "x": "x", "y": ["s2"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Hours from the middle of the dip"
    y_label: "Change of light (ppm)"
    series:
      - label: "67 dips folded, this check"
        style: points
        points:
          [[-29.5, -12.3], [-28.5, -5.4], [-27.5, -2.8], [-26.5, -16.8], [-25.5, 1.6], [-24.5, -8.3], [-23.5, -5.6], [-22.5, 3.1],
           [-21.5, -11], [-20.5, -6.9], [-19.5, -10.3], [-18.5, 0.1], [-17.5, 4.7], [-16.5, 25.2], [-15.5, -2.1], [-14.5, -3.6],
           [-13.5, 30.5], [-12.5, 18.9], [-11.5, 34.6], [-10.5, 16.2], [-9.5, 24.5], [-8.5, 21.2], [-7.5, 20.9], [-6.5, -35.6],
           [-5.5, -126.1], [-4.5, -123.4], [-3.5, -144.8], [-2.5, -122.4], [-1.5, -163.6], [-0.5, -148.2], [0.5, -157.8], [1.5, -153.6],
           [2.5, -175.1], [3.5, -144.7], [4.5, -133.9], [5.5, -144.5], [6.5, -57.8], [7.5, 17.8], [8.5, -5.5], [9.5, -6.5],
           [10.5, -16.8], [11.5, -27.1], [12.5, -12.9], [13.5, -3.8], [14.5, -18.7], [15.5, -15], [16.5, -15.7], [17.5, -2.8],
           [18.5, -17], [19.5, -3.1], [20.5, -9.9], [21.5, 4.3], [22.5, -9.8], [23.5, 13.3], [24.5, 1.2], [25.5, 14.4],
           [26.5, -6.1], [27.5, 25.2], [28.5, 1.2], [29.5, 4.1]]
      - label: "Fitted transit"
        style: line
        points:
          [[-30, 0], [-7, 0], [-6.75, -15.1], [-6.5, -63], [-6.25, -100.6], [-6, -110.6], [-5.75, -117.8], [-5.5, -123.5],
           [-5.25, -128.2], [-5, -132.2], [-4.75, -135.7], [-4.5, -138.7], [-4.25, -141.4], [-4, -143.8], [-3.75, -145.9], [-3.25, -149.4],
           [-3, -150.9], [-2.75, -152.2], [-2.5, -153.3], [-2, -155.2], [-1.75, -156], [-1.25, -157.2], [-1, -157.6], [-0.5, -158.2],
           [0, -158.4], [0.5, -158.2], [1, -157.6], [1.25, -157.2], [1.75, -156], [2.25, -154.3], [2.5, -153.3], [2.75, -152.2],
           [3, -150.9], [3.25, -149.4], [3.75, -145.9], [4, -143.8], [4.25, -141.4], [4.5, -138.7], [4.75, -135.7], [5, -132.2],
           [5.25, -128.2], [5.5, -123.5], [5.75, -117.8], [6, -110.6], [6.25, -100.6], [6.5, -63], [6.75, -15.1], [7, 0],
           [30, 0]]
---

## Findings

**The entry is right: NASA rejected KOI-2275.01 for the wrong reason. Kepler's own star images put the lost light on KIC 7124026, and not on the bright giant or the faint star beside it. The dip is a clean transit, 13.5 hours long with steep edges. But the lost light seems to lie half an arcsecond west of the star. This is a hint, no more, but it keeps the idea of a hidden star alive.**

| | Entry | This check |
|---|---|---|
| Strength | 14 to 18 sigma | 12 to 17 sigma in 5 of 6 versions, 8 in the sixth |
| Depth (ppm) | 150 | 161 corrected light, 148 raw light |
| Length (hours) | 13.4 ± 0.15 | 13.5 (95%: 13.0 to 14.5) |
| Light lost by the star (electrons per second) | 10.4 ± 1.1 | 11.0 ± 0.6 |
| Faint star at 1.9 arcsec, fit worse by | 53 | 137 |
| Giant at 9.8 arcsec, fit worse by | 91 | 302 |
| Longest transit on a round orbit (hours) | 8.2 | 8.1 (7.3 to 9.0) |
| Least stretch of the orbit | about 0.45 | 0.45 (0.33 at the edge of the errors) |

A blind search from 3 to 60 days finds the same signal: 14.8 at 15.74 days. Shuffled light reaches 7.9 at most.

### Which star

The entry measured the shape of the star images in the same pixels. We used a different source, the official image files that NASA made for each detector. Then we planted dips on each star and looked at what comes out.

| Dip on | Free place of the lost light (arcsec) | Which star fits best |
|---|---|---|
| Real dips | 0.5 west | the target; the giant is worse by 302, the faint star by 137 |
| Planted on the target | 0 | the target; the giant is worse by 300 (258 to 349), the faint star by 109 (77 to 136) |
| Planted on the faint star | 2 east | the faint star; the target is worse by 235 |
| Planted on the giant | 2 east, 9 north | the giant; the target is worse by 243 |

The real dips look like a dip on the target. They look like neither of the others.

### Half an arcsecond to the west

On a finer grid, the lost light lies 0.5 arcsec west of the star. Dips planted on the star scatter by 0.14 arcsec. We see the shift in all four places on the detector (0.3 to 1.0 west) and in both halves of the data.

We tried to make it go away. With wider star images, simpler noise, or without the pixels of the giant, it stays at 0.5 to 0.8 arcsec. But it improves the fit by only 5 to 12 in chi-square. And the same recipe misplaces the star itself by about 0.2 arcsec, and by more in some quarters. So we call it a hint of 2 to 3 sigma. The entry's own range (0 to 0.5 west) agrees with it.

### Why so long?

- **A stretched orbit.** If we use the known orbits of single planets as a guide, 0.5% of transits would be this long. If the planet had close neighbours, it would be far rarer.
- **A hidden star.** On a round orbit, the star must have only 0.04 times the Sun's density, or up to 0.09 if the dark body is large. That is a swollen star, about 2.3 to 3 Suns wide or more. It must be 4.5 to 7 magnitudes fainter than KIC 7124026, so it would stand about 10 kpc away or more, behind the star. Such stars are rare. Any star of that brightness falls within 0.8 arcsec by luck in about 0.5% of cases.
- **A faint partner star** of KIC 7124026 is denser than the star itself. It would need an even more stretched orbit. This does not help.

Both ways out are unlikely, and we cannot choose between them.

## Controls

- **Other start times.** 150 other clocks give at most 59 ppm.
- **Odd and even dips.** 174 and 166 ppm.
- **Steep edges.** If the dip came from two stars of similar size, the edges would be slanted. Size ratios of 0.6 and more fit worse by 11 or more. Ratios up to 0.3 are allowed.
- **Smeared dips.** Steep edges also show that the length does not come from dips that arrive early or late.
- **No second signal.** With the dips cut out, the best other period is no stronger than in shuffled light (8.4 against 7.9, at 3.82 days).
- **Speeds.** 39 single Gaia speeds show a swing of 0.2 km/s with the clock. Shuffled dates give 2.6 in the middle. A swing above about 5 km/s would stand out, so no partner above about 70 Jupiters orbits at this period.

## Tests that did not settle anything

- **Track across the star.** Every track from the middle to close to the edge fits equally well.
- **Gaia's image quality numbers** show a single star. But Gaia would probably miss a star 5 magnitudes fainter at half an arcsecond.

## Limits

- We used the same Kepler data as the entry. The star images and the code are independent.
- The official star images miss 1 to 8% of the light in the pixels, depending on the quarter.
- We chose the finer position test after the first one put the best place 1 arcsec west.
- We used 67 dips, 10 fewer than the entry, because our rule for gaps is stricter.

## Next steps

- A sharp image with adaptive optics would settle it. It should look for a star 4.5 to 7 magnitudes fainter, about 0.5 arcsec west.
- If nothing is there, this is probably a planet of about 2.6 Earth radii on a stretched orbit.
- The next dips are near 12 January 21:50 and 28 January 2027 15:40 UTC, each ± 1.4 hours. They are too shallow for most telescopes on the ground.
