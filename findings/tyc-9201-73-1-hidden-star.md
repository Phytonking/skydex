---
id: tyc-9201-73-1-hidden-star
name: "The Sun-like star TYC 9201-73-1 circles an unseen star, and BD-11 126 probably does too"
short_description: "Gaia positions and velocities show a hidden third star in a pair 430 light-years away; a second pair looks alike"
claim: "TYC 9201-73-1 (132 pc) is a Sun-like star with a red dwarf 1.3 arcsec away. Gaia DR4 positions and velocities show that it also circles an unseen companion every 7.5 to 20 years. Its velocity rose from -1 to +11 km/s between 2014 and 2019. The companion has about 0.6 solar masses (0.46 to 0.77) if it is a normal star, or 0.55 to 1.3 if it gives no light, as a white dwarf would. BD-11 126 (130 pc), also with a red dwarf beside it, shows a similar orbit with a companion of about 0.2 solar masses (0.13 to 0.46). We found no earlier report of either companion."
claim_type: new discovery
status: candidate
kind: triple stars with an unseen inner companion
uat:
- Trinary stars
- Astrometric binary stars
- Radial velocity
- White dwarf stars
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 121.96836
  dec_deg: -72.77226
identifiers:
- TYC 9201-73-1
- TIC 287350667
- 2MASS J08075239-7246200
- GALAH 181221004601064
- Gaia DR4 5221093125556586752
- Gaia DR4 5221093125560124928
- BD-11 126
- TIC 3892732
- TYC 5269-1484-1
- Gaia DR4 2377684931469989504
- Gaia DR4 2377684931471674112
summary_rows:
- label: TYC 9201-73-1, companion mass
  value: 0.6 solar masses (0.46 to 0.77) as a normal star
  dim: 0.55 to 1.3 if it gives no light; 95% ranges, for a star of 0.97
- label: TYC 9201-73-1, period
  value: 7.5 to 12 years (normal star) or 8 to 20 years (no light)
  dim: 95% ranges
- label: TYC 9201-73-1, velocity
  value: rises from -1 to +11 km/s
  dim: 18 Gaia visits from August 2014 to November 2019, and one GALAH spectrum
- label: BD-11 126, companion mass
  value: 0.2 solar masses (0.13 to 0.46)
  dim: if it gives no light; period 6 to 55 years
- label: Distances
  value: 132 and 130 pc
  dim: parallaxes 7.56 and 7.71 mas with the orbits included
reproduce:
  files:
  - path: findings/code/tyc-9201-73-1-hidden-star/chart.csv
    label: The numbers in the chart
  - path: findings/code/tyc-9201-73-1-hidden-star/PROTOCOL.md
    label: Rules, with later changes
  - path: findings/code/tyc-9201-73-1-hidden-star/fit_results.txt
    label: Results of the joint fits
  - path: findings/code/tyc-9201-73-1-hidden-star/find_hard_pulled_stars.py
    label: Finds stars pulled too hard
  - path: findings/code/tyc-9201-73-1-hidden-star/orbit_search_functions.py
    label: Searches for orbits
  - path: findings/code/tyc-9201-73-1-hidden-star/mass_function.py
    label: Turns an orbit into a mass
  - path: findings/code/tyc-9201-73-1-hidden-star/velocity_functions.py
    label: Reads the velocities
  - path: findings/code/tyc-9201-73-1-hidden-star/fit_positions_and_velocities.py
    label: Joint fit, dark body or normal star
  - path: findings/code/tyc-9201-73-1-hidden-star/tycho2_motion.py
    label: Adds the long-term motion
  - path: findings/code/tyc-9201-73-1-hidden-star/neighbour_light_test.py
    label: Test of light from the neighbour
  - path: findings/code/tyc-9201-73-1-hidden-star/make_chart.py
    label: Makes the chart numbers
  - path: findings/code/tyc-9201-73-1-hidden-star/aip.py
    label: Reads the archive
  - path: findings/code/tyc-9201-73-1-hidden-star/orbit.py
    label: Reads the visits and orbit formulas
  repo: null
  data_inputs: "Gaia DR4 epoch astrometry and nss_resolved_pair (Gaia@AIP); Gaia DR4 EPOCH_PARAMETERS_RVS_SINGLE (ESA); GALAH DR3; Tycho-2; GALEX"
credit:
  observed_by: "ESA Gaia / DPAC; GALAH; Tycho-2; GALEX"
  measured_by: "Gaia DPAC (visits, velocities, and the curved path of both stars in nss_resolved_pair); GALAH, Buder et al. 2021; orbits fitted by Avi Agola (@Phytonking) with Claude Code (Anthropic)"
  found_by: "Inner companions: Avi Agola (@Phytonking) with Claude Code (Anthropic). The wide pairs are listed by Gaia DPAC"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC"
known_check:
  date: '2027-01-02'
  sources:
  - "Gaia DR3 and DR4 tables of orbits, accelerations, velocity orbits and trends, pairs, masses and planet candidates"
  - "OpenOrbit v2.4 (arXiv:2612.30798), full table; exopo.st (arXiv:2611.12841), its G23H, NEARBY, NSS and DR4 sets"
  - "SIMBAD with linked papers; WDS; GitHub code search by name and Gaia number; Skydex; a web search for TYC 9201-73-1"
  - "Not checked: ADS full text, and lists of velocity variables from GALAH"
  result: "No orbit or inner companion found for either star. ESA's table of pairs lists a changing pull on both stars, without an orbit or a third body."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/tyc-9201-73-1-hidden-star/chart.csv", "x": "year", "y": ["velocity_km_s"], "by": "group"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Velocity of TYC 9201-73-1 (km/s)"
    series:
      - label: "Gaia visits"
        style: points
        points:
          [[2014.645, -1.05], [2014.645, 1.33], [2015.015, 1.54], [2015.54, -0.21], [2016.211, 1.87], [2016.755, 3.39], [2017.245, 1.84], [2017.789, 4.6],
           [2017.951, 6.95], [2018.017, 3.62], [2018.28, 6.28], [2018.983, 8.02], [2019.051, 8.36], [2019.051, 7.75], [2019.316, 9.06], [2019.828, 9.51],
           [2019.828, 11.13], [2019.919, 10.46]]
      - label: "GALAH"
        style: points
        points:
          [[2018.972, 7.88]]
      - label: "Orbit model"
        style: points
        points:
          [[2014.645, 0.26], [2014.645, 0.26], [2015.015, 0.31], [2015.54, 0.77], [2016.211, 1.7], [2016.755, 2.63], [2017.245, 3.56], [2017.789, 4.71],
           [2017.951, 5.08], [2018.017, 5.23], [2018.28, 5.87], [2018.972, 7.75], [2018.983, 7.79], [2019.051, 7.99], [2019.051, 7.99], [2019.316, 8.83],
           [2019.828, 10.63], [2019.828, 10.63], [2019.919, 10.98]]
---

## Plain-language summary
TYC 9201-73-1 is a star much like the Sun, 430 light-years away, with a faint red dwarf far beside it. Gaia shows that something else, which nobody has seen, swings the Sun-like star around once in about ten years. It weighs about half as much as the Sun or more. It may be an ordinary dimmer star, or a white dwarf, the burnt-out core of a star that was once the brightest of the three.

## How we found it
We looked for stars in close pairs that are pulled much harder than the visible partner can pull. 128 stars passed. Most of the best ones have an orbit in ESA's tables. These two do not.

## Evidence for TYC 9201-73-1
- **Positions.** An orbit misses the 53 Gaia visits by only 0.03 mas on average. The red dwarf beside the star is some 165 au away and can hardly move it.
- **Velocities.** Gaia's velocities climb steadily (chart). A constant velocity fits them very badly (chi-square 240 for 19 values), the orbit fits well (12).
- **A second telescope.** GALAH measured 7.88 ± 0.12 km/s on 21 December 2018. The Gaia visits nearest in time gave 8.0 and 8.4, each ± 0.9.
- **Not light from the neighbour.** Terms for light from the red dwarf do not remove the need for an orbit.

## Normal star or white dwarf?
We cannot tell yet. We fitted both cases. A normal star adds light and makes the wobble look smaller, and that fits with 0.6 solar masses. A dark body fits equally well. The motion of the star over the last century (Tycho-2) favours the dark body by a factor of about two, which is weak. GALEX saw no far-ultraviolet light, so a white dwarf would have to be cool.

## Evidence for BD-11 126
An orbit misses the 91 visits by 0.04 mas and fits far better than an evenly curved path (chi-square 28 against 209). A path whose curve changes steadily fits nearly as well as the orbit, so the period is loose. The 25 Gaia velocities fit the orbit, but fit a constant velocity almost as well. So this case rests on the positions alone. The likely companion is a red dwarf.

## Limitations
- Gaia watched for five years, which is only part of either orbit, so the periods are uncertain.
- The masses assume 0.97 and 0.94 solar masses for the visible stars, good to about 7%.
- We rounded the error of the GALAH velocity up to 0.5 km/s, because its zero point may differ from Gaia's.

## What would settle it
A few more velocities of TYC 9201-73-1. If the period is about 9 years, the velocity has turned around by now. An infrared spectrum would show the lines of a normal star of 0.6 solar masses, but not those of a white dwarf.
