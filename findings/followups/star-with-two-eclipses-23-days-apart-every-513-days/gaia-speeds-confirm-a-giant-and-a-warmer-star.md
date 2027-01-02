---
parent: star-with-two-eclipses-23-days-apart-every-513-days
id: gaia-speeds-confirm-a-giant-and-a-warmer-star
title: "Gaia DR4 1817778593741639168: Gaia speeds confirm the 513-day orbit of a giant and a smaller, warmer star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "Confirmed with Gaia data the finding did not use: the star jumps from about 35 to 93 km/s at closest approach, 513 days apart. Speeds, light and positions fit one orbit. A giant is paired with a smaller, warmer star. Next eclipses: 13 April and 6 May 2027."
reproduce:
  command: cd findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/chart.csv
      label: The numbers in the chart
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/run.sh
      label: "Runs every test"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/lc.py
      label: "Light near every eclipse"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/lc.txt
      label: "Output"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/joint.py
      label: "One orbit for speeds and light"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/joint.txt
      label: "Output"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/mc.py
      label: "Uncertainties, sizes, next eclipses"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/mc.txt
      label: "Output"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/blind.py
      label: "Orbit from the speeds alone"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/blind.txt
      label: "Output"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/pair.py
      label: "Search for the lines of the partner"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/pair.txt
      label: "Output"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/ap.py
      label: "Reads Gaia positions"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/posi.py
      label: "Gaia positions against the orbit"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/posi.txt
      label: "Output"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/chk.py
      label: "Eclipse by eclipse, and checks"
    - path: findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/chk.txt
      label: "Output"
  data_inputs: "Gaia DR4 single speeds, positions, spectra and photometry (ESA); ZTF light curves (IRSA); ASAS-SN Sky Patrol V3"
evidence:
  - label: "Period"
    value: "513.276 +- 0.014 d, finding 513.3 +- 0.4 d"
  - label: "Stretch of the orbit (eccentricity)"
    value: "0.825 +- 0.002, Gaia 0.87 +- 0.22"
  - label: "Speed of the giant"
    value: "92 to 95 km/s in three visits at closest approach, mean 37 km/s"
  - label: "First eclipse"
    value: "20.7% deep, 2.7 d long, flat for 1.2 d"
  - label: "Second eclipse"
    value: "16.1% deep, 3.6 d long"
  - label: "Gaia positions, misfit with and without the orbit"
    value: "60 and 469 for 85 passes"
  - label: "Next eclipses (UTC)"
    value: "2027-04-13 04:00 and 2027-05-06 00:00, each +- 2 hours"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/star-with-two-eclipses-23-days-apart-every-513-days/code/gaia-speeds-confirm-a-giant-and-a-warmer-star/chart.csv", "x": "x", "y": ["s2"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Days from closest approach"
    y_label: "Speed along the line of sight (km/s)"
    series:
      - label: "Gaia visits"
        style: points
        points:
          [[-246.9, 34.2], [-246.9, 31.4], [-231.8, 30.2], [-176.3, 29.6], [-172.5, 30.6], [-172.3, 28.3], [-159.8, 32.9], [-159.8, 32.1],
           [-159.5, 33.2], [-153.3, 36.5], [-128.2, 33.3], [-125.7, 29.7], [-125.5, 24.8], [-124.6, 34.8], [-112, 44.5], [-94.3, 35.1],
           [-74.8, 29.5], [-74.7, 28.7], [-74.1, 30.5], [-41.1, 38], [-39.3, 36.3], [-25.9, 41.6], [-25.8, 37.4], [-0.9, 91.7],
           [-0.8, 93.3], [-0.7, 94.7], [13.3, 63.3], [27.3, 49], [27.4, 48.9], [44.7, 46.6], [55.2, 35.5], [55.5, 36.1],
           [92.1, 38.4], [133.1, 33.5], [144.4, 33.5], [151.6, 26.7], [164.5, 38], [164.6, 31.3], [173.1, 31.9], [250.1, 39.7]]
      - label: "Joint orbit"
        style: line
        points:
          [[-250, 31.49], [-230, 31.31], [-200, 31.13], [-160, 31.11], [-140, 31.23], [-130, 31.34], [-110, 31.67], [-100, 31.92],
           [-90, 32.25], [-80, 32.68], [-70, 33.27], [-60, 34.07], [-50, 35.23], [-40, 37], [-37, 37.71], [-33, 38.87],
           [-31, 39.55], [-29, 40.33], [-26, 41.71], [-24, 42.81], [-23, 43.42], [-21, 44.81], [-20, 45.6], [-19, 46.46],
           [-18, 47.41], [-17, 48.45], [-16, 49.6], [-15, 50.88], [-14, 52.3], [-13, 53.89], [-12, 55.68], [-11, 57.69],
           [-10, 59.97], [-9, 62.55], [-8, 65.47], [-7, 68.78], [-6, 72.48], [-5, 76.55], [-3, 85.29], [-2, 89.37],
           [-1, 92.65], [0, 94.65], [1, 95.09], [2, 94.04], [3, 91.82], [4, 88.89], [6, 82.33], [7, 79.16],
           [8, 76.2], [9, 73.47], [10, 71], [11, 68.75], [12, 66.72], [13, 64.87], [14, 63.2], [15, 61.67],
           [16, 60.28], [17, 59.01], [18, 57.84], [19, 56.76], [21, 54.84], [22, 53.99], [24, 52.44], [25, 51.74],
           [27, 50.47], [28, 49.89], [30, 48.83], [32, 47.87], [34, 47.01], [36, 46.23], [38, 45.51], [40, 44.86],
           [50, 42.26], [60, 40.4], [70, 39], [80, 37.89], [90, 36.99], [100, 36.24], [110, 35.61], [120, 35.07],
           [130, 34.59], [140, 34.18], [150, 33.81], [170, 33.18], [190, 32.68], [210, 32.26], [230, 31.92], [250, 31.65]]
---

## Findings

**The finding holds, and the orbit is now measured well. Gaia DR4 also holds 40 single speeds of this star, which the finding did not use. They show the star racing away at 92 to 95 km/s at closest approach, against about 35 km/s for most of the orbit. It did so in June 2017 and again in November 2018, 513 days apart. Speeds, eclipses and Gaia's positions all fit one orbit.**

**1. The orbit.** We fitted the speeds and all ZTF, ASAS-SN and Gaia light near the eclipses together. The model is two round stars on one stretched orbit.

| | This work | Finding | Gaia's listed orbit |
|---|---|---|---|
| Period | 513.276 ± 0.014 d | 513.3 ± 0.4 d | 516.2 ± 3.1 d |
| Eccentricity | 0.825 ± 0.002 | 0.87 (Gaia's) | 0.87 ± 0.22 |
| Tilt | 89.3 ± 0.5° | 97° (Gaia's) | 96.8 ± 5.7° |
| Gap between the eclipses | 22.84 ± 0.05 d | 22.7 d | – |
| Speed swing of the giant | 31.7 ± 1.2 km/s | – | – |

Gaia flagged its own orbit as poorly constrained. It was right within its errors.

**2. What the eclipses are.**

| | First | Second |
|---|---|---|
| What happens | the giant hides its partner fully | the partner crosses the giant |
| Days from closest approach | −8.8 | +14.1 |
| Light lost | 20.7 ± 0.6% | 16.1 ± 0.6% |
| Length | 2.7 ± 0.1 d | 3.6 ± 0.2 d |
| Flat bottom | 1.2 d | about 0.4 d |

The partner gives 21% of the light. Its radius is 0.4 times that of the giant, and each patch of its surface is 1.6 times brighter. So it is smaller and warmer. Gaia lists 4,880 K for the two together.

If both weigh the same, each has 1.22 (1.09 to 1.37) suns. The giant's radius is then 9.0 solar radii and the partner's 3.6. At closest approach they are 64 solar radii apart, seven times the giant's radius.

**3. Three eclipses the finding does not list.** All are in ASAS-SN.

| Eclipse | Date | Light seen | Model |
|---|---|---|---|
| Second | late November 2018, 5 readings | 84.9 ± 1.2% | 85.4% |
| First, only its edge | 1 April 2020, 3 readings | 95.3 ± 0.9% | about 96% |
| Second | 9 December 2025, 3 readings | 83.6 ± 1.5% | 84.4% |

The one of December 2025 is the newest and came on time.

**4. Next eclipses.** The finding says about 13 April and 5 May 2027, give or take two days. We get:

- First: 13 April 2027, 04:00 UTC, ± 2 hours. It lasts from 11 to 14 April.
- Second: 6 May 2027, 00:00 UTC, ± 2 hours. It lasts from 4 to 7 May.

## Controls

- **Speeds alone.** Without any light, the speeds give a period of 513.3 ± 1.4 days and an eccentricity of 0.89 ± 0.04. They put the eclipses at 922.1 ± 3.9 and 933.2 ± 3.0 (BJD − 2457000). Seen: 915.7 and 938.6. Both are within two errors. Without an orbit the misfit of the speeds is 913, with it 34, for 40 speeds.
- **Gaia's positions.** They were not used in the fit. With only the size and direction of the path free, the misfit drops from 469 to 60 for 85 passes. The same orbit at 76 wrong dates gives 168 to 465.
- **Repeat runs.** Six separate runs of the error estimate agree within a tenth of the quoted errors.

## Tests that did not settle anything

- **Masses from the positions.** The light of the pair moves on a path of 0.225 ± 0.010 mas. For two equal stars we expect 0.17 to 0.20 mas, depending on the small correction to Gaia's parallax. Taken at face value the path asks for a giant of only 0.28 suns and a partner of 0.65. Stars that light could not have grown old enough to swell. So something is off by 2 to 3 errors, perhaps the speeds, and we give no mass ratio.
- **Lines of the partner.** We searched the 40 Gaia spectra for a second star. The best match has a speed swing of 32 km/s, as equal masses would give. But it is hardly better than chance: gain 4.3, against up to 3.7 in 60 invented sets without a partner. A partner with the same kind of lines and 21% of the light would have given about 14 or more in nearly all of 75 planted sets. So its lines are probably weaker or broader than the giant's. A first, simpler search was useless, because the giant's own broad lines swamped it.

## Limits

- Gaia's single speeds need 2.25 km/s of extra error. The partner's light may pull them a little, so the real swing could be some percent larger. We did not correct for that.
- Most eclipses were seen on one to three nights. The depths are averages over green, red and Gaia light.
- The edge darkening of both stars was fixed at 0.65.
- We did not check for spots or for heating at closest approach.
- The finding's night of 20 June 2024 (78.5% of the light) is missing in the ZTF file we got. It fits our model (79.3%) but was not used.

## Next steps

- Take nightly images from 10 to 15 April and 3 to 8 May 2027. Hourly images on the edges would give the sizes.
- Take two or three spectra between 19 and 25 April 2027. Closest approach is on 22 April, and the two stars then differ most in speed, by 105 to 115 km/s if they weigh the same. That gives both masses directly.
