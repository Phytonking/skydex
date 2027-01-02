---
id: hidden-third-stars-close-pairs
name: "45 close pairs of stars hide a third star, 43 of them not listed before"
short_description: "Orbits seen in Gaia positions also predict the measured velocities, so the unseen third stars are real"
claim: "We tested 1,302 stars in close pairs (1.1 arcsec apart or more) that ESA's tables list without an orbit. In 45 of them, 52 to 345 pc away, Gaia DR4 positions and velocities show the same orbit around an unseen companion. The companions have about 0.2 to 0.9 solar masses. The period is firm for 37, from 37 days to 7.6 years. We found no earlier orbit for 43 of the 45; exopo.st lists the other two."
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
  ra_deg: 109.54695
  dec_deg: 66.13981
identifiers:
- TYC 7399-475-1
- TYC 1393-727-1
- GSC 04123-01151
- BD+69 421
- TYC 119-740-1
- BD-03 844
- TYC 8208-1891-1
- BD+23 268
- TYC 1008-1169-1
- TYC 8774-2245-1
- BD-19 460
- TYC 2075-1392-1
- 2MASS J13083703+5652201
- UCAC4 272-064747
- TYC 467-2790-1
- TYC 2983-1152-1
- CD-32 2021
- BD+48 2105
- UCAC4 534-057928
- TYC 7165-3291-1
- BD-17 658
- CD-38 161
- TYC 8272-1158-1
- TYC 6446-1167-1
- TYC 4404-1507-1
- UCAC4 320-115449
- LSPM J0051+5532
- TYC 5467-1093-1
- UCAC3 51-77543
- TYC 3669-976-1
- HD 25531
- TYC 9281-2472-1
- HD 191751
- TYC 7735-307-1
- CD-66 455
- Gaia DR4 4039534531480569728
- Gaia DR4 658346983862125824
- Gaia DR4 1101823973745148288
- Gaia DR4 1108798141641173888
- Gaia DR4 3223303312754227328
- Gaia DR4 3201887952980714880
- Gaia DR4 5350025707321831040
- Gaia DR4 104930689606316416
- Gaia DR4 4475426673430158464
- Gaia DR4 4062295796513009024
- Gaia DR4 6642564465437828224
- Gaia DR4 5131333733613447424
- Gaia DR4 4557451615252565760
- Gaia DR4 482962303567098880
- Gaia DR4 1564928027866094848
- Gaia DR4 5650363007870036736
- Gaia DR4 1621229448480126848
- Gaia DR4 6166886323325103360
- Gaia DR4 4267833410614964864
- Gaia DR4 719206636085910400
- Gaia DR4 4874227340483609344
- Gaia DR4 1551469460083792896
- Gaia DR4 2001263380508385536
- Gaia DR4 1199294713178394496
- Gaia DR4 3466829642065661056
- Gaia DR4 5623369658110973696
- Gaia DR4 5105759681562792576
- Gaia DR4 5003600036136452480
- Gaia DR4 6090612312659104384
- Gaia DR4 5098334228567819648
- Gaia DR4 5247155777388957184
- Gaia DR4 1689528258938574208
- Gaia DR4 4348174553455203968
- Gaia DR4 4109842080945571200
- Gaia DR4 6374280020487148800
- Gaia DR4 423644308387280128
- Gaia DR4 473413564776571392
- Gaia DR4 5738075379744570880
- Gaia DR4 5239739502768889856
- Gaia DR4 411119629692963328
- Gaia DR4 233559050246185344
- Gaia DR4 5806363852223722240
- Gaia DR4 4217371603633393408
- Gaia DR4 5367090299586675584
- Gaia DR4 5281847426532237056
summary_rows:
- label: Hidden third stars
  value: 45 among 1,302 stars tested
  dim: 43 without an earlier orbit that we could find
- label: Periods
  value: 37 days to 7.6 years (37 firm)
  dim: 8 more have a loose period
- label: Velocities
  value: chi-square 20,479 for constant velocities, 1,186 for the orbits
  dim: 1,133 velocities of 45 stars
- label: False alarms
  value: 0 of 45
  dim: same search with each star's velocities shuffled
- label: Example, GSC 04123-01151
  value: 0.60 solar masses (0.57 to 0.63), 72 days
  dim: 231 pc; 68% range; the chart shows its velocities
reproduce:
  files:
  - path: findings/code/hidden-third-stars-close-pairs/hidden_third_stars.csv
    label: All 45 stars with orbits and masses
  - path: findings/code/hidden-third-stars-close-pairs/chart.csv
    label: The numbers in the chart
  - path: findings/code/hidden-third-stars-close-pairs/pick_stars.py
    label: Picks the 1,302 stars
  - path: findings/code/hidden-third-stars-close-pairs/shuffled_velocity_control.py
    label: False-alarm test
  - path: findings/code/hidden-third-stars-close-pairs/shuffled_velocity_control.txt
    label: Result of the false-alarm test
  - path: findings/code/hidden-third-stars-close-pairs/make_table.py
    label: Makes the table
  - path: findings/code/hidden-third-stars-close-pairs/PROTOCOL.md
    label: Rules, with later changes
  - path: findings/code/hidden-third-stars-close-pairs/predict_velocities.py
    label: Predicts velocities from positions
  - path: findings/code/hidden-third-stars-close-pairs/joint_fit.py
    label: Joint fit of positions and velocities
  - path: findings/code/hidden-third-stars-close-pairs/neighbour_light_test.py
    label: Test of light from the neighbour
  - path: findings/code/hidden-third-stars-close-pairs/orbit_search_functions.py
    label: Searches for orbits
  - path: findings/code/hidden-third-stars-close-pairs/mass_and_velocity_functions.py
    label: Masses and velocity curves
  - path: findings/code/hidden-third-stars-close-pairs/orbit.py
    label: Reads the visits and orbit formulas
  repo: null
  data_inputs: "Gaia DR4 nss_resolved_pair, gaia_source and epoch astrometry (Gaia@AIP); Gaia DR4 EPOCH_PARAMETERS_RVS_SINGLE (ESA)"
credit:
  observed_by: "ESA Gaia / DPAC"
  measured_by: "Gaia DPAC (visits, velocities, and the changing pull listed in nss_resolved_pair); orbits fitted by Avi Agola (@Phytonking) with Claude Code (Anthropic)"
  found_by: "Inner orbits: Avi Agola (@Phytonking) with Claude Code (Anthropic). Gaia DPAC listed the pairs and flagged a changing pull as a hint of triples (arXiv:2612.05719). exopo.st was first with BD+69 421 and LSPM J0051+5532"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC"
known_check:
  date: '2027-01-02'
  sources:
  - "Gaia DR4 tables of orbits, accelerations, velocity orbits and trends, pair orbits, masses, eclipsing stars and planet candidates; the same kinds of tables in DR3"
  - "OpenOrbit v2.4 (arXiv:2612.30798), full table; exopo.st (arXiv:2611.12841)"
  - "SB9, the Multiple Star Catalog (Tokovinin 2018), WDS and SIMBAD, by position; GitHub code search by Gaia number; Skydex"
  - "The sources of 14 Gaia DR4 papers, among them arXiv:2612.05719 on resolved pairs; the 492 compact triples of Zenodo 25467586"
  - "Not checked: ADS full text"
  result: "No earlier orbit for 43 stars. exopo.st has BD+69 421 with the same period, and LSPM J0051+5532 with 7.4 years where we get 6.3. It also has BD+48 2105, with an unphysical solution that does not match ours. ESA lists a curved path, without an orbit, for TYC 7399-475-1."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hidden-third-stars-close-pairs/chart.csv", "x": "phase", "y": ["velocity_km_s"], "by": "group"}
    mode: "scatter"
    x_label: "Phase of the 72-day orbit"
    y_label: "Velocity of GSC 04123-01151 (km/s)"
    series:
      - label: "Gaia visits"
        style: points
        points:
          [[0.0255, -0.97], [0.8838, -1.53], [0.8848, -1.96], [0.8873, -1.91], [0.8883, -1.79], [0.5453, -34.88], [0.421, -39.4], [0.0638, -14.05],
           [0.7486, -20.03], [0.1386, -28.62], [0.2488, -38.79], [0.2498, -38.86], [0.4025, -39.33], [0.8, -14.79], [0.8011, -14.44], [0.3987, -40.32],
           [0.1427, -30.83], [0.439, -39.64], [0.44, -38.04], [0.682, -27.18], [0.8175, -11.88], [0.3356, -40.76], [0.9202, 1.19], [0.9997, -0.94],
           [0.2162, -36.28], [0.5686, -35.56], [0.5697, -37.34], [0.5721, -33.14], [0.5731, -32.69]]
      - label: "Orbit"
        style: points
        points:
          [[0, 1.58], [0.0125, -0.72], [0.025, -3.48], [0.0375, -6.57], [0.05, -9.82], [0.0625, -13.09], [0.075, -16.27], [0.0875, -19.29],
           [0.1, -22.08], [0.1125, -24.62], [0.125, -26.92], [0.1375, -28.96], [0.15, -30.78], [0.1625, -32.37], [0.175, -33.77], [0.1875, -34.98],
           [0.2, -36.03], [0.2125, -36.94], [0.225, -37.72], [0.2375, -38.38], [0.25, -38.93], [0.2625, -39.38], [0.275, -39.75], [0.2875, -40.05],
           [0.3, -40.27], [0.3125, -40.42], [0.325, -40.52], [0.3375, -40.56], [0.35, -40.55], [0.3625, -40.5], [0.375, -40.39], [0.3875, -40.25],
           [0.4, -40.07], [0.4125, -39.85], [0.425, -39.59], [0.4375, -39.3], [0.45, -38.97], [0.4625, -38.61], [0.475, -38.22], [0.4875, -37.8],
           [0.5, -37.34], [0.5125, -36.86], [0.525, -36.34], [0.5375, -35.79], [0.55, -35.2], [0.5625, -34.58], [0.575, -33.93], [0.5875, -33.24],
           [0.6, -32.52], [0.6125, -31.76], [0.625, -30.96], [0.6375, -30.12], [0.65, -29.24], [0.6625, -28.31], [0.675, -27.33], [0.6875, -26.31],
           [0.7, -25.24], [0.7125, -24.11], [0.725, -22.92], [0.7375, -21.68], [0.75, -20.37], [0.7625, -19], [0.775, -17.56], [0.7875, -16.05],
           [0.8, -14.47], [0.8125, -12.83], [0.825, -11.12], [0.8375, -9.34], [0.85, -7.53], [0.8625, -5.67], [0.875, -3.81], [0.8875, -1.98],
           [0.9, -0.22], [0.9125, 1.41], [0.925, 2.82], [0.9375, 3.92], [0.95, 4.61], [0.9625, 4.79], [0.975, 4.37], [0.9875, 3.3],
           [1, 1.58]]
---

## Plain-language summary
Many stars come in pairs. We found 45 close pairs in which one of the two stars also circles a third star that nobody had seen apart. Gaia measured each star in two independent ways: where it is, and how fast it moves toward or away from us. Both show the same orbit.

## Why they were missed
Automatic searches mostly avoid stars with a close neighbour, because the neighbour's light can disturb the measurement. ESA's table of resolved pairs flags stars whose pull changes, and ESA's paper says that this hints at a third star. It gives no orbits for these. We took the flagged stars with at least ten Gaia velocities and a velocity scatter far above normal, and left out giants.

## How we tested them
1. **Orbit from positions.** 214 of the 1,302 stars show one clearly.
2. **Prediction.** An orbit in the positions fixes the velocity curve, apart from the mean velocity and the direction along our line of sight. For 135 stars the prediction fits the velocities.
3. **Joint fit.** We fitted both together and asked for a good fit to each, and for no rival period. 71 stars passed.
4. **Light from the neighbour.** We added terms for it to positions and velocities. 45 stars still needed the same orbit.

## Three checks
- **Shuffled velocities.** We mixed up the dates of each star's velocities and repeated the joint fit. None of the 45 passed.
- **Distances.** Two stars of a pair are equally far away. For the 27 pairs with a precise parallax of the neighbour, Gaia's own values differ by 0.160 mas (median). With our orbits the difference is 0.033 mas. The fit did not know the neighbour's parallax.
- **A known case.** For BD+69 421, exopo.st has the same period (0.20 years) and nearly the same mass.

## Cases worth a look
- **TYC 1393-727-1** has a companion with a 69-day orbit. ESA lists a 4.4-year orbit for the other star of the pair. So this is probably a system of four stars. **Gaia DR4 1621229448480126848** (3.1 years) is a similar case, with a less certain ESA orbit of 3.7 years for its neighbour.
- **TYC 7165-3291-1** and **UCAC4 534-057928** have companions as heavy as the star itself that give little light. They have their own entry, two-hidden-white-dwarfs-triples.

## Limitations
- The masses assume that the visible star is a normal star of its brightness (7% error included).
- Eccentricities above 0.9 rest on a few visits near closest approach and are less certain.
- Eight periods are marked "loose" in the table, because Gaia saw only part of the orbit or the fit has no useful error.
- The cuts favour heavy companions and fast orbits, so the list says nothing about how common such triples are.
- The table gives chi-square values with an error floor of 0.3 km/s for velocities.

## What would settle it
A few velocities of each star from a ground telescope at the dates when the orbit predicts the fastest change.
