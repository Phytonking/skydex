---
id: two-hidden-white-dwarfs-triples
name: "Two orange dwarfs, TYC 7165-3291-1 and UCAC4 534-057928, probably circle unseen white dwarfs"
short_description: "Each hidden companion weighs about 0.6 Suns, gives little or no light and moves on a nearly circular orbit"
claim: "TYC 7165-3291-1 (134 pc) and UCAC4 534-057928 (153 pc) are orange dwarfs with a wide neighbour star. Gaia DR4 positions and velocities show that each also circles an unseen companion, every 4.94 and 4.34 years. If the companions are dark, they have 0.62 (0.57 to 0.66) and 0.65 (0.61 to 0.70) solar masses, typical of white dwarfs. A single normal star is ruled out, because it would give too much light. Both orbits are nearly circular (eccentricity 0.08). A close pair of faint red dwarfs remains possible."
claim_type: new discovery
status: candidate
kind: white dwarf candidates in triple stars
uat:
- White dwarf stars
- Trinary stars
- Astrometric binary stars
- Radial velocity
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 139.62088
  dec_deg: -36.30298
identifiers:
- TYC 7165-3291-1
- Gaia DR4 5623369658110973696
- Gaia DR4 5623369658110973824
- UCAC4 534-057928
- Gaia DR4 1199294713178394496
- Gaia DR4 1199294717476351872
summary_rows:
- label: TYC 7165-3291-1, companion
  value: 0.62 solar masses (0.57 to 0.66) if dark
  dim: 95% range; 0.60 to 1.05 if it may give some light
- label: TYC 7165-3291-1, orbit
  value: 4.94 years, eccentricity 0.085
  dim: 109 position visits and 26 velocities
- label: UCAC4 534-057928, companion
  value: 0.65 solar masses (0.61 to 0.70) if dark
  dim: 95% range; 0.61 to 1.6 if it may give some light
- label: UCAC4 534-057928, orbit
  value: 4.34 years, eccentricity 0.08
  dim: 83 position visits and 12 velocities
- label: Visible stars
  value: 0.74 and 0.78 solar masses
  dim: from their brightness, 7% error included
reproduce:
  files:
  - path: findings/code/two-hidden-white-dwarfs-triples/chart.csv
    label: The numbers in the chart
  - path: findings/code/two-hidden-white-dwarfs-triples/velocities_UCAC4_534-057928.csv
    label: Velocities of UCAC4 534-057928
  - path: findings/code/two-hidden-white-dwarfs-triples/white_dwarf_tests.py
    label: Mass and light tests
  - path: findings/code/two-hidden-white-dwarfs-triples/test_results.txt
    label: Results of the tests
  - path: findings/code/two-hidden-white-dwarfs-triples/PROTOCOL.md
    label: Rules, with later changes
  - path: findings/code/two-hidden-white-dwarfs-triples/predict_velocities.py
    label: Predicts velocities from positions
  - path: findings/code/two-hidden-white-dwarfs-triples/joint_fit.py
    label: Joint fit of positions and velocities
  - path: findings/code/two-hidden-white-dwarfs-triples/neighbour_light_test.py
    label: Test of light from the neighbour
  - path: findings/code/two-hidden-white-dwarfs-triples/orbit_search_functions.py
    label: Searches for orbits
  - path: findings/code/two-hidden-white-dwarfs-triples/mass_and_velocity_functions.py
    label: Masses and velocity curves
  - path: findings/code/two-hidden-white-dwarfs-triples/orbit.py
    label: Reads the visits and orbit formulas
  repo: null
  data_inputs: "Gaia DR4 nss_resolved_pair, gaia_source, vari_rotation_modulation and epoch astrometry (Gaia@AIP); Gaia DR4 EPOCH_PARAMETERS_RVS_SINGLE (ESA); GALEX; LAMOST DR7"
credit:
  observed_by: "ESA Gaia / DPAC"
  measured_by: "Gaia DPAC (visits, velocities, and the changing pull listed in nss_resolved_pair); orbits fitted by Avi Agola (@Phytonking) with Claude Code (Anthropic)"
  found_by: "Inner companions: Avi Agola (@Phytonking) with Claude Code (Anthropic). Gaia DPAC listed the wide pairs and flagged a changing pull (arXiv:2612.05719)"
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
  result: "No earlier orbit or inner companion found for either star."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/two-hidden-white-dwarfs-triples/chart.csv", "x": "year", "y": ["velocity_km_s"], "by": "group"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Velocity of TYC 7165-3291-1 (km/s)"
    series:
      - label: "Gaia visits"
        style: points
        points:
          [[2015.154, 42.98], [2015.566, 36.58], [2015.76, 37.53], [2015.869, 36.33], [2016.02, 36.47], [2016.156, 32.76], [2016.197, 32.67], [2016.602, 24.96],
           [2016.629, 26.25], [2017.194, 24.43], [2017.194, 27.21], [2017.513, 25.58], [2017.832, 23.93], [2018.083, 25.45], [2018.29, 25.39], [2018.543, 29.81],
           [2018.69, 27.55], [2018.69, 29.83], [2018.812, 30.31], [2019.065, 32.4], [2019.065, 29.23], [2019.116, 33.92], [2019.261, 36.43], [2019.262, 34.69],
           [2019.529, 33.94], [2019.626, 37.18]]
      - label: "Orbit"
        style: points
        points:
          [[2014.6, 36.47], [2014.669, 36.94], [2014.738, 37.35], [2014.807, 37.71], [2014.876, 38.01], [2014.945, 38.23], [2015.014, 38.39], [2015.083, 38.47],
           [2015.152, 38.49], [2015.221, 38.42], [2015.29, 38.29], [2015.359, 38.09], [2015.428, 37.82], [2015.497, 37.5], [2015.566, 37.12], [2015.635, 36.69],
           [2015.704, 36.23], [2015.773, 35.72], [2015.842, 35.19], [2015.911, 34.63], [2015.98, 34.06], [2016.049, 33.48], [2016.118, 32.89], [2016.187, 32.31],
           [2016.256, 31.72], [2016.325, 31.15], [2016.394, 30.58], [2016.463, 30.04], [2016.532, 29.51], [2016.601, 29], [2016.67, 28.52], [2016.739, 28.06],
           [2016.808, 27.62], [2016.877, 27.22], [2016.946, 26.85], [2017.015, 26.5], [2017.083, 26.19], [2017.152, 25.92], [2017.222, 25.67], [2017.291, 25.46],
           [2017.36, 25.29], [2017.428, 25.15], [2017.497, 25.05], [2017.566, 24.98], [2017.635, 24.96], [2017.704, 24.97], [2017.773, 25.01], [2017.842, 25.1],
           [2017.911, 25.22], [2017.98, 25.38], [2018.049, 25.58], [2018.118, 25.82], [2018.187, 26.1], [2018.256, 26.41], [2018.325, 26.76], [2018.394, 27.15],
           [2018.463, 27.57], [2018.532, 28.03], [2018.601, 28.51], [2018.67, 29.03], [2018.739, 29.57], [2018.808, 30.14], [2018.877, 30.73], [2018.946, 31.34],
           [2019.015, 31.96], [2019.084, 32.58], [2019.153, 33.21], [2019.222, 33.83], [2019.291, 34.45], [2019.36, 35.04], [2019.429, 35.61], [2019.498, 36.14],
           [2019.567, 36.64], [2019.636, 37.09], [2019.705, 37.49], [2019.774, 37.82], [2019.843, 38.09], [2019.912, 38.3], [2019.981, 38.43], [2020.05, 38.49]]
---

## Plain-language summary
Two small orange stars, 440 and 500 light-years away, are each swung around by something heavy that gives almost no light. The best guess is a white dwarf, the burnt-out core of a star that died long ago. Each orange star also has an ordinary neighbour farther out, so each system has three stars.

## How we found them
They come from our list of 45 hidden third stars in close pairs (entry hidden-third-stars-close-pairs). Among the 37 stars there with a firm period, these two are the only ones whose companion is about as heavy as the star itself.

## Evidence
- **Two measurements agree.** One orbit fits the positions and the velocities of each star. For TYC 7165-3291-1 a constant velocity has chi-square 148 for 26 values, and the orbit 18. For UCAC4 534-057928 it is 62 against 11 for 12 values.
- **The distance checks out.** With the orbit, the parallaxes are 7.47 and 6.54 mas. The neighbour stars have 7.40 and 6.61 mas. Gaia's own solution without an orbit gave 7.37 and 8.07.
- **Little light.** If a companion shines, the wobble of the light is smaller than the motion of the star. The velocities measure the true motion. The ratio is 0.86 ± 0.08 and 0.82 ± 0.12, where 1 means dark. A normal star heavy enough for the orbit would push it below about 0.3, and such fits are worse by more than 90 in chi-square.
- **Nearly circular orbits.** These are the only two among the 37 with an eccentricity below 0.1. That fits a white dwarf: when its parent star swelled up, the tides could round off the orbit.

## A spun-up star?
Gaia's variability table gives UCAC4 534-057928 a rotation period of 3.9 days, and SIMBAD lists it as an emission-line star. That is fast for an orange dwarf. It may be young, or gas from the dying companion may have spun it up. We cannot tell which.

## What else it could be
Two red dwarfs of about 0.4 solar masses each, circling each other closely, would give a light ratio of about 0.8. Both stars fit that as well as a dark body. The near-infrared brightness does not decide, because the neighbour's light is mixed in.

## Limitations
- The masses assume that the visible stars are normal for their brightness.
- GALEX saw no far-ultraviolet light from either star, so a white dwarf would have to be cool.
- One LAMOST spectrum of UCAC4 534-057928 gives -21.8 ± 3.9 km/s where the orbit predicts -13.9. LAMOST velocities often run a few km/s low, so we count this as neither support nor conflict.

## What would settle it
An infrared spectrum would show the lines of red dwarfs, if that is what they are. A deep ultraviolet image could show a white dwarf directly.
