---
id: lp-425-244-companion
name: "LP 425-244, a red dwarf 125 light-years away, circles an unseen body near the brown dwarf limit"
short_description: "An unseen companion of about 0.07 solar masses, a heavy brown dwarf or one of the smallest stars"
claim: "The red dwarf LP 425-244 (38 pc) moves on an orbit around an unseen companion. Gaia DR4 visits together with its position in 2001 (UCAC5) give the companion about 0.067 solar masses (0.051 to 0.098) and a period of about 21 years (16 to 45), for a star of 0.26 solar masses. That is a heavy brown dwarf or one of the smallest stars. Gaia DR3 listed the star as accelerating in 2022, without naming a companion. We found no published orbit or companion mass."
claim_type: new candidate
status: candidate
kind: unseen companion of a red dwarf
uat:
- Brown dwarfs
- Low mass stars
- Astrometric binary stars
- Solar neighborhood
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 129.02635
  dec_deg: 17.01320
identifiers:
- LP 425-244
- LSPM J0836+1700
- EPIC 211778622
- TIC 21223646
- 2MASS J08360632+1700479
- Gaia DR4 658854172256346752
- Gaia DR3 658854172256346752
summary_rows:
- label: Companion mass
  value: 0.067 solar masses (0.051 to 0.098)
  dim: 95% range, if it gives no light and the star has 0.26; the limit between brown dwarfs and stars is near 0.075
- label: Period
  value: 21 years (16 to 45)
  dim: 95% range; Gaia alone allows 6 to 35
- label: Separation now
  value: about 0.14 arcsec
  dim: 0.12 to 0.23, from the period and masses
- label: Distance
  value: 38 pc
  dim: parallax 26.08 mas with the orbit included
reproduce:
  files:
  - path: findings/code/lp-425-244-companion/chart.csv
    label: The numbers in the chart
  - path: findings/code/lp-425-244-companion/PROTOCOL.md
    label: Rules, with later changes
  - path: findings/code/lp-425-244-companion/find_wobbling_stars.py
    label: Selects the stars
  - path: findings/code/lp-425-244-companion/search_orbits.py
    label: Searches for orbits
  - path: findings/code/lp-425-244-companion/orbit_search_functions.py
    label: Functions for the search
  - path: findings/code/lp-425-244-companion/check_ucac5_motion.py
    label: Tests the orbit with UCAC5
  - path: findings/code/lp-425-244-companion/fit_joint.py
    label: Joint fit and stress tests
  - path: findings/code/lp-425-244-companion/image_test.py
    label: Image test on real close doubles
  - path: findings/code/lp-425-244-companion/image_test_result.txt
    label: Result of the image test
  - path: findings/code/lp-425-244-companion/make_chart.py
    label: Makes the chart numbers
  - path: findings/code/lp-425-244-companion/mass_function.py
    label: Turns an orbit into a mass
  - path: findings/code/lp-425-244-companion/openorbit_lookup.py
    label: Looks up stars in OpenOrbit
  - path: findings/code/lp-425-244-companion/aip.py
    label: Reads the archive
  - path: findings/code/lp-425-244-companion/orbit.py
    label: Reads the visits and orbit formulas
  repo: null
  data_inputs: "Gaia DR4 epoch astrometry and gaia_source (Gaia@AIP); UCAC5 (Zacharias et al. 2017); WDS; exopo.st; OpenOrbit v2.4"
credit:
  observed_by: "ESA Gaia / DPAC; US Naval Observatory (UCAC)"
  measured_by: "Gaia DPAC (visits; acceleration in DR3); Zacharias et al. 2017 (UCAC5); orbit fitted by Avi Agola (@Phytonking) with Claude Code (Anthropic)"
  found_by: "Gaia DR3 flagged the acceleration in 2022. Orbit and companion mass: Avi Agola (@Phytonking) with Claude Code (Anthropic)"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC"
known_check:
  date: '2027-01-02'
  sources:
  - "Gaia DR3 and DR4 tables of orbits, accelerations, velocity orbits, pairs and planet candidates"
  - "OpenOrbit v2.4 (El-Badry et al. 2026, arXiv:2612.30798), full table; exopo.st (Thompson et al. 2026, arXiv:2611.12841), its G23H, NEARBY, NSS and DR4 sets"
  - "SIMBAD with the titles of its 10 linked papers; WDS; GitHub code search by name and number; Skydex; a web search by name"
  - "Not checked: ADS full text, and sharp images in telescope archives"
  result: "No orbit or companion found in any of these. Gaia DR3 has an acceleration (type Acceleration7). The forecast dr4cast (Zenodo, September 2026) ranked the star 194th among 1,000 stars likely to get a companion below 80 Jupiter masses in Gaia DR4."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/lp-425-244-companion/chart.csv", "x": "year", "y": ["shift_mas"], "by": "group"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Shift from a straight path, along the scan (mas)"
    series:
      - label: "Gaia visits"
        style: points
        points:
          [[2014.94, 4.91], [2015.413, -3.08], [2015.706, 0.69], [2015.706, 0.76], [2015.707, 0.69], [2015.707, 0.69], [2015.734, -0.11], [2015.734, -0.08],
           [2015.735, -0.18], [2015.735, -0.11], [2015.836, 0.52], [2016.204, 0.72], [2016.204, 0.76], [2016.245, 0.39], [2016.727, -1.93], [2016.727, -1.87],
           [2016.778, 0.43], [2016.864, -2.35], [2016.864, -2.23], [2017.227, 0.5], [2017.227, 0.31], [2017.287, 1.87], [2017.369, -0.02], [2017.819, 1.14],
           [2017.892, -2.11], [2018.254, -0.22], [2018.328, 0.54], [2018.328, 0.52], [2018.78, 0], [2018.78, -0.12], [2018.858, 0.66], [2018.917, 0.43],
           [2019.369, -3], [2019.422, -0.25], [2019.423, 0.17], [2019.794, -0.88], [2019.88, 4.55], [2019.88, 4.25], [2019.929, -0.13], [2019.93, 0.08]]
      - label: "Orbit model"
        style: points
        points:
          [[2014.94, 4.94], [2015.413, -3.05], [2015.706, 0.71], [2015.706, 0.69], [2015.707, 0.69], [2015.707, 0.68], [2015.734, -0.1], [2015.734, -0.1],
           [2015.735, -0.11], [2015.735, -0.12], [2015.836, 0.47], [2016.204, 0.74], [2016.204, 0.74], [2016.245, 0.28], [2016.727, -1.88], [2016.727, -1.87],
           [2016.778, 0.37], [2016.864, -2.34], [2016.864, -2.34], [2017.227, 0.33], [2017.227, 0.34], [2017.287, 1.75], [2017.369, 0.06], [2017.819, 1.13],
           [2017.892, -2.11], [2018.254, -0.2], [2018.328, 0.48], [2018.328, 0.48], [2018.78, -0.03], [2018.78, -0.03], [2018.858, 0.7], [2018.917, 0.56],
           [2019.369, -2.99], [2019.422, -0.01], [2019.423, 0.02], [2019.794, -1.02], [2019.88, 4.45], [2019.88, 4.45], [2019.929, 0.08], [2019.93, 0.03]]
---

## Plain-language summary
LP 425-244 is a small red star 125 light-years away. It does not move in a straight line: something unseen pulls it around. By its weight that body sits right at the border between brown dwarfs, which never become real stars, and the smallest true stars.

## How we found it
We took all stars within 50 pc that wobble strongly in Gaia DR4 but have no orbit or acceleration in ESA's tables, and searched 1,831 of them for an orbit. 79 showed one. Most of those 79 already had an automatic fit on exopo.st or an orbit in OpenOrbit. Of the 13 others, this is the only one that passed our checks for hidden doubles.

## Evidence
- **The path.** A straight path misses the 40 visits by 1.69 mas on average, a curved one by 0.27 mas, and an orbit by 0.09 mas (chart).
- **The place in 2001.** From 2001 to 2015 the star moved 304.5 ± 1.7 mas per year to the south (UCAC5, corrected with 22 comparison stars). In Gaia DR4 it moves 315.5. An orbit explains that difference. It also rules out the shorter periods that Gaia alone allows.
- **Fewer visits.** Leaving out a third of the visits, in three ways, gives 0.069 to 0.070 solar masses and periods of 19 to 21 years.

## Could it be a second star that gives light?
Two stars of similar brightness can imitate a light companion, because their common centre of light hardly moves. Gaia's image of LP 425-244 looks like that of a single star. Among 128 known doubles with a separation of 0.10 to 0.20 arcsec, only 4 look this clean. So a bright companion is unlikely, but not ruled out. One thing speaks for it: the star is 0.6 magnitudes brighter than normal for its colour, where about 0.45 is the usual scatter.

## Limitations
- Gaia saw only about a quarter of the orbit. The result leans on one old position.
- The mass depends on the mass of the star. With 0.20 or 0.33 instead of 0.26, the companion gets 0.057 or 0.078.
- There is no measured change of velocity.
- If the companion gives light, it is heavier than stated.

## What would settle it
An infrared image from a large telescope with adaptive optics. The companion should stand about 0.14 arcsec away. We cannot say well in which direction.
