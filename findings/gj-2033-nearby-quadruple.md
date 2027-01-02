---
id: gj-2033-nearby-quadruple
name: "GJ 2033, a red dwarf pair 72 light-years away, is probably four stars"
short_description: "Star B of a nearby red dwarf pair circles an unseen companion of 0.12 solar masses; star A has one too"
claim: "GJ 2033 (LP 714-58) is a pair of red dwarfs 3 arcsec apart at 22 pc. Gaia DR4 visits show star B moving on an orbit with a period of about 14 years (12 to 17.5) around an unseen companion of about 0.12 solar masses. An automatic fit on exopo.st listed such a companion in December 2026, before us, with periods from 12 to 17 years. Star A also has one: Gaia DR3 gave it an orbit of 5.0 ± 0.5 years in 2022. Three public HARPS velocities, which change by 3.7 km/s, support that orbit and give its companion about 0.16 solar masses. The system then has four bodies in two close pairs."
claim_type: confirmation
status: candidate
kind: quadruple system of low-mass stars
uat:
- Multiple stars
- Low mass stars
- Astrometric binary stars
- Solar neighborhood
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 64.1741
  dec_deg: -12.5554
identifiers:
- GJ 2033
- LP 714-58
- HIP 19948
- WDS 04167-1233
- Gaia DR4 3177244255271333248
- Gaia DR4 3177244255271333376
summary_rows:
- label: Companion of star B, mass
  value: about 0.12 solar masses
  dim: if it gives no light and star B has 0.43; the fit error is 0.001
- label: Companion of star B, period
  value: 14.1 years (11.9 to 17.5)
  dim: 95% range; eccentricity 0.71 ± 0.03
- label: Companion of star A, mass
  value: 0.16 solar masses (0.155 to 0.23)
  dim: from the HARPS velocities, if star A has 0.53
- label: Companion of star A, period
  value: 5.4 years (5.0 to 6.4)
  dim: Gaia DR3 gave 5.0 ± 0.5
- label: Distance
  value: about 22 pc
  dim: parallax 45.7 mas with the orbit included
reproduce:
  files:
  - path: findings/code/gj-2033-nearby-quadruple/chart.csv
    label: The numbers in the chart
  - path: findings/code/gj-2033-nearby-quadruple/harps_velocities.csv
    label: The three HARPS velocities used
  - path: findings/code/gj-2033-nearby-quadruple/PROTOCOL.md
    label: Rules, with later changes
  - path: findings/code/gj-2033-nearby-quadruple/find_hard_pulled_stars.py
    label: Finds stars pulled too hard
  - path: findings/code/gj-2033-nearby-quadruple/search_orbits.py
    label: Searches for orbits
  - path: findings/code/gj-2033-nearby-quadruple/fit_gj2033.py
    label: Orbits of both stars
  - path: findings/code/gj-2033-nearby-quadruple/predict_and_check.py
    label: Predicted position and checks
  - path: findings/code/gj-2033-nearby-quadruple/aip.py
    label: Reads the archive
  - path: findings/code/gj-2033-nearby-quadruple/orbit.py
    label: Reads the visits and orbit formulas
  repo: null
  data_inputs: "Gaia DR4 epoch astrometry and nss_resolved_pair (Gaia@AIP); HARPS RVBank ver02 (Trifonov et al. 2020)"
credit:
  observed_by: "ESA Gaia / DPAC; ESO HARPS"
  measured_by: "Gaia DPAC (visits; orbit of star A in DR3); HARPS RVBank, Trifonov et al. 2020 (velocities); orbits fitted by Avi Agola (@Phytonking) with Claude Code (Anthropic)"
  found_by: "Companion of star A: Gaia DR3 (2022). Companion of star B: first listed by the automatic fits of exopo.st (Thompson and colleagues, December 2026); found again on its own and measured by Avi Agola (@Phytonking) with Claude Code (Anthropic). Wide pair: Hipparcos (HDS 544)"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC and ESO"
known_check:
  date: '2027-01-02'
  sources:
  - "Gaia DR3 and DR4 tables of orbits, accelerations, velocity trends and pairs"
  - "SIMBAD with the titles of linked papers; WDS; GitHub code search by Gaia number; Skydex; a web search by name"
  - "Texts of Tokovinin et al. 2020 (arXiv:2005.05305), Horch et al. 2021 (arXiv:2104.07760), Makarov 2021 (arXiv:2109.11951) and the HARPS M dwarf paper of 2025 (arXiv:2502.06513)"
  - "Added after publication: exopo.st (Thompson et al. 2026, arXiv:2611.12841, with its Gaia DR4 sets of 4, 15 and 22 December 2026) and OpenOrbit v2.4 (arXiv:2612.30798)"
  - "Not checked: ADS full text, the separate data tables of those papers, the ESO archive"
  result: "Star A has an orbit in Gaia DR3 and a velocity trend in DR3 and DR4. Star B has no orbit in either release. OpenOrbit does not list it. The automatic fits of exopo.st do: 168 Jupiter masses and 17.3 years (4 December), 157 and 15.6 (15 December), 240 and 11.6 (22 December)."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/gj-2033-nearby-quadruple/chart.csv", "x": "year", "y": ["shift_mas"], "by": "group"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Shift of star B from a straight path, along the scan (mas)"
    series:
      - label: "Gaia visits"
        style: points
        points:
          [[2014.983, 51.94], [2014.984, 52.82], [2014.984, 51.88], [2015.122, 49.67], [2015.22, -11.4], [2015.583, -41.38], [2015.677, 2.99], [2015.677, 3.1],
           [2016.007, 30.64], [2016.065, 13.44], [2016.151, 28.98], [2016.151, 29.26], [2016.26, 0.78], [2016.283, 13.81], [2016.284, 14.63], [2016.622, -14.61],
           [2016.623, -14.5], [2016.707, -6.69], [2016.707, -6.56], [2017.179, -2.3], [2017.663, 14.07], [2017.737, -1.63], [2018.064, -6.93], [2018.207, -9.34],
           [2018.207, -9.3], [2018.479, 4.74], [2018.48, 4.56], [2018.704, 0.51], [2018.705, 0.44], [2018.766, 21.16], [2019.182, -26.21], [2019.234, -0.17],
           [2019.234, -0.32], [2019.601, -26.25], [2019.747, -5.22], [2020.005, 3.18], [2020.005, 3.23], [2020.043, 36.8], [2020.043, 36.76]]
      - label: "Orbit model"
        style: points
        points:
          [[2014.983, 52.06], [2014.984, 52.07], [2014.984, 52.07], [2015.122, 49.8], [2015.22, -12.45], [2015.583, -40.88], [2015.677, 2.93], [2015.677, 3.1],
           [2016.007, 30.56], [2016.065, 13.91], [2016.151, 28.95], [2016.151, 28.94], [2016.26, 0.06], [2016.283, 14.97], [2016.284, 15.06], [2016.622, -14.69],
           [2016.623, -14.68], [2016.707, -6.55], [2016.707, -6.46], [2017.179, -2.54], [2017.663, 13.93], [2017.737, -1.62], [2018.064, -6.89], [2018.207, -9.45],
           [2018.207, -9.43], [2018.479, 4.82], [2018.48, 4.63], [2018.704, 0.43], [2018.705, 0.5], [2018.766, 20.96], [2019.182, -26.41], [2019.234, 0.03],
           [2019.234, 0.12], [2019.601, -26.22], [2019.747, -5.61], [2020.005, 2.87], [2020.005, 3.04], [2020.043, 36.7], [2020.043, 36.79]]
---

## Plain-language summary
GJ 2033 looks like two small red stars side by side, 72 light-years away. Gaia shows that each of them also swings around something unseen. For star A this was known since 2022. For star B an automatic fit on exopo.st had it a few weeks before us: its path bends around a dim body of about 0.12 solar masses, most likely a very small red star. That makes four bodies where telescopes see two.

## How we found it
We looked for stars in close pairs that are pulled much harder than their visible partner could do. 128 stars passed. For most of the best ones ESA already lists an orbit, and our periods agree. In GJ 2033 both stars are pulled. They are some 70 au apart, so they move each other very little.

## Evidence for the companion of star B
- **The path.** A straight path misses the 39 visits by 14.5 mas on average. An orbit misses them by 0.36 mas. The swing covers more than 90 mas (chart).
- **The turn was seen.** The companion passed closest in mid 2017, in the middle of the visits. That is why its mass is well known although Gaia saw only a third of the orbit.
- **Fewer visits.** Leaving out a third of the visits, in three ways, gives 0.121 to 0.124 solar masses and periods of 12 to 16 years.

## Evidence for the companion of star A
The period, 5.4 years (5.0 to 6.4), agrees with the orbit in Gaia DR3. HARPS measured 46.12 km/s in November 2010 and 49.76 and 49.81 km/s in August and September 2012. The orbit from Gaia fits that change with a companion of about 0.16 solar masses.

## Correction, 2 January 2027
The first version of this page called the companion of star B a new discovery. That was wrong. The website exopo.st fits Gaia data by machine for many near stars, and three of its sets from December 2026 already give star B a companion of 0.15 to 0.23 solar masses with a period of 11.6 to 17.3 years. We had not checked it. Our fit was made without knowing theirs. It uses the same Gaia visits, so it supports their result but is not fully independent.

## Limitations
- The period of star B is uncertain, and another unseen body could change it.
- The masses rest on masses for the visible stars taken from their brightness, good to about 10%.
- If the companion of star B gives some light, it is slightly heavier than stated.
- We assume that HARPS pointed at star A. The catalogue does not say so.
- Star A's fit is less settled than star B's, and depends on only three velocities.

## What would settle it
The companion of star B should now stand about 0.35 arcsec (0.23 to 0.43) from it, at position angle 107 degrees (101 to 117). It should be about 4 magnitudes fainter in visible light and less in the infrared. A large telescope with adaptive optics could see it. It closes in during the next years, so sooner is better.
