---
parent: tic-468697251-9d
id: three-light-curves-show-the-dips-on-this-star
title: "Three TESS light curves show the 9.26-day dips of TIC 468697251, and they are on this star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-31
summary: "A simpler method finds the dips at 11.3, 7.7 and 6.6 sigma in three sets of TESS light curves. The light is lost at the star, not at the bright pair 44 arcsec away. Sector 78, not used in the entry, fits the prediction but is too weak to prove it."
reproduce:
  command: cd findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/tap.py
      label: "Asks the Gaia archive"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/lc.py
      label: "Light curves from raw images"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/lc.txt
      label: "Its output"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/dip.py
      label: "Measures one dip"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/dip.txt
      label: "Noise in each sector"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/real.py
      label: "All predicted dips, sector 78, shifted clocks"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/real.txt
      label: "Its output"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/dips.csv
      label: "Depth of every dip"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/blind.py
      label: "Blind period search"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/blind.txt
      label: "Its output"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/more.py
      label: "Neighbour light, length, odd and even"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/more.txt
      label: "Its output"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/pos.py
      label: "Place of the lost light"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/pos.txt
      label: "Its output"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/plot.py
      label: "Plot data"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/p_spoc.csv
      label: "Plot: official light"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/p_qlp.csv
      label: "Plot: QLP"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/p_own.csv
      label: "Plot: own light"
    - path: findings/followups/tic-468697251-9d/code/three-light-curves-show-the-dips-on-this-star/p_model.csv
      label: "Plot: mean dip"
  data_inputs: "TESS cutouts, TESS-SPOC and QLP light curves (MAST), Gaia DR4 (ESA)"
plot:
  mode: scatter
  x_label: "Hours from the predicted time"
  y_label: "Change of light (ppm)"
  series:
    - label: "Official light"
      color: "#2563EB"
      style: points
      points:
        - [-10.0, 146.0]
        - [-9.5, 70.0]
        - [-9.0, -93.0]
        - [-8.5, 110.0]
        - [-8.0, -66.0]
        - [-7.5, -256.0]
        - [-7.0, -137.0]
        - [-6.5, -157.0]
        - [-6.0, 245.0]
        - [-5.5, -122.0]
        - [-5.0, -142.0]
        - [-4.5, 119.0]
        - [-4.0, 144.0]
        - [-3.5, 138.0]
        - [-3.0, 73.0]
        - [-2.5, 136.0]
        - [-2.0, -126.0]
        - [-1.5, -303.0]
        - [-1.0, -556.0]
        - [-0.5, -968.0]
        - [0.0, -902.0]
        - [0.5, -882.0]
        - [1.0, -629.0]
        - [1.5, -290.0]
        - [2.0, 17.0]
        - [2.5, -194.0]
        - [3.0, -6.0]
        - [3.5, -18.0]
        - [4.0, -55.0]
        - [4.5, -71.0]
        - [5.0, -116.0]
        - [5.5, 336.0]
        - [6.0, -124.0]
        - [6.5, 27.0]
        - [7.0, 47.0]
        - [7.5, 123.0]
        - [8.0, -169.0]
        - [8.5, 170.0]
        - [9.0, -92.0]
        - [9.5, 194.0]
        - [10.0, 41.0]
    - label: "QLP"
      color: "#D97706"
      style: points
      points:
        - [-10.0, 352.0]
        - [-9.5, 90.0]
        - [-9.0, -130.0]
        - [-8.5, -120.0]
        - [-8.0, -80.0]
        - [-7.5, -139.0]
        - [-7.0, -116.0]
        - [-6.5, -222.0]
        - [-6.0, -36.0]
        - [-5.5, -31.0]
        - [-5.0, 100.0]
        - [-4.5, 165.0]
        - [-4.0, 332.0]
        - [-3.5, 142.0]
        - [-3.0, 337.0]
        - [-2.5, -114.0]
        - [-2.0, -85.0]
        - [-1.5, -29.0]
        - [-1.0, -611.0]
        - [-0.5, -971.0]
        - [0.0, -779.0]
        - [0.5, -699.0]
        - [1.0, -832.0]
        - [1.5, -266.0]
        - [2.0, -314.0]
        - [2.5, -200.0]
        - [3.0, -93.0]
        - [3.5, -105.0]
        - [4.0, -94.0]
        - [4.5, -52.0]
        - [5.0, 122.0]
        - [5.5, 267.0]
        - [6.0, -161.0]
        - [6.5, -29.0]
        - [7.0, 62.0]
        - [7.5, 37.0]
        - [8.0, -87.0]
        - [8.5, 143.0]
        - [9.0, -53.0]
        - [9.5, 89.0]
        - [10.0, -8.0]
    - label: "Own light, corrected for neighbours"
      color: "#7C3AED"
      style: points
      points:
        - [-10.0, 239.0]
        - [-9.5, 120.0]
        - [-9.0, -76.0]
        - [-8.5, 131.0]
        - [-8.0, -20.0]
        - [-7.5, -225.0]
        - [-7.0, -246.0]
        - [-6.5, -391.0]
        - [-6.0, -40.0]
        - [-5.5, -141.0]
        - [-5.0, 110.0]
        - [-4.5, 104.0]
        - [-4.0, 384.0]
        - [-3.5, 280.0]
        - [-3.0, 325.0]
        - [-2.5, 51.0]
        - [-2.0, 138.0]
        - [-1.5, 74.0]
        - [-1.0, -621.0]
        - [-0.5, -794.0]
        - [0.0, -713.0]
        - [0.5, -730.0]
        - [1.0, -797.0]
        - [1.5, -145.0]
        - [2.0, 23.0]
        - [2.5, 35.0]
        - [3.0, -77.0]
        - [3.5, -140.0]
        - [4.0, -360.0]
        - [4.5, -201.0]
        - [5.0, 54.0]
        - [5.5, 227.0]
        - [6.0, -104.0]
        - [6.5, -64.0]
        - [7.0, 122.0]
        - [7.5, 118.0]
        - [8.0, -145.0]
        - [8.5, 282.0]
        - [9.0, -105.0]
        - [9.5, 267.0]
        - [10.0, -152.0]
    - label: "Mean dip"
      color: "#059669"
      style: line
      points:
        - [-10.0, -0.0]
        - [-9.9, -0.0]
        - [-9.8, -0.0]
        - [-9.7, -0.0]
        - [-9.6, -0.0]
        - [-9.5, -0.0]
        - [-9.4, -0.0]
        - [-9.3, -0.0]
        - [-9.2, -0.0]
        - [-9.1, -0.0]
        - [-9.0, -0.0]
        - [-8.9, -0.0]
        - [-8.8, -0.0]
        - [-8.7, -0.0]
        - [-8.6, -0.0]
        - [-8.5, -0.0]
        - [-8.4, -0.0]
        - [-8.3, -0.0]
        - [-8.2, -0.0]
        - [-8.1, -0.0]
        - [-8.0, -0.0]
        - [-7.9, -0.0]
        - [-7.8, -0.0]
        - [-7.7, -0.0]
        - [-7.6, -0.0]
        - [-7.5, -0.0]
        - [-7.4, -0.0]
        - [-7.3, -0.0]
        - [-7.2, -0.0]
        - [-7.1, -0.0]
        - [-7.0, -0.0]
        - [-6.9, -0.0]
        - [-6.8, -0.0]
        - [-6.7, -0.0]
        - [-6.6, -0.0]
        - [-6.5, -0.0]
        - [-6.4, -0.0]
        - [-6.3, -0.0]
        - [-6.2, -0.0]
        - [-6.1, -0.0]
        - [-6.0, -0.0]
        - [-5.9, -0.0]
        - [-5.8, -0.0]
        - [-5.7, -0.0]
        - [-5.6, -0.0]
        - [-5.5, -0.0]
        - [-5.4, -0.0]
        - [-5.3, -0.0]
        - [-5.2, -0.0]
        - [-5.1, -0.0]
        - [-5.0, -0.0]
        - [-4.9, -0.0]
        - [-4.8, -0.0]
        - [-4.7, -0.0]
        - [-4.6, -0.0]
        - [-4.5, -0.0]
        - [-4.4, -0.0]
        - [-4.3, -0.0]
        - [-4.2, -0.0]
        - [-4.1, -0.0]
        - [-4.0, -0.0]
        - [-3.9, -0.0]
        - [-3.8, -0.0]
        - [-3.7, -0.0]
        - [-3.6, -0.0]
        - [-3.5, -0.0]
        - [-3.4, -0.0]
        - [-3.3, -0.0]
        - [-3.2, -0.0]
        - [-3.1, -0.0]
        - [-3.0, -0.0]
        - [-2.9, -0.0]
        - [-2.8, -0.0]
        - [-2.7, -0.0]
        - [-2.6, -0.0]
        - [-2.5, -0.0]
        - [-2.4, -0.0]
        - [-2.3, -0.0]
        - [-2.2, -0.0]
        - [-2.1, -0.0]
        - [-2.0, -0.0]
        - [-1.9, -0.0]
        - [-1.8, -0.0]
        - [-1.7, -0.0]
        - [-1.6, -0.0]
        - [-1.5, -148.0]
        - [-1.4, -445.0]
        - [-1.3, -741.0]
        - [-1.2, -741.0]
        - [-1.1, -741.0]
        - [-1.0, -741.0]
        - [-0.9, -741.0]
        - [-0.8, -741.0]
        - [-0.7, -741.0]
        - [-0.6, -741.0]
        - [-0.5, -741.0]
        - [-0.4, -741.0]
        - [-0.3, -741.0]
        - [-0.2, -741.0]
        - [-0.1, -741.0]
        - [-0.0, -741.0]
        - [0.1, -741.0]
        - [0.2, -741.0]
        - [0.3, -741.0]
        - [0.4, -741.0]
        - [0.5, -741.0]
        - [0.6, -741.0]
        - [0.7, -741.0]
        - [0.8, -741.0]
        - [0.9, -741.0]
        - [1.0, -741.0]
        - [1.1, -741.0]
        - [1.2, -741.0]
        - [1.3, -741.0]
        - [1.4, -445.0]
        - [1.5, -148.0]
        - [1.6, -0.0]
        - [1.7, -0.0]
        - [1.8, -0.0]
        - [1.9, -0.0]
        - [2.0, -0.0]
        - [2.1, -0.0]
        - [2.2, -0.0]
        - [2.3, -0.0]
        - [2.4, -0.0]
        - [2.5, -0.0]
        - [2.6, -0.0]
        - [2.7, -0.0]
        - [2.8, -0.0]
        - [2.9, -0.0]
        - [3.0, -0.0]
        - [3.1, -0.0]
        - [3.2, -0.0]
        - [3.3, -0.0]
        - [3.4, -0.0]
        - [3.5, -0.0]
        - [3.6, -0.0]
        - [3.7, -0.0]
        - [3.8, -0.0]
        - [3.9, -0.0]
        - [4.0, -0.0]
        - [4.1, -0.0]
        - [4.2, -0.0]
        - [4.3, -0.0]
        - [4.4, -0.0]
        - [4.5, -0.0]
        - [4.6, -0.0]
        - [4.7, -0.0]
        - [4.8, -0.0]
        - [4.9, -0.0]
        - [5.0, -0.0]
        - [5.1, -0.0]
        - [5.2, -0.0]
        - [5.3, -0.0]
        - [5.4, -0.0]
        - [5.5, -0.0]
        - [5.6, -0.0]
        - [5.7, -0.0]
        - [5.8, -0.0]
        - [5.9, -0.0]
        - [6.0, -0.0]
        - [6.1, -0.0]
        - [6.2, -0.0]
        - [6.3, -0.0]
        - [6.4, -0.0]
        - [6.5, -0.0]
        - [6.6, -0.0]
        - [6.7, -0.0]
        - [6.8, -0.0]
        - [6.9, -0.0]
        - [7.0, -0.0]
        - [7.1, -0.0]
        - [7.2, -0.0]
        - [7.3, -0.0]
        - [7.4, -0.0]
        - [7.5, -0.0]
        - [7.6, -0.0]
        - [7.7, -0.0]
        - [7.8, -0.0]
        - [7.9, -0.0]
        - [8.0, -0.0]
        - [8.1, -0.0]
        - [8.2, -0.0]
        - [8.3, -0.0]
        - [8.4, -0.0]
        - [8.5, -0.0]
        - [8.6, -0.0]
        - [8.7, -0.0]
        - [8.8, -0.0]
        - [8.9, -0.0]
        - [9.0, -0.0]
        - [9.1, -0.0]
        - [9.2, -0.0]
        - [9.3, -0.0]
        - [9.4, -0.0]
        - [9.5, -0.0]
        - [9.6, -0.0]
        - [9.7, -0.0]
        - [9.8, -0.0]
        - [9.9, -0.0]
        - [10.0, -0.0]
evidence:
  - label: "Mean depth"
    value: "745 +- 66 ppm (official), 706 +- 92 (QLP), 694 +- 105 (own, corrected for neighbours)"
  - label: "Other clock shifts"
    value: "nothing above 3.2 sigma"
  - label: "Blind search, official light"
    value: "9.2558 days at 10.9 sigma; shifted copies at most 7.6"
  - label: "Sector 78, two unused dips"
    value: "319 +- 277 ppm in our light, about 440 expected"
  - label: "Place"
    value: "2.71 +- 0.28 electrons per second lost at the star, 0.45 +- 0.28 at the bright pair"
---

## Findings

**The dips are real, and they belong to this star. We measured them again with a simpler method in three different sets of TESS light curves, and all three show them. TESS also saw the star in sector 78, which the entry does not use. The light there agrees with the entry's prediction, but it is too weak to prove it.**

### Three light curves, one signal

At each predicted time we fitted a 3.1-hour dip together with a cubic curve for the star's own waves, using half a day of light on each side. There is no Gaussian process and no choice of good dips. The error comes from the same fit at all other times of the sector.

| Light curve | Mean depth | Strength | Largest strength at other clock shifts |
|---|---|---|---|
| Official (TESS-SPOC) | 745 ± 66 ppm | 11.3 sigma | 2.3 |
| QLP | 706 ± 92 ppm | 7.7 sigma | 2.8 |
| Our own, from raw images | 429 ± 65 ppm | 6.6 sigma | 3.2 |

The entry gives 712 ± 69 ppm. Our own value is lower because our mask also collects light from a bright pair of stars 44 arcsec away. Gaia brightnesses say that only about 62% of the light in our mask comes from the star. Corrected for this, our depth is 694 ± 105 ppm. This also supports the entry's guess about its own raw-image value (529 ± 58 ppm).

The three sets are not fully independent, because they start from the same images.

### Sector 78

The star was two pixels from the edge of the chip, and the good data cover 14 days (April and May 2024). Two predicted dips fall into them. We fixed our method before we read them.

| Light curve | Dip at BTJD 3437.28 | Dip at 3446.54 | Mean |
|---|---|---|---|
| Our own | 376 ± 391 ppm | 261 ± 391 ppm | 319 ± 277 ppm |
| QLP | 767 ± 940 ppm | 1111 ± 940 ppm | 939 ± 665 ppm |

Our own light curve should show about 440 ppm there, because of the neighbours. So both values fit. But about 20% of other clock shifts give dips just as deep. This sector neither confirms nor contradicts the planet.

### Blind search

We searched all periods from 5 to 20 days without using the entry's clock.

| Light curve | Best period | Strength | Upside down | 12 copies with shifted sectors |
|---|---|---|---|---|
| Official | 9.2558 days | 10.9 | 6.4 | at most 7.6 |
| QLP | 9.2558 days | 8.1 | 7.7 | at most 7.8 |

The official light finds the period clearly. In QLP it is also first, but only just above noise. QLP alone would not have been enough for a claim.

### The light is lost at the star

We measured the lost light in small masks (1.3 pixels) at the star and at other places.

| Place | Lost light (electrons per second) |
|---|---|
| **The star** | **2.71 ± 0.28** |
| Bright pair, 44 arcsec, G 13.4 each | 0.45 ± 0.28 |
| 42 arcsec, G 17.9 | −0.03 ± 0.13 |
| 46 arcsec, G 16.8 | 0.51 ± 0.15 |
| 64 arcsec, G 17.7 | 0.03 ± 0.15 |
| Four empty places, 45 arcsec | −0.17 to 0.45 |

The 46 arcsec star shows a little lost light, but one of the empty places shows as much. So this is most likely light of the main star that spills over. The bright pair is ruled out as the source.

### Other checks

| Check | Official | QLP |
|---|---|---|
| Even and odd dips (ppm) | 738 ± 86, 754 ± 102 | 752 ± 126, 654 ± 135 |
| Half a cycle later | −18 ± 67 | −3 ± 89 |
| Best length of the dip | 3.1 hours | 2.5 to 3.1 hours |
| Sectors 18 to 25 | 822 ± 117 | 527 ± 232 |
| Sectors 52 to 73 | 761 ± 119 | 744 ± 130 |
| Sectors 79 to 86 (QLP: from 78) | 667 ± 107 | 733 ± 157 |

Everything agrees with one planet-sized dip that stays the same from 2019 to 2024.

## Limits

- We tested the dips, not the nature of the planet. A faint star hidden very close to the bright one is still possible, as the entry says.
- One dip alone has an error of 260 to 600 ppm (QLP in sector 78: 970), so no single dip is convincing.
- Our 12 shifted copies cannot measure a very small chance. The entry has a better calculation for that.
- We tried dip lengths from 1.5 to 6 hours only after we had seen the signal at 3.1 hours.
- A first run of our even and odd test used wrong dip lengths because of a programming error. The numbers above are from the corrected run.

## Next steps

- The next dips are on 3 January at 15:46, 12 January at 21:55 and 22 January 2027 at 04:04 (sun frame). The entry gives the same times within 2 minutes.
- A sharp image, to look for a hidden star.
- Precise speeds. The star is bright enough (V 12), but its spots will disturb them.
