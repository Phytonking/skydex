---
parent: fourteen-stars-with-deep-or-repeated-fadings
id: asas-sn-confirms-six-one-is-faint-now
title: "ASAS-SN confirms six of the fourteen fading stars, and one of them was still faint in December 2026"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "ASAS-SN confirms the fadings of six stars, four of them seen before by only one part of one ZTF camera. One star, Gaia DR4 2298656949109480448, faded again in 2026 and had lost about 27% of its light in December 2026. A spectrum now would help."
reproduce:
  command: cd findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/chart.csv
      label: The numbers in the chart
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/run.sh
      label: "Runs every test"
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/tap.py
      label: "Gaia archive query"
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/ev.py
      label: "ASAS-SN during the ZTF events"
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/ev.txt
      label: "Output"
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/curve.py
      label: "Night by night, and search for other fadings"
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/curve.txt
      label: "Output"
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/slope.py
      label: "ASAS-SN against ZTF, with neighbours"
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/slope.txt
      label: "Output"
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/now.py
      label: "The star that is faint now"
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/now.txt
      label: "Output"
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/events.py
      label: "Recovery, rhythm, recent state"
    - path: findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/events.txt
      label: "Output"
  data_inputs: "ASAS-SN Sky Patrol V3; ZTF nights attached to the finding; Gaia DR3 star list (ESA)"
evidence:
  - label: "Clearly confirmed by ASAS-SN"
    value: "6 of the 9 stars it has"
  - label: "Faint now"
    value: "Gaia DR4 2298656949109480448, 0.71 +- 0.02 of normal in December 2026"
  - label: "Its seven neighbours, December 2026"
    value: "0.98 to 1.02"
  - label: "285394121485783808, ASAS-SN against ZTF loss"
    value: "slope 1.01 +- 0.08"
  - label: "285394121485783808, recovery"
    value: "exponential, 5.7 +- 0.4 d"
  - label: "4185606983283430016"
    value: "two more dips, March 2022; rhythm 22.7 d"
  - label: "4301016538419333376"
    value: "also faint in May and June 2016"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/fourteen-stars-with-deep-or-repeated-fadings/code/asas-sn-confirms-six-one-is-faint-now/chart.csv", "x": "x", "y": ["s2", "s3"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Light of Gaia DR4 2298656949109480448, 1 = normal"
    series:
      - label: "ZTF green"
        style: points
        points:
          [[2019.438, 1.035], [2019.535, 1.027], [2019.594, 1.028], [2019.689, 1.031], [2019.769, 1.029], [2019.854, 1.023], [2019.924, 1.026], [2020.266, 1.029],
           [2020.339, 1.023], [2020.415, 1.02], [2020.499, 1.015], [2020.589, 1.01], [2020.667, 1.008], [2020.748, 1.012], [2020.828, 1.009], [2020.913, 1.014],
           [2020.971, 1.017], [2021.154, 1.001], [2021.254, 1.008], [2021.326, 1.011], [2021.42, 1.006], [2021.494, 1.003], [2021.573, 1.011], [2021.661, 1.004],
           [2021.726, 1.002], [2021.823, 0.999], [2021.88, 0.984], [2022.149, 0.992], [2022.264, 1.003], [2022.313, 0.994], [2022.395, 0.987], [2022.481, 0.985],
           [2022.559, 0.985], [2022.646, 0.987], [2022.735, 0.984], [2022.807, 0.989], [2022.889, 0.991], [2022.959, 0.98], [2023.135, 0.984], [2023.221, 0.979],
           [2023.304, 0.985], [2023.383, 0.986], [2023.475, 0.987], [2023.546, 0.987], [2023.626, 0.979], [2023.706, 0.984], [2023.783, 0.987], [2023.856, 0.991],
           [2023.938, 0.985], [2024.159, 0.999], [2024.219, 0.951], [2024.299, 0.971], [2024.362, 0.98], [2024.452, 0.961], [2024.544, 0.957], [2024.616, 0.951],
           [2024.698, 0.951], [2024.796, 0.955], [2024.867, 0.964], [2024.946, 0.964], [2025.142, 0.926], [2025.202, 0.917], [2025.27, 0.898], [2025.354, 0.873],
           [2025.444, 0.824], [2025.519, 0.749], [2025.597, 0.604], [2025.681, 0.594], [2025.769, 0.72]]
      - label: "ASAS-SN"
        style: points
        points:
          [[2017.797, 1.017], [2017.88, 0.903], [2017.962, 1.007], [2018.29, 1.125], [2018.372, 1.026], [2018.454, 1.043], [2018.537, 0.986], [2018.619, 1.005],
           [2018.701, 1.011], [2018.783, 1.029], [2018.865, 1.018], [2018.947, 1.033], [2019.029, 0.974], [2019.276, 1.022], [2019.358, 1.032], [2019.44, 1.023],
           [2019.522, 1.002], [2019.604, 1.041], [2019.687, 1.008], [2019.769, 1.002], [2019.851, 1.009], [2019.933, 1.016], [2020.015, 1.06], [2020.261, 0.977],
           [2020.344, 1.052], [2020.426, 1.026], [2020.508, 1.005], [2020.59, 0.996], [2020.672, 1.014], [2020.754, 1.03], [2020.836, 1.024], [2020.919, 1.05],
           [2021.001, 0.993], [2021.165, 0.912], [2021.247, 1.008], [2021.329, 1.019], [2021.411, 0.998], [2021.493, 0.983], [2021.576, 1.002], [2021.658, 1.01],
           [2021.74, 0.97], [2021.822, 0.998], [2021.904, 0.979], [2021.986, 1.03], [2022.151, 1.01], [2022.233, 0.99], [2022.315, 0.982], [2022.397, 0.979],
           [2022.479, 0.986], [2022.561, 0.966], [2022.643, 0.974], [2022.726, 0.982], [2022.808, 1.009], [2022.89, 0.949], [2023.218, 1.038], [2023.3, 0.995],
           [2023.383, 0.999], [2023.465, 0.986], [2023.547, 1], [2023.629, 0.982], [2023.711, 0.989], [2023.793, 0.98], [2023.875, 1.009], [2023.958, 1.143],
           [2024.04, 1.133], [2024.286, 0.975], [2024.368, 1], [2024.45, 0.908], [2024.533, 0.946], [2024.615, 0.953], [2024.697, 0.941], [2024.779, 0.95],
           [2024.861, 0.966], [2024.943, 0.972], [2025.025, 1.024], [2025.19, 0.948], [2025.272, 0.784], [2025.354, 0.877], [2025.436, 0.836], [2025.518, 0.727],
           [2025.6, 0.573], [2025.682, 0.575], [2025.765, 0.693], [2025.847, 0.841], [2025.929, 0.801], [2026.011, 0.797], [2026.175, 0.703], [2026.257, 0.757],
           [2026.339, 0.768], [2026.422, 0.706], [2026.504, 0.78], [2026.586, 0.815], [2026.668, 0.798], [2026.75, 0.802], [2026.832, 0.755], [2026.914, 0.709],
           [2026.997, 0.735]]
      - label: "Seven neighbours, ASAS-SN"
        style: line
        points:
          [[2017.797, 1.024], [2017.88, 1.009], [2017.962, 1.006], [2018.29, 0.993], [2018.372, 0.997], [2018.454, 1.005], [2018.537, 0.997], [2018.619, 1.001],
           [2018.701, 0.997], [2018.783, 0.997], [2018.865, 1.002], [2018.947, 0.995], [2019.029, 1.014], [2019.276, 0.994], [2019.358, 1.002], [2019.44, 0.997],
           [2019.522, 1.003], [2019.604, 1.005], [2019.687, 1], [2019.769, 0.998], [2019.851, 1.001], [2019.933, 1.002], [2020.015, 0.994], [2020.261, 1],
           [2020.344, 0.991], [2020.426, 1], [2020.508, 0.993], [2020.59, 0.995], [2020.672, 0.992], [2020.754, 0.995], [2020.836, 1.009], [2020.919, 1.003],
           [2021.001, 1.005], [2021.165, 0.996], [2021.247, 0.999], [2021.329, 1.001], [2021.411, 0.996], [2021.493, 1.001], [2021.576, 0.998], [2021.658, 0.998],
           [2021.74, 1.001], [2021.822, 0.997], [2021.904, 1.002], [2021.986, 1.002], [2022.151, 0.988], [2022.233, 1.012], [2022.315, 1.008], [2022.397, 1.001],
           [2022.479, 1], [2022.561, 0.992], [2022.643, 0.996], [2022.726, 1.005], [2022.808, 0.999], [2022.89, 0.97], [2023.218, 1], [2023.3, 0.999],
           [2023.383, 0.993], [2023.465, 0.993], [2023.547, 0.998], [2023.711, 1.006], [2023.793, 1.001], [2023.875, 0.997], [2023.958, 1], [2024.04, 1.001],
           [2024.286, 1], [2024.368, 0.986], [2024.45, 0.993], [2024.533, 1.002], [2024.615, 1.002], [2024.697, 1.016], [2024.779, 1], [2024.861, 0.999],
           [2024.943, 0.995], [2025.025, 1.007], [2025.19, 0.998], [2025.272, 1.005], [2025.354, 0.994], [2025.436, 0.997], [2025.518, 1.017], [2025.6, 1.001],
           [2025.682, 0.996], [2025.765, 1.003], [2025.847, 0.993], [2025.929, 0.995], [2026.011, 0.998], [2026.175, 1.013], [2026.257, 0.997], [2026.339, 0.998],
           [2026.422, 1.002], [2026.586, 0.996], [2026.668, 1.003], [2026.75, 0.991], [2026.832, 1], [2026.914, 1.003], [2026.997, 1.003]]
---

## Findings

**The finding asked for a test with another survey. ASAS-SN has nine of the 14 stars, and it clearly saw the events of six of them. In four of the six, one part of one ZTF camera had been the only witness. Something new came up as well: Gaia DR4 2298656949109480448 is fading again. In December 2026 it had lost about 27% of its light, and it may still be faint today.**

We compared the lost light in ASAS-SN with the lost light in ZTF green on the same nights. A slope of 1 means the same loss. A smaller slope is expected when neighbours share the large ASAS-SN pixels.

| Star (Gaia DR4) | Event | Slope | Neighbour stars | Result |
|---|---|---|---|---|
| 285394121485783808 | February 2021 | 1.01 ± 0.08 | −0.04 to 0.11 | confirmed |
| 2298656949109480448 | 2025 | 1.08 ± 0.06 | −0.04 to 0.09 | confirmed, and it goes on |
| 4185606983283430016 | 2022 | 0.67 ± 0.05 | −0.05 to 0.09 | confirmed, started earlier |
| 4301016538419333376 | many | 0.60 ± 0.03 | −0.06 to 0.04 | confirmed, also in 2016 |
| 4265464792085799040 | August to September 2024 | 0.19 ± 0.02 | −0.08 to 0.00 | confirmed, strongly blended |
| 511462297796230656 | August 2024 | 1.19 ± 0.38 | −0.30 to 0.14 | confirmed, faint star |
| 199671006666144128 | September 2020 | 0.68 ± 0.19 | not tested | likely |
| 4212504061366170880 | 2025 | 0.32 ± 0.11 | not tested | weak support |
| 2067784624247060992 | many | 0.17 ± 0.05 | not tested | weak support |

**1. The star that is faint now: 2298656949109480448**

The finding follows it to December 2025, when about two thirds of the loss had come back. ASAS-SN shows what came next. All values are shares of the normal light.

| Time | This star | Seven neighbours |
|---|---|---|
| August and September 2025 | 0.57 ± 0.02 | 0.98 to 1.03 |
| November 2025 | 0.84 ± 0.03 | 0.96 to 1.09 |
| June 2026 | 0.71 ± 0.02 | 1.00 to 1.03 |
| September and October 2026 | 0.80 ± 0.02 | 0.97 to 1.03 |
| December 2026 | 0.71 ± 0.02 | 0.98 to 1.02 |

It has not been back to normal since early 2025. At declination +82 degrees it can be seen all year from the north.

**2. The quick drop: 285394121485783808**

ASAS-SN gives the same brightness as ZTF on the shared nights: 0.32 against 0.32 on 5 February 2021, 0.50 against 0.51 on 7 February, and 0.78 against 0.78 on 11 February. It adds nights that ZTF does not have, such as 6, 8 and 13 February. The star was at 0.90 ± 0.03 on 1 February and at 0.32 four days later. Then the lost light shrank by a factor of 2.7 every 5.7 ± 0.4 days. An exponential recovery fits better than a straight line (misfit 53 against 123 for 31 nights).

**3. The star with six or seven dips: 4185606983283430016**

The dips began before ZTF looked. ASAS-SN saw two more, near 1 and 14 March 2022. It also shows that the dip ZTF caught on 14 April had begun by 3 April. From March to August 2022 the best rhythm is 22.7 days, close to the finding's 22 days. After August no rhythm is left. In the years before and after, the star stayed within 5% of normal in half-year averages.

**4. Smaller points**

- 4265464792085799040: ASAS-SN fills the gap of ZTF in September 2024. The light was lowest around 1 to 6 September, was still low on 21 September, and was back by 30 September. The finding had only two nights for the recovery.
- 511462297796230656: three nights from 1 to 5 August 2024 give 0.02 ± 0.14 of the normal light. In 205 ten-day averages since 2018 this is the only fading.
- 4301016538419333376: a fading in May and June 2016, two years before ZTF, to between 0.42 and 0.51 of the normal light in V. The fading that the finding saw under way in October 2026 was nearly over in November (0.95 ± 0.08 and 0.98 ± 0.08).

## Controls

- **Neighbours.** For six stars we put up to seven stars of similar brightness, within 0.3 degrees, through the same steps. None of the 37 slopes comes near that of its star, except for noise in the faintest field, where one reaches −0.30.
- **Same camera.** For 2298656949109480448 each 30-day average was divided by the neighbours in the same ASAS-SN camera. Up to four cameras agree at a time.
- **Shuffled nights.** For the 22.7-day rhythm, none of 200 shuffles does as well. This test is a bit too kind, because nights close together are alike.
- **Other fadings.** We searched all ASAS-SN years, 2014 to 2026, in ten-day averages for losses above 12%. Only the events named here came up. Shorter or blended dips would be missed.

## Tests that did not settle anything

- Five stars are not in the ASAS-SN catalogue: 2069515702223617408, 2060500256639805952, 1821375375483136256, 264094652813473408 and 4152679912876404224. For them nothing changes.
- We did not find the cause of any fading. ASAS-SN has only one color at a time.

## Limits

- ASAS-SN pixels are 8 arcsec wide. Blended stars show too small a loss, so the depths of the finding stay the better ones.
- The three stars marked "likely" or "weak support" had no neighbour test, and their signals are 3 to 4 times the error.
- The normal light of 2298656949109480448 is the average up to early 2025. It had already faded by a few percent then, so the loss may be slightly larger.

## Next steps

- **Take a spectrum of 2298656949109480448 now, while it is faint** (magnitude about 16), and a second one after it recovers.
- Measure its brightness in two or more colors. Dust makes the loss larger in blue light.
