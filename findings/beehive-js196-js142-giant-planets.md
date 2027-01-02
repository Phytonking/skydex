---
id: beehive-js196-js142-giant-planets
name: "JS 196 and JS 142"
short_description: "Two giant planets at one star of the Beehive cluster and a third candidate at another, from public HARPS-N speeds"
claim: "Public HARPS-N speeds (2013 to 2017) of two Sun-like stars in the Beehive cluster (Praesepe, M44) show three orbits. JS 196 (EPIC 211958260, 73 nights): 42.04 ± 0.03 days with 46 ± 3 m/s, at least 0.69 ± 0.05 Jupiters, and 113.8 ± 0.3 days with 40 ± 2 m/s, at least 0.83 ± 0.06 Jupiters. JS 142 (EPIC 212021375, 71 nights): 76.3 ± 0.2 days with 26 ± 3 m/s, at least 0.50 ± 0.06 Jupiters. Kepler light curves give the rotation (9.4 and 8.9 days). With star-spot noise tied to that rotation, none of 4,722 made-up sets without a planet come near the real score of JS 196, and 1 of 5,023 reaches that of JS 142, which is about 7% after counting all 349 stars searched. A second AI model that attacked the result agrees on both planets of JS 196 and calls JS 142 b unsure, so JS 142 b is a candidate. All signals are equally strong in three colours and with a second way to measure speeds, and keep their timing between the two halves of the data. Gaia DR4 positions rule out stars and heavy brown dwarfs. All data come from one telescope. We found no earlier publication of these planets. Test: the speed of JS 196 should swing by about 150 m/s (112 to 188) between February and May 2027, and about 25 nights should show both orbits again. Corrected on 2 January 2027: an earlier forecast for two fixed dates was too confident. Not reviewed by an astronomer."
claim_type: candidate
kind: exoplanet
uat:
  - Exoplanets
  - Radial velocity
  - Open star clusters
  - Extrasolar gaseous giant planets
  - Exoplanet detection methods
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 129.443213
  dec_deg: 19.599242
identifiers:
  - "JS 196"
  - "EPIC 211958260"
  - "TIC 307678358"
  - "Gaia DR3 664283526315590656"
  - "JS 142"
  - "EPIC 212021375"
  - "TIC 195191757"
  - "Gaia DR3 664600804138934400"
summary_rows:
  - label: JS 196 b
    value: "42.0 days"
    dim: "at least 0.69 ± 0.05 Jupiters"
  - label: JS 196 c
    value: "113.8 days"
    dim: "at least 0.83 ± 0.06 Jupiters"
  - label: JS 142 b (candidate)
    value: "76.3 days"
    dim: "at least 0.50 ± 0.06 Jupiters"
  - label: nights used
    value: "73 and 71"
    dim: "HARPS-N, 2013 to 2017"
  - label: age of the cluster
    value: "about 650 million years"
  - label: distance from Earth
    value: "about 600 light-years"
reproduce:
  command: "cd beehive && python3 recheck.py"
  files:
    - path: findings/code/beehive-js196-js142-giant-planets/js196-c-folded.csv
      label: The numbers in the chart
    - path: findings/code/beehive-js196-js142-giant-planets/js196-speeds.csv
      label: Nightly speeds of JS 196
    - path: findings/code/beehive-js196-js142-giant-planets/js142-speeds.csv
      label: Nightly speeds of JS 142
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/41617a402d25d8fc9c387f002e26569bcc1c1124"
  data_inputs: "HARPS-N public archive at the TNG (line profiles and spectra); Kepler/K2 light curves (EVEREST); Gaia DR4 epoch positions"
credit:
  observed_by: "HARPS-N at the Telescopio Nazionale Galileo (GAPS open cluster survey); Kepler/K2; ESA Gaia"
  measured_by: "Speeds: TNG pipeline, and a second method by Mrigank with AI models. Orbits, tests and forecast: Mrigank with AI models"
  found_by: "Mrigank, with AI assistance (Claude Opus 5.6 for the search, measurement, tests and text; Gemini 4 Neon for the blind check; GPT-6.3 Astra for the attack). The observing team wrote in 2017 that it had unnamed planet candidates and may know these signals"
data:
  survey: "HARPS-N, Kepler/K2, Gaia DR4"
  release: "TNG public archive (2013 to 2017), K2 campaigns 5 and 18, Gaia DR4 (December 2026)"
  usage_rules: "Public data. Cite the TNG archive and the GAPS program, MAST/EVEREST and ESA/Gaia/DPAC."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive and SIMBAD"
    - "arXiv"
    - "GitHub, Skydex, Sciscape"
  result: "No earlier planet claim found at either star. Known giant planets in this cluster from speeds: Pr0201 b and Pr0211 b (arXiv:1207.0818) and Pr0211 c (arXiv:1602.00009). The GAPS team, which took the spectra, wrote in 2017 (arXiv:1708.04166) that a number of planet candidates had been identified and that some needed more data, without naming stars."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/beehive-js196-js142-giant-planets/js196-c-folded.csv", "x": "part_of_orbit", "y": ["first_half", "second_half"], "line": ["orbit"]}
    mode: "scatter"
    x_label: "Part of the 113.8-day orbit"
    y_label: "Speed of the star (m/s)"
    series:
      - label: "First half of the nights"
        style: points
        points:
          [[0.025, -32], [0.252, -28.1], [0.343, 5.6], [0.535, 30.1], [0.661, 29.7], [0.807, -6.1], [0.955, -20.9]]
      - label: "Second half"
        style: points
        points:
          [[0.08, -36.2], [0.377, 24.2], [0.51, 49.6], [0.655, 27.1], [0.76, 11.8], [0.899, -2.5]]
      - label: "Orbit"
        style: line
        points:
          [[0, -29.4], [0.021, -32.2], [0.042, -34.8], [0.062, -37], [0.083, -38.9], [0.104, -40.3], [0.125, -41], [0.146, -41],
           [0.167, -40.2], [0.188, -38.2], [0.208, -35.1], [0.229, -30.7], [0.25, -25.1], [0.271, -18.2], [0.292, -10.4], [0.312, -2],
           [0.333, 6.4], [0.354, 14.5], [0.375, 21.8], [0.396, 28], [0.417, 32.9], [0.438, 36.6], [0.458, 39.1], [0.479, 40.4],
           [0.5, 40.9], [0.521, 40.5], [0.542, 39.4], [0.562, 37.9], [0.583, 35.8], [0.604, 33.5], [0.625, 30.8], [0.646, 27.9],
           [0.667, 24.9], [0.688, 21.7], [0.708, 18.4], [0.75, 11.6], [0.792, 4.6], [0.812, 1], [0.833, -2.5], [0.854, -6.1],
           [0.896, -13.1], [0.938, -19.9], [0.958, -23.2], [0.979, -26.4], [1, -29.4]]
---

## Plain-language summary
The Beehive is a nearby cluster of stars that were born together about 650 million years ago. Only three giant planets had been found there from the speeds of their stars. In the public archive of a telescope in the Canary Islands we found two more at one star and a third candidate at another. The stars have big spots, which can fake a planet, so most of the work went into ruling that out.

## Introduction
Planets in star clusters have known ages, which helps to learn when giant planets reach their orbits. The GAPS team observed about 60 stars in three clusters with HARPS-N and published a second planet at Pr0211. The spectra of the other stars are public. We searched all 349 stars with at least 20 nights in the public HARPS-N archive. JS 196 and JS 142, both in the Beehive, stand out.

## Methods
Speeds come from the observatory's line profiles, and again from our own comparison of each spectrum with the star's average. Star-spot noise is described by a Gaussian process that returns with the rotation and fades. Kepler light curves fix the rotation at 9.4 days (JS 196) and 8.9 days (JS 142). To ask how often spots alone look like planets, we made sets of speeds with the same nights and noise but no planet, and searched each one like the real data, refitting the noise with and without orbits. The rules were written down before each test.

## Results

| Swing (m/s) | JS 196 b, 42.0 days | JS 196 c, 113.8 days | JS 142 b, 76.3 days |
|---|---|---|---|
| First half of the nights | 29 ± 5 | 31 ± 5 | 23 ± 4 |
| Second half | 48 ± 4 | 44 ± 4 | 25 ± 4 |
| Blue, green, red light | 39 ± 5, 33 ± 7, 37 ± 4 | 38 ± 4, 36 ± 7, 37 ± 5 | 25 ± 3, 23 ± 2, 24 ± 2 |
| Second way to measure speeds | 41 ± 3 | 40 ± 2 | 27 ± 3 |

**Spots alone.** JS 196: none of 4,722 made-up sets come near the real score (42.5; best 28.4). JS 142: 1 of 5,023 reaches the real score of 18.6.

**Other checks.** The timing agrees between the halves within 3% of an orbit. Line shapes and the light of hydrogen, calcium and sodium show nothing at these periods. The signals stay without the nights near a bright Moon, without any one season and without any one night. Gaia sees no wobble, which limits the true masses to 24, 10 and 22 Jupiters. Kepler sees no crossings.

**Blind check.** A second AI model (Gemini 4 Neon) got the speeds of five stars without names. Two were made up and one was a real cluster star without a known signal. From the speeds alone it called JS 142 "one planet, 76.4 days" and JS 196 "two planets, 42.04 and 113.85 days". It called both made-up stars "no planet" and the last one undecided, later "no planet".

## Discussion
**What could be wrong.** All speeds come from one telescope. The Keck archive has three public nights of these stars, too few and too rough to test the orbits. JS 142 b is weaker: counting all 349 stars, the chance that spots fake such a signal somewhere is about 7%. In a first version, where spots could turn at any pace, it was 15% and missed our limit of 10%; the version with Kepler's rotation was written down after that and before it was run. An orbit of 1.011 days fits JS 142 almost as well (about 7 to 1 against), and planets of this mass so close in are very rare, but the speeds alone cannot decide. A little scattered sunlight in the JS 142 spectra varies weakly with the same period; the signal stays without those nights. The swing of JS 196 b differs between the halves by 2.8 errors, which missed our limit of 2.5. The two planets of JS 196 pull at each other: about half of the edge-on orbits that fit last 100,000 years, and eight of twelve good fits with rounder orbits lasted the full million years we ran, so the pair can survive but the more oval orbits are unlikely. No astronomer has reviewed this, and AI models working on the same data are not independent confirmation.

**A second AI model attacked the result.** GPT-6.3 Astra wrote its own program to measure the speeds and found the same three orbits, with at least 0.60 ± 0.06, 0.79 ± 0.07 and 0.49 ± 0.05 Jupiters. None of its 100,000 made-up stars with moving spots matched JS 196 or JS 142; with very large and long-lived spots it was 1 and 8. It rates JS 196 b and c as holding and JS 142 b as unsure.

**It can be checked this spring.** The speed of JS 196 (visual magnitude 12.3) should move by about 150 m/s between its highest and lowest point from February to May 2027 (95% range over 15 fits: 112 to 188). Spots can also be large, so the test is to hold both periods, leave the timing free and see whether both orbits come back. In made-up stars, 25 nights told planets from spots in 97 of 100 cases.

**Correction, 2 January 2027.** The first version said that JS 196 should speed up by 114 to 157 m/s between 22 February and 24 April 2027. That range was too narrow. Other fair fits to the same nights give anything from a small fall to a rise of about 140 m/s for those dates.
