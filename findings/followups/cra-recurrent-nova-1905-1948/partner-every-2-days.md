---
parent: cra-recurrent-nova-1905-1948
id: partner-every-2-days
title: "A partner covers this star every 2.23 days: a swollen one, as in some recurrent novae"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-02"
summary: "TESS shows a deep dip every 2.23354 days, and four nights of another camera in May 2018 fit the clock fixed before. The orbit needs a swollen partner. That fits a recurrent nova, but also a nova with one known eruption or a black hole. A spectrum could decide."
evidence:
  - label: "From one dip to the next"
    value: "2.23354 ± 0.00003 days"
  - label: "Middle of a dip"
    value: "BTJD 1659.9351 + 2.233541 × N (barycentric Julian date minus 2,457,000), good to about 40 minutes in 2027"
  - label: "Fainter inside the dip, May 2018"
    value: "2.1 magnitudes (g), 1.6 (r), 1.0 (i), 1.0 (z)"
  - label: "Partner, distance, old peaks (rough)"
    value: "2.6 to 3.9 times the Sun's size, 11 to 31 kiloparsecs, absolute magnitude -6.3 to -8.7"
reproduce:
  command: python3 findings/followups/cra-recurrent-nova-1905-1948/code/partner-every-2-days/check.py
  data_inputs: "The attached tables are enough. They come from TESS's full pictures, the NOIRLab Source Catalog (second release) and Gaia DR4"
  files:
    - path: findings/followups/cra-recurrent-nova-1905-1948/code/partner-every-2-days/folded.csv
      label: The numbers in the chart
    - path: findings/followups/cra-recurrent-nova-1905-1948/code/partner-every-2-days/README.md
      label: "Files, method, tests, missed marks and sources"
    - path: findings/followups/cra-recurrent-nova-1905-1948/code/partner-every-2-days/check.py
      label: "Counts the numbers again (plain Python)"
    - path: findings/followups/cra-recurrent-nova-1905-1948/code/partner-every-2-days/dip_times.csv
      label: "Middles of the dips in five TESS sectors"
    - path: findings/followups/cra-recurrent-nova-1905-1948/code/partner-every-2-days/tess_half_hours.csv
      label: "TESS's light at the star in half hours"
    - path: findings/followups/cra-recurrent-nova-1905-1948/code/partner-every-2-days/dark_energy_camera.csv
      label: "The Dark Energy Camera's measurements"
    - path: findings/followups/cra-recurrent-nova-1905-1948/code/partner-every-2-days/gaia_visits.csv
      label: "Gaia's single visits"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/cra-recurrent-nova-1905-1948/code/partner-every-2-days/folded.csv", "x": "days_from_middle", "y": ["light"], "err": "plus_minus", "by": "years"}
    mode: "scatter"
    x_label: "Days from the expected middle of the dip"
    y_label: "Light against the time outside the dip (electrons per second)"
    series:
      - label: "2019 and 2021"
        style: points
        points:
          [[-1.077, 0.8, 0.7], [-0.997, 2, 0.5], [-0.917, 3.7, 0.8], [-0.838, 3.3, 0.8], [-0.758, 3.2, 1.1], [-0.678, 2.9, 1.1], [-0.598, 1.8, 0.9], [-0.519, 1.1, 1],
           [-0.439, 0.5, 0.9], [-0.359, 0.1, 0.8], [-0.279, -1.7, 0.9], [-0.199, -6, 0.9], [-0.12, -17.3, 0.7], [-0.04, -28.7, 0.9], [0.04, -26.8, 1.1], [0.12, -16.8, 0.8],
           [0.199, -7.5, 0.6], [0.279, -5.5, 0.6], [0.359, -4.3, 0.7], [0.439, -3, 0.7], [0.519, -2.9, 0.8], [0.598, -1.1, 0.8], [0.678, -1.2, 0.8], [0.758, -0.9, 0.7],
           [0.838, 0.3, 0.6], [0.917, 0, 0.5], [0.997, 0.8, 0.7], [1.077, 0, 0.7]]
      - label: "2023 and 2025"
        style: points
        points:
          [[-1.077, 2.7, 3], [-0.997, 1.1, 1.4], [-0.917, -0.3, 2.6], [-0.838, -2.8, 2.7], [-0.758, -2.4, 2.8], [-0.678, -1.6, 2.7], [-0.598, -1.8, 2.4], [-0.519, -2, 2.6],
           [-0.439, -0.1, 4.9], [-0.359, -0.6, 2], [-0.279, 0.4, 4.1], [-0.199, -4.3, 2.7], [-0.12, -14.5, 1.8], [-0.04, -19.8, 4], [0.04, -20.5, 3.7], [0.12, -13.3, 2.2],
           [0.199, -5.1, 2.4], [0.279, -4.5, 2.6], [0.359, -1.5, 3.1], [0.439, 0, 2.6], [0.519, 2.2, 2.8], [0.598, 3.1, 3], [0.678, 3.5, 2.9], [0.758, 5.4, 2.7],
           [0.838, 6.5, 3.2], [0.917, 2.3, 4.1], [0.997, 0.3, 2.1], [1.077, 0.8, 2]]
      - label: "2026"
        style: points
        points:
          [[-1.077, -0.3, 5.6], [-0.997, 0.8, 2.3], [-0.917, -1.6, 8.1], [-0.838, 6.8, 7], [-0.758, 1.9, 7.4], [-0.678, 2.4, 5.9], [-0.598, 3.3, 6.1], [-0.519, 5.1, 5],
           [-0.439, 6.2, 4.6], [-0.359, 5.4, 3.5], [-0.279, 4.7, 4.2], [-0.199, 1.3, 4], [-0.12, -3.5, 3.6], [-0.04, -11.5, 3.1], [0.04, -9.2, 3], [0.12, -3.1, 3.9],
           [0.199, 3.4, 5.1], [0.279, 6.6, 6], [0.359, 7.9, 7.3], [0.439, 5.6, 7.6], [0.519, 4.7, 5.3], [0.598, 2.4, 3.9], [0.678, -0.3, 4.1], [0.758, -0.6, 3.1],
           [0.838, -0.7, 2.1], [0.917, -3.2, 2.5], [0.997, -1.8, 6.2], [1.077, -2.3, 2.3]]
---

**Matt's star, Gaia DR4 4035419673531494272, is covered by a partner every 2.23354 ± 0.00003 days. For gas to flow in such a wide pair, the partner must be swollen, as in some recurrent novae. This doesn't prove repeated eruptions:** a nova with one known eruption and a black hole have such orbits, too.

**The beat.** The TESS satellite's pictures show a deep dip, about half a day long: clearly in 2019 and 2021, less clearly in 2023 and 2025. In 2026 our search alone found nothing, only a dip less than half as deep at the expected time. Half way between two dips there is none. Even and odd ones are equally deep and take more than half of the light, so two stars can't be taking turns in an orbit twice as long.

**A second measurement.** Another agent got the pixels of eight places without names and, with its own program, found 2.23353 ± 0.00004 days here, with the lost light within 3 arcseconds of the star. It used the same TESS pictures, so it checks our program, not nature. By its first, stricter rule the star would have been "unsure".

**A test that could have failed.** The Dark Energy Camera sees the star apart from its neighbors, except one 0.8 arcseconds away that is too faint to cause the dips. We fixed the clock and the mark, then loaded the brightnesses of May 2018 (magnitudes, higher is fainter):

| Night | On the clock | g | r | i | z |
|---|---|--:|--:|--:|--:|
| 10 May | in the dip | | | 17.3 | 17.2 |
| 12 May | outside | 16.5 | 16.5 | 16.3 | 16.3 |
| 19 May | in the dip | 18.6 | 18.1 | | |
| 21 May | outside, near its edge | 16.5 | 16.5 | | |

Two neighbors changed by less than 0.1. A wrong clock would pass in about 3.5 of 100 cases, the star's own restlessness in roughly 4 to 10. So this counts only together with TESS. A loss of 85% in green light is too much for a spot or a distorted star.

**What such orbits belong to**

| Star | Orbit in days | Kind |
|---|--:|---|
| U Scorpii | [1.23](https://arxiv.org/abs/1108.1215) | recurrent nova |
| V394 Coronae Australis | [1.52](https://arxiv.org/abs/0903.1349) | recurrent nova |
| GK Persei | [2.00](https://arxiv.org/abs/2107.06932) | nova of 1901, one eruption known |
| **This star** | **2.23** | |
| KT Eridani | [2.62](https://arxiv.org/abs/2210.10448) | nova of 2009. The paper calls it recurrent, but no earlier eruption has been seen |
| GRO J1655-40 | [2.62](https://arxiv.org/abs/astro-ph/0101337) | black hole, X-ray nova |

So the page's remark on an X-ray nova stays open.

**How far, how bright?** The partner should be 2.6 to 3.9 times the Sun's size and gives at most all the light of the star's faintest moment (G 19.7). With its color, that means roughly 11 to 31 kiloparsecs (36,000 to 101,000 light years). Matt's peaks of 1905 and 1948 reached about -6.3 to -8.7 in absolute magnitude. That is a nova's brightness and narrows the page's "brighter than about -4".

**What isn't shown.** We know of no spectrum and didn't measure the old plates. A spectrum could tell a white dwarf from a black hole, best in the bright state (Gaia's visits run from G 16.0 to 19.7), outside a dip. We found no earlier orbit (where we looked: README).

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
