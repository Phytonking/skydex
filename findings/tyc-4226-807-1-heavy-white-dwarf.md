---
id: tyc-4226-807-1-heavy-white-dwarf
name: "The bright star TYC 4226-807-1 probably circles a heavy white dwarf"
short_description: "A dark body of about 1.1 solar masses moves around an 11th-magnitude star on a nearly round orbit of 361 days"
claim: "TYC 4226-807-1 (G = 10.9, about 270 pc) is a star slightly heavier than the Sun. ESA lists an orbit for it from Gaia positions. We show that 81 single Gaia velocities follow the same orbit, and that the unseen companion gives little or no light. Its mass is 1.16 solar masses (1.06 to 1.29) if it is dark. The velocities and the tilt alone, without the distance, give 1.12 (0.99 to 1.27). The orbit is nearly round (eccentricity about 0.015). A heavy white dwarf fits best; a neutron star is not excluded."
claim_type: new discovery
status: candidate
kind: white dwarf candidate in a binary
uat:
- White dwarf stars
- Astrometric binary stars
- Radial velocity
- Compact objects
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 276.41968
  dec_deg: 66.53041
identifiers:
- TYC 4226-807-1
- TIC 256299951
- 2MASS J18254071+6631496
- Gaia DR4 2257234978838986752
- Gaia DR3 2257234978837871616
summary_rows:
- label: Companion mass
  value: 1.16 solar masses (1.06 to 1.29) if dark
  dim: 95% range, for a star of 1.16 (7% error)
- label: Mass without the distance
  value: 1.12 solar masses (0.99 to 1.27)
  dim: 95% range, from the velocities and the tilt of the orbit
- label: Period
  value: 361.1 days (360.5 to 361.7)
  dim: eccentricity about 0.015
- label: Velocities
  value: chi-square 2384 for a constant velocity, 112 for the orbit
  dim: 81 Gaia velocities
- label: Light test
  value: 1.07 (0.98 to 1.16), where 1 means dark
  dim: 0.88 expected for two red dwarfs in place of one dark body
reproduce:
  files:
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/chart.csv
    label: The numbers in the chart
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/fit_results.txt
    label: Results of the fits and of the control
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/find_heavy_companions.py
    label: Picks ESA orbits with a heavy companion
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/velocity_against_esa_orbit.py
    label: Compares velocities with ESA's orbits
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/joint_fit_this_star.py
    label: Joint fit of this star
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/joint_fit.py
    label: Joint fit functions
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/control_stars.py
    label: Picks the control stars
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/control_test.py
    label: Control test
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/orbit_search_functions.py
    label: Search functions
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/mass_and_velocity_functions.py
    label: Masses and velocity curves
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/orbit.py
    label: Reads the visits and orbit formulas
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/far_ultraviolet_comparison.py
    label: Far-ultraviolet comparison
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/far_ultraviolet_comparison.txt
    label: Its result
  - path: findings/code/tyc-4226-807-1-heavy-white-dwarf/control_medians.py
    label: Middle values of the control
  repo: null
  data_inputs: "Gaia DR4 nss_two_body_orbit, nss_masses, gaia_source and epoch astrometry (Gaia@AIP); Gaia DR4 EPOCH_PARAMETERS_RVS_SINGLE (ESA); GALEX"
credit:
  observed_by: "ESA Gaia / DPAC; GALEX"
  measured_by: "Gaia DPAC (visits, velocities, orbit from positions, and a companion mass of 1.17 to 1.27); joint fit and light test by Avi Agola (@Phytonking) with Claude Code (Anthropic)"
  found_by: "The orbit: Gaia DPAC, and OpenOrbit v2.4. The velocity test and the white dwarf reading: Avi Agola (@Phytonking) with Claude Code (Anthropic)"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC"
known_check:
  date: '2027-01-02'
  sources:
  - "Gaia DR4 and DR3 tables of orbits and masses; OpenOrbit v2.4 (arXiv:2612.30798); exopo.st (arXiv:2611.12841)"
  - "White dwarf and compact companion lists from DR3: Shahaf et al. 2023 and 2024, by position"
  - "SIMBAD (no papers linked), SB9, WDS; GitHub code search by Gaia number; Skydex by both Gaia numbers; the sources of 14 Gaia DR4 papers"
  - "Not checked: ADS full text"
  result: "The orbit is in ESA's table and in OpenOrbit. We found no one who calls the companion a white dwarf or tests it with velocities. DR3 had no orbit for this star."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/tyc-4226-807-1-heavy-white-dwarf/chart.csv", "x": "phase", "y": ["velocity_km_s"], "by": "group"}
    mode: "scatter"
    x_label: "Phase of the 361-day orbit"
    y_label: "Velocity of TYC 4226-807-1 (km/s)"
    series:
      - label: "Gaia visits"
        style: points
        points:
          [[0.2963, 24.41], [0.2968, 28.86], [0.297, 22.64], [0.2974, 14.62], [0.2976, 21.97], [0.2983, 23.05], [0.299, 24.92], [0.2995, 24.32],
           [0.2997, 21.08], [0.3004, 22.7], [0.3011, 20.77], [0.3018, 23.45], [0.3023, 20.79], [0.3025, 25.4], [0.303, 9.6], [0.3032, 24.53],
           [0.3037, 16.77], [0.3039, 23.7], [0.3044, 15.78], [0.3046, 24.99], [0.3051, 22.78], [0.3058, 19.14], [0.306, 22.9], [0.3065, 26.51],
           [0.3067, 20.29], [0.3073, 22.99], [0.308, 23.29], [0.3085, 19.82], [0.3087, 25.81], [0.3094, 22.98], [0.3099, 22.67], [0.3101, 26.71],
           [0.3106, 19.1], [0.3108, 24.39], [0.3115, 23.23], [0.3122, 19.42], [0.3127, 23.14], [0.3129, 24.47], [0.3148, 23.27], [0.3155, 20.21],
           [0.3162, 19.27], [0.3175, 32.73], [0.3217, 26.07], [0.6164, 8.4], [0.3161, 23.62], [0.4912, 14.46], [0.5873, 12.34], [0.6621, 6.56],
           [0.8328, -4.12], [0.9262, -3.89], [0.0072, -0.36], [0.1853, 16.07], [0.5373, 19.4], [0.7078, -0.04], [0.8005, 0.12], [0.8789, -6.36],
           [0.9728, 0.42], [0.973, -3.77], [0.2325, 18.98], [0.3328, 25.22], [0.4102, 19.75], [0.5086, 15.59], [0.5832, 15.28], [0.8461, -7.69],
           [0.9252, -1.75], [0.0198, 0.85], [0.2801, 20.6], [0.4567, 25.72], [0.6291, 8.69], [0.7229, 1.95], [0.7232, -1.33], [0.7993, -1.88],
           [0.892, -5.27], [0.0671, 7.31], [0.1488, 11.06], [0.3108, 21.03], [0.311, 24.59], [0.4904, 18.57], [0.5855, 15.7], [0.6631, 5.47],
           [0.7568, 1.29]]
      - label: "Orbit"
        style: points
        points:
          [[0, -0.05], [0.0125, 0.81], [0.025, 1.72], [0.0375, 2.69], [0.05, 3.71], [0.0625, 4.76], [0.075, 5.84], [0.0875, 6.95],
           [0.1, 8.07], [0.1125, 9.21], [0.125, 10.34], [0.1375, 11.47], [0.15, 12.58], [0.1625, 13.67], [0.175, 14.74], [0.1875, 15.77],
           [0.2, 16.75], [0.2125, 17.7], [0.225, 18.59], [0.2375, 19.42], [0.25, 20.19], [0.2625, 20.89], [0.275, 21.53], [0.2875, 22.09],
           [0.3, 22.57], [0.3125, 22.97], [0.325, 23.3], [0.3375, 23.54], [0.35, 23.69], [0.3625, 23.77], [0.375, 23.76], [0.3875, 23.67],
           [0.4, 23.49], [0.4125, 23.24], [0.425, 22.9], [0.4375, 22.49], [0.45, 22], [0.4625, 21.45], [0.475, 20.82], [0.4875, 20.13],
           [0.5, 19.38], [0.5125, 18.57], [0.525, 17.71], [0.5375, 16.81], [0.55, 15.86], [0.5625, 14.87], [0.575, 13.86], [0.5875, 12.82],
           [0.6, 11.75], [0.6125, 10.68], [0.625, 9.6], [0.6375, 8.51], [0.65, 7.43], [0.6625, 6.37], [0.675, 5.32], [0.6875, 4.29],
           [0.7, 3.29], [0.7125, 2.33], [0.725, 1.41], [0.7375, 0.55], [0.75, -0.27], [0.7625, -1.03], [0.775, -1.72], [0.7875, -2.34],
           [0.8, -2.89], [0.8125, -3.36], [0.825, -3.75], [0.8375, -4.06], [0.85, -4.28], [0.8625, -4.41], [0.875, -4.45], [0.8875, -4.4],
           [0.9, -4.26], [0.9125, -4.03], [0.925, -3.71], [0.9375, -3.3], [0.95, -2.81], [0.9625, -2.23], [0.975, -1.58], [0.9875, -0.85],
           [1, -0.05]]
---

## Plain-language summary
This star is a little heavier than the Sun and about 900 light-years away. Something swings it around once in just under a year. The companion weighs more than the Sun but hardly shines. The best guess is a white dwarf, the burnt-out core of a star. Most white dwarfs have about 0.6 solar masses, so this one would be unusually heavy.

## How we found it
ESA's orbits from positions include some with a companion as heavy as the star itself. We took those bright enough for single Gaia velocities and asked whether the velocities agree. If a companion shines, the positions show too small a wobble, and the velocities come out larger than predicted.

## Evidence
- **Two measurements agree.** The orbit fits 69 position visits and 81 velocities together (chart).
- **The mass does not rest on the distance.** A period near one year can be confused with the yearly parallax shift. So we also worked out the mass from the velocities and the tilt alone. It agrees.
- **No single normal star.** One of this mass would be as bright as the visible star, and the wobble of the light would almost vanish.
- **Probably not two red dwarfs.** Two of 0.56 solar masses each would give a light ratio of 0.88. We measure 1.07 ± 0.05.
- **A round orbit.** Ordinary pairs with such periods mostly have stretched orbits. A star that swelled up before it became a white dwarf would have rounded this one.
- **Extra far-ultraviolet light.** GALEX measured magnitude 19.16. We compared it with 91 stars of nearly the same colour within about three degrees. For its visible brightness, this star is 1.0 magnitudes brighter than the middle of the group, and only 2 of them come out as bright. A warm white dwarf would do this.

## White dwarf or neutron star?
The mass alone allows both, since the lightest known neutron stars have about 1.2 solar masses. The explosion that makes a neutron star usually leaves a stretched orbit, so a white dwarf is more likely.

## Limitations
- We ran the velocity test on 76 control stars with a small wobble. The middle value was 1.01, close to 1 as it should be. About a tenth gave velocities more than 1.4 times the predicted ones, which is what a shining companion of nearly equal mass would do. We did not check each of these stars, so the result here still needs confirmation.
- The period is close to one year, so the parallax (3.77 ± 0.08 mas) is less certain than usual.
- The star's own mass comes from its brightness.
- Young, active stars can also be bright in the far ultraviolet.

## What would settle it
A few velocities from a ground telescope, and an ultraviolet spectrum to look for the white dwarf itself.
