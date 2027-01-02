---
parent: five-asteroids-comet-activity-hendrik
id: tail-and-water-vapor-at-2010-ca54-in-may-2025
title: "2010 CA54 shows both signs of an active comet: a tail and water vapor"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "By our measurement 2010 CA54 had a tail on 15 and 16 May 2025 (Dark Energy Camera) and gave off about 2 kilograms of water vapor a second (SPHEREx). Both support the entry. 2013 BU1 was about 15 times as bright in spring 2026 as with the entry's H from before."
images:
  figure: findings/followups/five-asteroids-comet-activity-hendrik/assets/tail-and-water-vapor-at-2010-ca54-in-may-2025/tail.webp
  figure_caption: "2010 CA54 in the two deep pictures of the Dark Energy Camera (near-infrared, 80 seconds), each beside a star of about the same brightness. North is up, east is left, 24 arcseconds wide."
evidence:
  - label: "2010 CA54, tail"
    value: "15 and 16 May 2025: light on the east side, 0.26 ± 0.02 and 0.38 ± 0.02 of the light in the core"
  - label: "2010 CA54, water vapor"
    value: "(6.5 ± 1.2) × 10^25 molecules a second, 1.95 ± 0.35 kilograms, 4, 5 and 15 May 2025, 2.1 au from the Sun"
  - label: "Measured again without names"
    value: "Tail: yes for both deep pictures, no for all 20 stars. Water: yes for 2010 CA54 and a known comet, no for all six empty places"
  - label: "Weakest point"
    value: "Water: one clean picture on the short side of the band. Without it and without other colors 2.4 errors"
  - label: "2013 BU1, brightness"
    value: "April and May 2026: 14.9 ± 1.7 times as bright as with the entry's H of 17.9, or 2.9 magnitudes (entry: about 2.5)"
  - label: "2013 BU1, water vapor"
    value: "October 2025: none, at most 2.3 kilograms a second. Spring 2026: can't tell"
reproduce:
  command: python3 findings/followups/five-asteroids-comet-activity-hendrik/code/tail-and-water-vapor-at-2010-ca54-in-may-2025/check.py
  data_inputs: "The attached tables are enough. The pictures are public: Dark Energy Camera, proposal 2025A-729671, in NOIRLab's Astro Data Archive, and SPHEREx Level-2 images (QR3, doi:10.26131/IRSA662, and DR1, doi:10.26131/IRSA678) at IRSA"
  files:
    - path: findings/followups/five-asteroids-comet-activity-hendrik/code/tail-and-water-vapor-at-2010-ca54-in-may-2025/twelve-pictures.csv
      label: "The numbers in the chart"
    - path: findings/followups/five-asteroids-comet-activity-hendrik/code/tail-and-water-vapor-at-2010-ca54-in-may-2025/README.md
      label: "Files, method, tests, second count, order of the steps, sources"
    - path: findings/followups/five-asteroids-comet-activity-hendrik/code/tail-and-water-vapor-at-2010-ca54-in-may-2025/check.py
      label: "Counts the numbers of this text again (plain Python)"
    - path: findings/followups/five-asteroids-comet-activity-hendrik/code/tail-and-water-vapor-at-2010-ca54-in-may-2025/tail-and-stars.csv
      label: "Light beside 2010 CA54 and beside 185 comparison stars"
    - path: findings/followups/five-asteroids-comet-activity-hendrik/code/tail-and-water-vapor-at-2010-ca54-in-may-2025/tail-by-direction.csv
      label: "Light beside 2010 CA54 in steps of 30 degrees"
    - path: findings/followups/five-asteroids-comet-activity-hendrik/code/tail-and-water-vapor-at-2010-ca54-in-may-2025/nameless-tail.csv
      label: "The 24 nameless cases for the tail"
    - path: findings/followups/five-asteroids-comet-activity-hendrik/code/tail-and-water-vapor-at-2010-ca54-in-may-2025/light.csv
      label: "SPHEREx: light of both bodies and of the empty places in every picture"
    - path: findings/followups/five-asteroids-comet-activity-hendrik/code/tail-and-water-vapor-at-2010-ca54-in-may-2025/nameless-water.csv
      label: "The eleven nameless cases for the water"
    - path: findings/followups/five-asteroids-comet-activity-hendrik/code/tail-and-water-vapor-at-2010-ca54-in-may-2025/bands.csv
      label: "Shape of the two gas bands as SPHEREx sees them"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/five-asteroids-comet-activity-hendrik/code/tail-and-water-vapor-at-2010-ca54-in-may-2025/twelve-pictures.csv", "x": "color_micrometers", "y": ["light_mJy"], "err": "error_mJy", "by": "kind"}
    mode: "scatter"
    x_label: "Color (micrometers)"
    y_label: "Light in the circle (millijansky)"
    highlight_x: [2.6, 2.76]
    series:
      - label: "beside it"
        style: points
        points:
          [[2.5913, 0.123, 0.054], [2.7941, 0.104, 0.055], [2.802, 0.115, 0.033], [2.8091, 0.203, 0.059], [2.8704, 0.143, 0.027], [2.8742, 0.037, 0.055], [2.8786, 0.049, 0.043], [2.949, 0.045, 0.034]]
      - label: "in the water band"
        style: points
        points:
          [[2.6567, 0.316, 0.046], [2.6622, 0.347, 0.043], [2.7205, 0.395, 0.048], [2.7278, 0.287, 0.053]]
---

**By our measurement 2010 CA54 showed both signs of an active comet in May 2025: a tail, and about 2 kilograms of water vapor a second. Both support the entry.** Dust alone can also come from a collision or from fast spin, but water vapor means that ice evaporates. The Minor Planet Center lists the body as an asteroid.

We looked at two of Hendrik's five bodies with two other telescopes.

## The tail of 2010 CA54

The entry's light comes from 13 stacked pictures of one telescope, ZTF. It names pictures of the Dark Energy Camera in Chile as the next test. Four of them, from two nights, hold the body well. We took away the image of a star and measured what is left 2.5 to 7 arcseconds from the middle, on the side where the entry expects dust (east) and across from it, as a share of the light in the core.

| Picture, May 2025 | East side | Opposite side |
|---|--:|--:|
| 15 May, green, 50 seconds | 0.25 ± 0.05 | -0.02 ± 0.05 |
| 15 May, near-infrared, 80 seconds | 0.26 ± 0.02 | 0.01 ± 0.02 |
| 16 May, near-infrared, 80 seconds | 0.38 ± 0.02 | 0.07 ± 0.03 |
| 16 May, green, 50 seconds | 0.16 ± 0.16 | -0.09 ± 0.22 |

- **Mark fixed before:** 5 errors for all four together. Outcome: 26.
- **Direction:** 77 to 90 degrees (from north through east) in the two deep pictures, depending on how one counts. The entry has 86 ± 14 and expects old dust at 83 to 99.
- **Not a galaxy behind it:** the body moved 0.2 degrees between the nights, and the light went along.
- **Not its motion:** during a picture it moved up to 0.75 arcseconds. That leaves as much light on one side as on the other.
- **The errors** come from 31 to 75 stars of the same chip. One of the 42 in the second picture is really the track of a particle; without it the error stays at 0.02.
- The two nights differ by more than their errors, we don't know why. So "a quarter to two fifths" is safer than a mean.

## The water of 2010 CA54

SPHEREx, NASA's infrared space telescope, caught the body 2.1 au from the Sun (1 au: Earth's distance). Water vapor in sunlight glows at 2.6 to 2.76 micrometers. We took away the light of the same places on other days.

| | Light in a circle of 12.3 arcseconds, millijansky |
|---|--:|
| Four pictures in that band, 4, 5 and 15 May 2025 | 0.32, 0.35, 0.39 and 0.29 (error of each 0.05) |
| Eight pictures beside it, the same days | 0.10 on average |
| Sunlit dust in the band, from the light at 1.1 to 2.0 micrometers | 0.05 |

- **Marks fixed before:** 5 errors, two clean pictures, 3 errors without the strongest one. Outcome: 5.6, four, 4.4.
- The light sits on the body's place in all four, and a cloud fits it better than a point. No star is there on other days.
- The simple model makes the amount uncertain by about a factor of two. From the body's brightness we had expected four times as much. At three comets of the asteroid belt [Webb](https://arxiv.org/abs/2604.22932) saw 0.3 to 1.5 kilograms.

## Measured again without names

Other agents got the cut-out pictures without names and wrote their rules before they measured. This tests our measuring, not the telescopes.

- **Tail:** 24 pictures, turned and mirrored, 2010 CA54 in four of them and 20 comparison stars. Yes to its two deep pictures (9.7 and 11 errors), both pointing east. Its green pictures: "unclear" and too faint. No to all 20 stars.
- **Water:** eleven cases. Yes to 2010 CA54 (6.7 errors) and to the known comet [P/2018 VN2](https://skydex.org/spherex-dr1-qr3-comet-volatiles-outbursts). Another comet and two planted glows had 3.3 to 5.1 errors, "unclear" by those rules. Six empty places lay within 1.2 of zero.

## 2013 BU1

In April and May 2026 it was 14.9 ± 1.7 times as bright at 0.9 to 2.4 micrometers as it would be with the entry's H of 17.9 from before. That is 2.9 magnitudes, the entry has about 2.5 from visible light. Water: none in October 2025, at most 2.3 kilograms a second. In spring 2026 only one picture touches the band: can't tell.

## Weak points

- **Tail:** our first self-test failed. We had asked these short, moonlit pictures to show a planted tail of 4 in 100, and they can only show about 10. We changed that one number before we measured the body.
- **Tail:** four more pictures, of 16 to 19 May, weren't used. The body lies in a gap between chips or too close to an edge. We don't know what they show.
- **Water:** only one clean picture lies on the short side of the band. Without it the slope of the dust's light is open, and 2.4 errors are left. If all colors from 1.1 micrometers on set the dust, it is 4.7 (with that picture 4.6). We added this step after the result.
- **Water:** one of twelve empty places, beside 2013 BU1, reached 4.5 errors (allowed: 4), because of a star. Of 19 more, one reached 9, because of an unmarked dead pixel. Neither fault is there at 2010 CA54 itself.
- **Water:** by a slip we saw the bodies' numbers before those of the empty places. Marks and measuring didn't change.
- **Carbon dioxide** wasn't seen at 2010 CA54: at most 0.4 kilograms a second, from one picture at the band's edge. An [earlier search of ours](https://skydex.org/kondojiro-carbon-dioxide-june-2025) saw none at 2010 CA54 when it was 3.3 and 3.9 au from the Sun, and none at 2013 BU1 in the two visits used here.

**Still open:** when the dust came off, and for how long.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
