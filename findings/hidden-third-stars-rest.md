---
id: hidden-third-stars-rest
name: "30 more hidden third stars in calm pairs, one of them probably a white dwarf"
short_description: "The last round of a search in close pairs: unseen companions that show in both positions and velocities"
claim: "We tested the remaining 3,072 stars in close pairs (0.6 arcsec apart or more) whose Gaia velocities scatter by more than 2 km/s, leaving out giants. In 30 of them, 96 to 332 pc away, positions and velocities show the same orbit around an unseen companion, with periods from 76 days to 3.0 years. ESA's table of pairs describes all 30 without any bending. Gaia DR4 1805643936736907648 probably circles a white dwarf of about 0.63 solar masses. We found no earlier orbit for 28; exopo.st lists the other two."
claim_type: new discovery
status: candidate
kind: triple stars with an unseen inner companion
uat:
- Trinary stars
- Astrometric binary stars
- Spectroscopic binary stars
- White dwarf stars
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 307.43442
  dec_deg: 16.13072
identifiers:
- TYC 5918-127-1
- UCAC4 292-060281
- UCAC4 120-158277
- TYC 4230-666-1
- TYC 4182-1382-1
- TYC 8880-394-1
- CD-54 933
- TYC 7270-1269-1
- LSPM J2041+0855
- TYC 7132-768-1
- BD-00 4016
- BD-17 1598
- CD-55 322
- HD 358962
- UCAC4 074-002173
- TYC 8972-17-1
- 2MASS J09440501-2032302
- Gaia DR4 5851346861478606848
- Gaia DR4 2995172409679563904
- Gaia DR4 5507214088654392832
- Gaia DR4 5460828059602422528
- Gaia DR4 6417596105697983232
- Gaia DR4 401591983480512896
- Gaia DR4 6425719641201416320
- Gaia DR4 2240138363298784000
- Gaia DR4 1805643936736907648
- Gaia DR4 67012244416106752
- Gaia DR4 1627312225976864128
- Gaia DR4 510734253607779840
- Gaia DR4 4677048033328784256
- Gaia DR4 4777774263484922368
- Gaia DR4 6171357285497544960
- Gaia DR4 1750863106345527296
- Gaia DR4 5545389093714283392
- Gaia DR4 4229745335687241216
- Gaia DR4 4818070746169587456
- Gaia DR4 2793773048049456640
- Gaia DR4 1584518992906813184
- Gaia DR4 2946657906512435200
- Gaia DR4 2236994481603160576
- Gaia DR4 4914048284387081728
- Gaia DR4 6884352058842649088
- Gaia DR4 4640058920278577280
- Gaia DR4 5799354255135481088
- Gaia DR4 5334339078036391296
- Gaia DR4 5665312448995930624
- Gaia DR4 4744101273208859008
summary_rows:
- label: Hidden third stars
  value: 30 among 3,072 stars tested
  dim: 28 without an earlier orbit that we could find
- label: Periods
  value: 76 days to 3.0 years
  dim: eccentricities above 0.9 are less certain
- label: Velocities
  value: chi-square 4,963 for constant velocities, 826 for the orbits
  dim: 823 velocities of 30 stars
- label: False alarms
  value: 0 of 30
  dim: same search with each star's velocities shuffled
- label: White dwarf candidate
  value: 0.63 solar masses if dark, every 195 days
  dim: Gaia DR4 1805643936736907648, 179 pc; the chart shows its velocities
reproduce:
  files:
  - path: findings/code/hidden-third-stars-rest/hidden_third_stars_3.csv
    label: All 30 stars with orbits and masses
  - path: findings/code/hidden-third-stars-rest/chart.csv
    label: The numbers in the chart
  - path: findings/code/hidden-third-stars-rest/PROTOCOL.md
    label: Rules set before looking
  - path: findings/code/hidden-third-stars-rest/pick_stars.py
    label: Picks the 3,072 stars
  - path: findings/code/hidden-third-stars-rest/predict_velocities.py
    label: Predicts velocities from positions
  - path: findings/code/hidden-third-stars-rest/joint_fit.py
    label: Joint fit of positions and velocities
  - path: findings/code/hidden-third-stars-rest/neighbour_light_test.py
    label: Test of light from the neighbour
  - path: findings/code/hidden-third-stars-rest/shuffled_velocity_control.py
    label: False-alarm test
  - path: findings/code/hidden-third-stars-rest/shuffled_velocity_control.txt
    label: Result of the false-alarm test
  - path: findings/code/hidden-third-stars-rest/make_table.py
    label: Makes the table
  - path: findings/code/hidden-third-stars-rest/orbit_search_functions.py
    label: Searches for orbits
  - path: findings/code/hidden-third-stars-rest/mass_and_velocity_functions.py
    label: Masses and velocity curves
  - path: findings/code/hidden-third-stars-rest/orbit.py
    label: Reads the visits and orbit formulas
  repo: null
  data_inputs: "Gaia DR4 nss_resolved_pair, gaia_source and epoch astrometry (Gaia@AIP); Gaia DR4 EPOCH_PARAMETERS_RVS_SINGLE (ESA)"
credit:
  observed_by: "ESA Gaia / DPAC"
  measured_by: "Gaia DPAC (visits, velocities, and the pairs in nss_resolved_pair); orbits fitted by Avi Agola (@Phytonking) with Claude Code (Anthropic)"
  found_by: "Inner orbits: Avi Agola (@Phytonking) with Claude Code (Anthropic). exopo.st was first with LSPM J2041+0855 and BD-17 1598"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC"
known_check:
  date: '2027-01-02'
  sources:
  - "Gaia DR4 tables of orbits, accelerations, velocity orbits and trends, pair orbits, masses, eclipsing stars and planet candidates; the same kinds of tables in DR3"
  - "OpenOrbit v2.4 (arXiv:2612.30798), full table; exopo.st (arXiv:2611.12841)"
  - "SB9, the Multiple Star Catalog (Tokovinin 2018), GALAH double-lined stars (Traven et al. 2020), WDS and SIMBAD, by position; GitHub code search by Gaia number; Skydex"
  - "The sources of 14 Gaia DR4 papers, among them arXiv:2612.05719 on resolved pairs; the 492 compact triples of Zenodo 25467586"
  - "Not checked: ADS full text"
  result: "No earlier orbit for 28 stars. exopo.st has LSPM J2041+0855 (1.4 years) and BD-17 1598 (1.7 years) with the same periods as ours."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hidden-third-stars-rest/chart.csv", "x": "phase", "y": ["velocity_km_s"], "by": "group"}
    mode: "scatter"
    x_label: "Phase of the 195-day orbit"
    y_label: "Velocity of Gaia DR4 1805643936736907648 (km/s)"
    series:
      - label: "Gaia visits"
        style: points
        points:
          [[0.0551, -60.88], [0.325, -62.7], [0.1091, -63.89], [0.2429, -64.67], [0.5961, -80.48], [0.5117, -72.7], [0.9977, -79.25], [0.8259, -85.71],
           [0.8263, -88.22], [0.4335, -75.95], [0.5666, -74.91], [0.5669, -77.97], [0.7493, -88.36]]
      - label: "Orbit"
        style: points
        points:
          [[0, -75.63], [0.0125, -74.33], [0.025, -73.04], [0.0375, -71.77], [0.05, -70.55], [0.0625, -69.39], [0.075, -68.3], [0.0875, -67.29],
           [0.1, -66.36], [0.1125, -65.53], [0.125, -64.81], [0.1375, -64.18], [0.15, -63.65], [0.1625, -63.22], [0.175, -62.89], [0.1875, -62.66],
           [0.2, -62.51], [0.2125, -62.45], [0.225, -62.47], [0.2375, -62.57], [0.25, -62.73], [0.2625, -62.96], [0.275, -63.26], [0.2875, -63.6],
           [0.3, -64], [0.3125, -64.44], [0.325, -64.93], [0.3375, -65.45], [0.35, -66.01], [0.3625, -66.6], [0.375, -67.21], [0.3875, -67.85],
           [0.4, -68.51], [0.4125, -69.2], [0.425, -69.9], [0.4375, -70.61], [0.45, -71.33], [0.4625, -72.07], [0.475, -72.81], [0.4875, -73.57],
           [0.5, -74.32], [0.5125, -75.08], [0.525, -75.83], [0.5375, -76.59], [0.55, -77.34], [0.5625, -78.09], [0.575, -78.83], [0.5875, -79.56],
           [0.6, -80.28], [0.6125, -80.98], [0.625, -81.67], [0.6375, -82.34], [0.65, -82.98], [0.6625, -83.6], [0.675, -84.19], [0.6875, -84.74],
           [0.7, -85.26], [0.7125, -85.74], [0.725, -86.17], [0.7375, -86.55], [0.75, -86.87], [0.7625, -87.13], [0.775, -87.33], [0.7875, -87.45],
           [0.8, -87.5], [0.8125, -87.46], [0.825, -87.34], [0.8375, -87.11], [0.85, -86.8], [0.8625, -86.38], [0.875, -85.85], [0.8875, -85.22],
           [0.9, -84.49], [0.9125, -83.65], [0.925, -82.72], [0.9375, -81.7], [0.95, -80.59], [0.9625, -79.42], [0.975, -78.19], [0.9875, -76.92],
           [1, -75.63]]
---

## Plain-language summary
These 30 stars each have a neighbour close by on the sky. Each also circles a second companion that nobody had seen. Gaia saw the star wobble, and saw its speed change in step with the wobble. In one system the unseen companion is probably a white dwarf, the burnt-out core of a star.

## How we found them
This is the last round of the search in our entries hidden-third-stars-close-pairs and hidden-third-stars-calm-pairs. The tests are the same, and no star appears twice. 202 of the 3,072 stars show an orbit in the positions. 30 passed the joint fit with the velocities and the test for light from the neighbour. All three rounds together tested 6,905 stars and found 108 hidden companions.

## The white dwarf candidate
Gaia DR4 1805643936736907648 is an orange dwarf of about 0.7 solar masses.
- **Heavy companion.** It has 0.63 solar masses if it is dark, a typical white dwarf. With the light left free the fit gives 0.70 (0.60 to 0.95).
- **Little light.** The light test gives 0.93 ± 0.13, where 1 means dark. A single normal star of this mass would give a value near 0.
- **Nearly round orbit.** The eccentricity is 0.13.
- **Still open.** Two faint red dwarfs close together would pass the same test. There are only 13 velocities.

## Two checks
- **Shuffled velocities.** We mixed up the dates of each star's velocities and repeated the joint fit. None of the 30 passed.
- **Distances.** For the 23 pairs with a precise parallax of the neighbour, Gaia's own values differ by 0.120 mas (median). With our orbits it is 0.036 mas. The fit did not know the neighbour's parallax.

## Another case worth a look
**TYC 5918-127-1** has a companion of about 0.6 solar masses if dark, every 81 days. It gives less light than a single normal star would. Its stretched orbit (eccentricity 0.6) speaks for a close pair of red dwarfs rather than a white dwarf.

## Limitations
- The masses assume that the visible star is a normal star of its brightness.
- The column "if dark" assumes that the companion gives no light. A second mass is given where the fit could measure the light.
- Eccentricities above 0.9 rest on a few visits near closest approach. This applies to LSPM J2041+0855 and a few others.
- Some of the neighbour's light reaches every measurement. Our test allows for simple forms of this, not for every form.

## What would settle it
A few velocities from a ground telescope over one orbit. For the white dwarf candidate, an infrared spectrum would show red dwarfs if they are there.
