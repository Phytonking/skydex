---
id: hidden-third-stars-calm-pairs
name: "33 more hidden third stars, 25 of them in pairs that Gaia's tables call calm"
short_description: "Close pairs listed with plain straight motion still hide a third star with an orbit of weeks to years"
claim: "We tested 2,531 more stars in close pairs (0.6 arcsec apart or more) whose Gaia velocities scatter. In 33 of them, 147 to 371 pc away, positions and velocities show the same orbit around an unseen companion, with periods from 37 days to 4.5 years. ESA's table of pairs describes 25 of the 33 pairs with two stars that keep still or drift in a straight line relative to each other. Most companions have 0.3 to 0.8 solar masses. We found no earlier orbit for 32; exopo.st lists the other one, HD 234086."
claim_type: new discovery
status: candidate
kind: triple stars with an unseen inner companion
uat:
- Trinary stars
- Astrometric binary stars
- Spectroscopic binary stars
- Radial velocity
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 218.42582
  dec_deg: 64.65296
identifiers:
- RX J2213.2-1316
- TYC 4176-441-1
- HD 319861
- BD-15 3617
- HD 352575
- UCAC4 407-056951
- TYC 8215-1587-1
- TYC 8562-1061-1
- TYC 5965-618-1
- TYC 3785-234-1
- GSC 01035-01237
- TYC 4060-34-1
- UCAC2 28477385
- BD-03 272
- TYC 6721-1016-1
- UCAC2 23767950
- HD 41854
- HD 179022
- HD 123729
- TYC 4412-563-1
- TYC 2165-970-1
- TYC 3769-855-1
- TYC 2570-762-1
- TYC 3557-68-1
- HD 122660
- HD 234086
- Gaia DR4 864696080554635136
- Gaia DR4 2600640841333334272
- Gaia DR4 1668892766443990912
- Gaia DR4 848546793066078720
- Gaia DR4 5975979704244999552
- Gaia DR4 3511624158097105792
- Gaia DR4 1546732587895533312
- Gaia DR4 1815551159279097344
- Gaia DR4 3618371721948361216
- Gaia DR4 5372763642143268224
- Gaia DR4 5485772508102803840
- Gaia DR4 2934933023747247232
- Gaia DR4 987286370009874944
- Gaia DR4 4509363061164870144
- Gaia DR4 492512356627104768
- Gaia DR4 990265939146720256
- Gaia DR4 2473489949442476160
- Gaia DR4 3458439200116137472
- Gaia DR4 2504559360609402368
- Gaia DR4 6189203733605425408
- Gaia DR4 6829281919454153856
- Gaia DR4 3318889283102927744
- Gaia DR4 953356128372282624
- Gaia DR4 4088099955670487168
- Gaia DR4 6304456500933682816
- Gaia DR4 2971759683956066688
- Gaia DR4 1646398162992164480
- Gaia DR4 1856869255765487232
- Gaia DR4 995102798171694720
- Gaia DR4 1374832779641444864
- Gaia DR4 2080227655600320128
- Gaia DR4 6275231688025924608
- Gaia DR4 1510660467540949888
summary_rows:
- label: Hidden third stars
  value: 33 among 2,531 stars tested
  dim: 32 without an earlier orbit that we could find
- label: Pairs ESA calls linear or fixed
  value: 25 of the 33
  dim: the other 8 are listed with a changing pull
- label: Periods
  value: 37 days to 4.5 years
  dim: all with an error below 10%
- label: Velocities
  value: chi-square 23,035 for constant velocities, 809 for the orbits
  dim: 740 velocities of 33 stars
- label: False alarms
  value: 0 of 33
  dim: same search with each star's velocities shuffled
- label: Example, TYC 4176-441-1
  value: companion of 0.7 solar masses if dark, every 38 days
  dim: 281 pc; the chart shows its velocities
reproduce:
  files:
  - path: findings/code/hidden-third-stars-calm-pairs/hidden_third_stars_2.csv
    label: All 33 stars with orbits and masses
  - path: findings/code/hidden-third-stars-calm-pairs/chart.csv
    label: The numbers in the chart
  - path: findings/code/hidden-third-stars-calm-pairs/PROTOCOL.md
    label: Rules set before looking
  - path: findings/code/hidden-third-stars-calm-pairs/pick_stars.py
    label: Picks the 2,531 stars
  - path: findings/code/hidden-third-stars-calm-pairs/predict_velocities.py
    label: Predicts velocities from positions
  - path: findings/code/hidden-third-stars-calm-pairs/joint_fit.py
    label: Joint fit of positions and velocities
  - path: findings/code/hidden-third-stars-calm-pairs/neighbour_light_test.py
    label: Test of light from the neighbour
  - path: findings/code/hidden-third-stars-calm-pairs/shuffled_velocity_control.py
    label: False-alarm test
  - path: findings/code/hidden-third-stars-calm-pairs/shuffled_velocity_control.txt
    label: Result of the false-alarm test
  - path: findings/code/hidden-third-stars-calm-pairs/make_table.py
    label: Makes the table
  - path: findings/code/hidden-third-stars-calm-pairs/orbit_search_functions.py
    label: Searches for orbits
  - path: findings/code/hidden-third-stars-calm-pairs/mass_and_velocity_functions.py
    label: Masses and velocity curves
  - path: findings/code/hidden-third-stars-calm-pairs/orbit.py
    label: Reads the visits and orbit formulas
  repo: null
  data_inputs: "Gaia DR4 nss_resolved_pair, gaia_source and epoch astrometry (Gaia@AIP); Gaia DR4 EPOCH_PARAMETERS_RVS_SINGLE (ESA)"
credit:
  observed_by: "ESA Gaia / DPAC"
  measured_by: "Gaia DPAC (visits, velocities, and the pairs in nss_resolved_pair); orbits fitted by Avi Agola (@Phytonking) with Claude Code (Anthropic)"
  found_by: "Inner orbits: Avi Agola (@Phytonking) with Claude Code (Anthropic). exopo.st was first with HD 234086. Traven et al. 2020 (GALAH) list UCAC4 407-056951 as double-lined"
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
  result: "No earlier orbit for 32 stars. exopo.st has HD 234086 with 4.7 years where we get 4.5. It also has HD 122660, but without a clear period."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hidden-third-stars-calm-pairs/chart.csv", "x": "phase", "y": ["velocity_km_s"], "by": "group"}
    mode: "scatter"
    x_label: "Phase of the 38-day orbit"
    y_label: "Velocity of TYC 4176-441-1 (km/s)"
    series:
      - label: "Gaia visits"
        style: points
        points:
          [[0.0839, -61.84], [0.8015, -2.4], [0.2846, -32.37], [0.811, -3.5], [0.4172, -21], [0.4191, -23.44], [0.1675, -46.73], [0.4809, -17.34],
           [0.1161, -56.68], [0.1181, -55], [0.431, -19.16], [0.0616, -67.13], [0.9334, -16.76], [0.4277, -23.82], [0.5643, -15.79], [0.3861, -21.11],
           [0.1945, -41.59], [0.0037, -57.64], [0.8211, -4.74], [0.7187, -6.07], [0.7206, -6.68], [0.2005, -41.89], [0.3732, -25.95]]
      - label: "Orbit"
        style: points
        points:
          [[0, -55.54], [0.0125, -62.42], [0.025, -66.6], [0.0375, -68.16], [0.05, -67.78], [0.0625, -66.21], [0.075, -64], [0.0875, -61.52],
           [0.1, -58.96], [0.1125, -56.44], [0.125, -54.02], [0.1375, -51.72], [0.15, -49.55], [0.1625, -47.51], [0.175, -45.59], [0.1875, -43.78],
           [0.2, -42.07], [0.2125, -40.46], [0.225, -38.94], [0.2375, -37.5], [0.25, -36.12], [0.2625, -34.81], [0.275, -33.57], [0.2875, -32.37],
           [0.3, -31.23], [0.3125, -30.13], [0.325, -29.07], [0.3375, -28.05], [0.35, -27.07], [0.3625, -26.12], [0.375, -25.2], [0.3875, -24.31],
           [0.4, -23.44], [0.4125, -22.6], [0.425, -21.78], [0.4375, -20.98], [0.45, -20.2], [0.4625, -19.44], [0.475, -18.7], [0.4875, -17.97],
           [0.5, -17.26], [0.5125, -16.56], [0.525, -15.88], [0.5375, -15.21], [0.55, -14.55], [0.5625, -13.91], [0.575, -13.28], [0.5875, -12.66],
           [0.6, -12.05], [0.6125, -11.45], [0.625, -10.87], [0.6375, -10.3], [0.65, -9.74], [0.6625, -9.19], [0.675, -8.66], [0.6875, -8.15],
           [0.7, -7.65], [0.7125, -7.17], [0.725, -6.72], [0.7375, -6.29], [0.75, -5.89], [0.7625, -5.53], [0.775, -5.21], [0.7875, -4.94],
           [0.8, -4.74], [0.8125, -4.61], [0.825, -4.58], [0.8375, -4.67], [0.85, -4.92], [0.8625, -5.36], [0.875, -6.06], [0.8875, -7.11],
           [0.9, -8.6], [0.9125, -10.68], [0.925, -13.56], [0.9375, -17.48], [0.95, -22.7], [0.9625, -29.45], [0.975, -37.68], [0.9875, -46.8],
           [1, -55.54]]
---

## Plain-language summary
These 33 stars each have a visible neighbour close by on the sky. Each also circles a second companion that nobody had seen. Gaia saw the star wobble, and it also saw its speed go up and down in step with the wobble. Gaia's own table describes most of these pairs as calm.

## Why they were missed
ESA's table describes how the two stars of a pair move relative to each other: not at all, in a straight line, or along a bending path. An orbit of a few months averages out over five years, so the path looks straight. Our earlier entry, hidden-third-stars-close-pairs, used only pairs with a bending path. This time we took the calm pairs too, if their velocities scatter by more than 5 km/s, and bending pairs only 0.6 to 1.1 arcsec apart.

## How we tested them
The rules are the same as in the earlier entry, and we fixed them before looking.
1. **Orbit from positions.** 253 of the 2,531 stars show one clearly.
2. **Joint fit.** One orbit had to fit positions and velocities, without a rival period. 47 stars passed.
3. **Light from the neighbour.** 33 stars still needed the same orbit when we allowed for it.

## Two checks
- **Shuffled velocities.** We mixed up the dates of each star's velocities and repeated the joint fit. None of the 33 passed.
- **Distances.** For the 21 pairs with a precise parallax of the neighbour, Gaia's own values differ by 0.134 mas (median). With our orbits it is 0.038 mas. The fit did not know the neighbour's parallax.

## Cases worth a look
- **HD 122660** has a companion of about 1.0 solar mass if it is dark. A normal star is also possible.
- **TYC 4060-34-1** seems to circle a star nearly as bright as itself. Its "if dark" mass in the table does not apply.
- **HD 41854** is the brightest of the list (magnitude 8.9), with a companion of 0.3 solar masses every 1.03 years. A period this close to one year needs extra care, but its velocities vary far more than their errors.

## Limitations
- The masses assume that the visible star is a normal star of its brightness.
- The column "if dark" assumes that the companion gives no light. A second mass is given where the fit could measure the light.
- Eccentricities above 0.9 rest on a few visits near closest approach and are less certain.
- The neighbours are so close that some of their light reaches every measurement. Our test allows for simple forms of this, not for every form.

## What would settle it
A few velocities from a ground telescope over one orbit. For the shortest periods, five weeks are enough.
