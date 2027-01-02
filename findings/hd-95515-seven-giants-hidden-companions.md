---
id: hd-95515-seven-giants-hidden-companions
name: "HD 95515 and six other bright double stars hide a third star"
short_description: "HD 95515, visible in binoculars, circles an unseen red dwarf every 316 days; six similar cases"
claim: "HD 95515 (G = 6.8, 127 pc) is an orange giant with a known neighbour 1.2 arcsec away. Gaia DR4 positions and 34 velocities show that it also circles an unseen companion of about 0.24 solar masses (0.19 to 0.29) every 316 days. The same test finds hidden companions around six more evolved or bright stars in close pairs: HD 89580, HD 232528, HD 203066, HD 21517, BD+44 1831 and BD-04 3710 (the weakest case). We found no earlier orbit for any of the seven."
claim_type: new discovery
status: candidate
kind: triple stars with an unseen inner companion
uat:
- Trinary stars
- Giant stars
- Astrometric binary stars
- Radial velocity
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 165.4550466
  dec_deg: 29.87138127
identifiers:
- HD 95515
- Gaia DR4 733143156421706240
- HD 89580
- Gaia DR4 5667836931989314688
- HD 232528
- Gaia DR4 406107407156258304
- BD-04 3710
- Gaia DR4 3641883433783093248
- HD 203066
- Gaia DR4 1759392606453245312
- BD+44 1831
- Gaia DR4 1009510386226173056
- HD 21517
- Gaia DR4 3261308065311360128
summary_rows:
- label: HD 95515, companion
  value: 0.24 solar masses (0.19 to 0.29)
  dim: 95% range, for a giant of 1.5 ± 0.25 solar masses
- label: HD 95515, orbit
  value: 316 days, eccentricity 0.41
  dim: 45 position visits and 34 velocities
- label: HD 95515, velocities
  value: chi-square 4,224 for a constant velocity, 8 for the orbit
  dim: velocity swings by 5.6 km/s each way
- label: The other six
  value: periods from 294 days to 6.5 years
  dim: masses in the table
- label: False alarms
  value: none of the stars passes
  dim: same search with the velocities shuffled
reproduce:
  files:
  - path: findings/code/hd-95515-seven-giants-hidden-companions/seven_stars.csv
    label: The seven stars with orbits and masses
  - path: findings/code/hd-95515-seven-giants-hidden-companions/chart.csv
    label: The numbers in the chart
  - path: findings/code/hd-95515-seven-giants-hidden-companions/pick_stars.py
    label: Picks the 1,110 stars
  - path: findings/code/hd-95515-seven-giants-hidden-companions/predict_velocities.py
    label: Predicts velocities from positions
  - path: findings/code/hd-95515-seven-giants-hidden-companions/joint_fit.py
    label: Joint fit of positions and velocities
  - path: findings/code/hd-95515-seven-giants-hidden-companions/neighbour_light_test.py
    label: Test of light from the neighbour
  - path: findings/code/hd-95515-seven-giants-hidden-companions/shuffled_velocity_control.py
    label: False-alarm test
  - path: findings/code/hd-95515-seven-giants-hidden-companions/shuffled_velocity_control.txt
    label: Result of the false-alarm test
  - path: findings/code/hd-95515-seven-giants-hidden-companions/make_table.py
    label: Makes the table
  - path: findings/code/hd-95515-seven-giants-hidden-companions/orbit_search_functions.py
    label: Searches for orbits
  - path: findings/code/hd-95515-seven-giants-hidden-companions/mass_and_velocity_functions.py
    label: Masses and velocity curves
  - path: findings/code/hd-95515-seven-giants-hidden-companions/orbit.py
    label: Reads the visits and orbit formulas
  repo: null
  data_inputs: "Gaia DR4 nss_resolved_pair, gaia_source and epoch astrometry (Gaia@AIP); Gaia DR4 EPOCH_PARAMETERS_RVS_SINGLE (ESA)"
credit:
  observed_by: "ESA Gaia / DPAC"
  measured_by: "Gaia DPAC (visits, velocities, and the pairs in nss_resolved_pair); orbits fitted by Avi Agola (@Phytonking) with Claude Code (Anthropic)"
  found_by: "Inner orbits: Avi Agola (@Phytonking) with Claude Code (Anthropic). The wide pairs were known long before; they are in the Washington Double Star Catalog"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC"
known_check:
  date: '2027-01-02'
  sources:
  - "Gaia DR4 and DR3 tables of orbits, accelerations, velocity orbits and trends, pair orbits, masses, eclipsing stars and planet candidates"
  - "OpenOrbit v2.4 (arXiv:2612.30798), full table; exopo.st (arXiv:2611.12841)"
  - "SB9, the Multiple Star Catalog (Tokovinin 2018), WDS, APOGEE binaries (Price-Whelan et al. 2018) and SIMBAD, by position; GitHub code search by Gaia number; Skydex"
  - "Not checked: ADS full text, and papers on single stars"
  result: "No inner orbit found. The Multiple Star Catalog lists an inner companion of HD 95515 at 0.26 arcsec (CHR 34) and notes that it is likely bogus. Ours is about thirty times closer to the star. exopo.st lists four of the seven, with periods that do not match; for HD 203066 it has 2.1 to 2.6 years where we get 2.8. BD+44 1831 is in the APOGEE binary study."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-95515-seven-giants-hidden-companions/chart.csv", "x": "phase", "y": ["velocity_km_s"], "by": "group"}
    mode: "scatter"
    x_label: "Phase of the 316-day orbit"
    y_label: "Velocity of HD 95515 (km/s)"
    series:
      - label: "Gaia visits"
        style: points
        points:
          [[0.4876, 19.03], [0.2657, 17.83], [0.6759, 17.81], [0.8373, 14.53], [0.965, 8.29], [0.023, 8.3], [0.3216, 18.26], [0.3219, 18.34],
           [0.3486, 18.75], [0.3488, 18.66], [0.5937, 18.37], [0.594, 18.48], [0.6381, 18.06], [0.6383, 17.99], [0.9098, 10.8], [0.9104, 11.05],
           [0.9106, 10.94], [0.912, 10.97], [0.9231, 10.26], [0.9239, 10.18], [0.9241, 10.08], [0.9249, 10.33], [0.0544, 10.1], [0.1667, 15.54],
           [0.1669, 15.6], [0.5026, 18.72], [0.5028, 18.44], [0.5543, 18.79], [0.6658, 17.71], [0.6883, 17.25], [0.6885, 17.83], [0.2805, 17.5],
           [0.3481, 18.58], [0.4414, 19.03]]
      - label: "Orbit"
        style: points
        points:
          [[0, 7.62], [0.0125, 7.86], [0.025, 8.31], [0.0375, 8.93], [0.05, 9.65], [0.0625, 10.43], [0.075, 11.2], [0.0875, 11.96],
           [0.1, 12.67], [0.1125, 13.32], [0.125, 13.92], [0.1375, 14.47], [0.15, 14.96], [0.1625, 15.4], [0.175, 15.8], [0.1875, 16.15],
           [0.2, 16.47], [0.2125, 16.76], [0.225, 17.02], [0.2375, 17.26], [0.25, 17.47], [0.2625, 17.66], [0.275, 17.83], [0.2875, 17.98],
           [0.3, 18.11], [0.3125, 18.24], [0.325, 18.34], [0.3375, 18.44], [0.35, 18.52], [0.3625, 18.6], [0.375, 18.66], [0.3875, 18.71],
           [0.4, 18.76], [0.4125, 18.8], [0.425, 18.82], [0.4375, 18.84], [0.45, 18.86], [0.4625, 18.86], [0.475, 18.86], [0.4875, 18.85],
           [0.5, 18.83], [0.5125, 18.81], [0.525, 18.78], [0.5375, 18.74], [0.55, 18.69], [0.5625, 18.64], [0.575, 18.58], [0.5875, 18.51],
           [0.6, 18.43], [0.6125, 18.34], [0.625, 18.25], [0.6375, 18.14], [0.65, 18.02], [0.6625, 17.9], [0.675, 17.76], [0.6875, 17.61],
           [0.7, 17.44], [0.7125, 17.26], [0.725, 17.07], [0.7375, 16.86], [0.75, 16.63], [0.7625, 16.37], [0.775, 16.1], [0.7875, 15.8],
           [0.8, 15.47], [0.8125, 15.12], [0.825, 14.72], [0.8375, 14.3], [0.85, 13.83], [0.8625, 13.32], [0.875, 12.77], [0.8875, 12.18],
           [0.9, 11.54], [0.9125, 10.87], [0.925, 10.18], [0.9375, 9.49], [0.95, 8.84], [0.9625, 8.28], [0.975, 7.85], [0.9875, 7.62],
           [1, 7.62]]
---

## Plain-language summary
HD 95515 is bright enough for binoculars. It was known as a double star. Gaia shows that the brighter star also circles a third one, a faint red dwarf about as far from it as the Earth is from the Sun. Six other bright double stars hide a third star too.

## How we found them
Our entries hidden-third-stars-close-pairs, hidden-third-stars-calm-pairs and hidden-third-stars-rest left out giants. Here we tested them: 1,110 evolved or very bright stars in pairs 0.6 arcsec apart or more. 110 show an orbit in the positions. Eight passed the joint fit with the velocities and the test for light from the neighbour. We leave out one of these, HD 97105, because its period is not fixed.

## Evidence for HD 95515
- **Two measurements agree.** One orbit fits the positions and the velocities (chart). The typical error of a velocity is well below the swing of 5.6 km/s.
- **No rival orbit.** The next best period is far worse.
- **Dark enough.** The light test gives 1.04 ± 0.04, where 1 means that the companion adds no light. That fits a red dwarf beside a giant.

## The others
- **HD 89580** (294 days) and **HD 232528** (345 days) swing by about 12 km/s. Their companions give some light, so they are normal stars. HD 89580's has about 0.9 solar masses.
- **HD 203066** has a companion of 0.26 solar masses every 2.8 years.
- **HD 21517** has one of 0.4 solar masses every 6.5 years, on a very stretched orbit (eccentricity 0.88).
- **BD+44 1831** has one of 0.5 to 0.7 solar masses every 4.5 years. It rests on 10 velocities.
- **BD-04 3710** is the weakest case, with a small swing and 14 velocities.

## Limitations
- We assumed 1.5 ± 0.25 solar masses for every visible star. A better mass for each star would shift the companion masses.
- Periods of 294 to 345 days are near one year, where orbits can mix with the yearly parallax shift. The velocities do not have this problem, and they agree.
- The neighbour's light reaches every measurement. Our test allows for simple forms of this, not for every form.

## What would settle it
These stars are bright. A small telescope with a spectrograph could follow HD 95515 through one orbit within a year.
