---
id: five-infrared-faint-white-dwarfs-near-the-sun
name: "Five infrared-faint white dwarf candidates within 100 parsecs"
batch_count: 5
short_description: "Five rare dead stars that fade in red light where others stay bright; four get a first distance"
claim: "Gaia DR4 shows five faint stars, 79 to 99 pc away, with the unusual colours of infrared-faint white dwarfs: J2251-4224, J1417-1747, J2119-2625, J0539+0516 and J0310+2725. Each is brighter in r than in i, at an absolute g magnitude near 16. At that magnitude ordinary cold white dwarfs are about 0.3 magnitude brighter in i than in r. Their places match the 105 infrared-faint white dwarfs of Bergeron et al. (2022), and none of the five is in that sample. DR3 gives no parallax for any of them; DR2 gave one for J1417-1747 only. They have no spectra yet."
claim_type: new discovery
status: candidate
kind: white-dwarf-candidates
uat:
- White dwarf stars
- Solar neighborhood
- Stellar colors
- Trigonometric parallax
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
coords:
  ra_deg: 342.91239
  dec_deg: -42.40893
identifiers:
- J2251-4224
- Gaia DR4 6544436870884157568
- J1417-1747
- Gaia DR4 6296306817669089536
- J2119-2625
- Gaia DR4 6791150512604901120
- J0539+0516
- Gaia DR4 3332703070450422912
- J0310+2725
- Gaia DR4 115609872385172864
summary_rows:
- label: Distances
  value: 79 to 99 pc (258 to 322 light-years)
  dim: from Gaia DR4, each good to 6 to 10 percent
- label: Strongest case
  value: J2251-4224, r - i = -0.49
  dim: also 0.48 magnitude fainter in z than in i (DECam)
- label: Absolute g magnitude
  value: 15.9 to 16.4
  dim: too faint for a warm white dwarf of the same g - r colour
- label: Independent motion
  value: all five
  dim: DECam, Pan-STARRS or SDSS places follow Gaia's path
reproduce:
  files:
  - path: findings/code/five-infrared-faint-white-dwarfs-near-the-sun/colours.csv
    label: The numbers in the chart
  - path: findings/code/five-infrared-faint-white-dwarfs-near-the-sun/five.csv
    label: The five stars with all measured values
  - path: findings/code/five-infrared-faint-white-dwarfs-near-the-sun/PROTOCOL.md
    label: Rules, written before the search
  - path: findings/code/five-infrared-faint-white-dwarfs-near-the-sun/get_dr4.py
    label: Gets faint DR4 stars with good parallaxes
  - path: findings/code/five-infrared-faint-white-dwarfs-near-the-sun/compare_dr3.py
    label: Finds the white dwarfs and compares them with DR3
  - path: findings/code/five-infrared-faint-white-dwarfs-near-the-sun/surveys.py
    label: Gets DECam exposures and Pan-STARRS magnitudes
  - path: findings/code/five-infrared-faint-white-dwarfs-near-the-sun/decam_motion.py
    label: Fits each motion from DECam alone
  - path: findings/code/five-infrared-faint-white-dwarfs-near-the-sun/all_survey_motion.py
    label: Checks the motions with all surveys
  - path: findings/code/five-infrared-faint-white-dwarfs-near-the-sun/known_check.py
    label: Checks lists of known objects
  repo: null
  data_inputs: "Gaia DR4 and DR3 (Gaia@AIP); NOIRLab Source Catalog DR2; Pan-STARRS1, SDSS DR16, DES DR2, VHS, USNO-B1.0 and Bergeron et al. 2022 (VizieR); SIMBAD"
credit:
  observed_by: "ESA Gaia / DPAC; Pan-STARRS1; DECam; SDSS"
  measured_by: "Gaia DPAC (distances, motions); NSC and Pan-STARRS1 teams (magnitudes and places); Bergeron et al. 2022 (comparison stars)"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis. Gentile Fusillo et al. 2019 had J1417-1747 in their Gaia DR2 white dwarf catalogue"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC and the surveys"
known_check:
  date: '2027-01-01'
  sources:
  - "Bergeron et al. 2022 (ApJ 934, 36), all tables"
  - "SIMBAD, within 45 arcsec of the place in the year 2000"
  - "The Gaia DR4 white dwarf region list of J. Gagné (Zenodo 24783628)"
  - "Zenodo records since December 2026 with white dwarf in the title, by title"
  - "GitHub code search and all Skydex files, by Gaia number and by name"
  - "Not checked: ADS full text, and the 47 infrared-faint stars of Caron et al. 2023 (all but four are in the 2022 sample, and the four have other names)"
  result: "No source describes any of the five as infrared-faint. SIMBAD has J1417-1747 only, as a moving star from the DR2 white dwarf catalogue. J0539+0516 and J0310+2725 are rows in J. Gagné's list, which makes no comment on single stars."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/five-infrared-faint-white-dwarfs-near-the-sun/colours.csv", "x": "r_minus_i", "y": ["abs_g"], "by": "group"}
    mode: "scatter"
    x_label: "r - i colour (left is bluer)"
    y_label: "Absolute g magnitude (fainter is lower)"
    invert_y: true
    series:
      - label: "Known infrared-faint (Bergeron et al. 2022)"
        style: points
        points:
          [[-0.53, 16.41], [0, 15.5], [-0.7, 16.29], [-0.24, 15.63], [-0.14, 15.69], [-0.21, 15.57], [-0.48, 15.94], [-0.02, 15.56],
           [-0.54, 16.18], [-0.41, 15.69], [-0.12, 15.74], [-0.54, 15.78], [-0.62, 15.89], [0.03, 15.67], [-0.49, 16.31], [-0.5, 15.88],
           [-0.33, 15.58], [-0.06, 15.81], [-0.55, 16.3], [-0.64, 16.07], [0.04, 15.64], [-0.35, 15.81], [-0.49, 15.93], [0.01, 15.59],
           [-0.23, 15.64], [-0.13, 15.79], [-0.33, 15.87], [-0.43, 15.94], [0.02, 15.71], [-0.29, 15.93], [0.12, 16.61], [-0.49, 16.08],
           [-0.35, 15.88], [-0.11, 15.43], [-0.16, 15.48], [-0.33, 15.8], [0.24, 15.73], [0.18, 15.3], [0.15, 15.56], [-0.28, 15.14],
           [0.16, 15.34], [0.04, 14.79], [0.09, 15.51], [0.31, 16.26], [0.15, 15.29], [0.17, 15.47], [0.38, 16.38], [0.13, 15.52],
           [0.04, 15.54], [0.22, 15.3], [0.07, 15.34], [0.19, 14.86], [-0.01, 15.27], [0.14, 15.33], [0.09, 15.38], [0.03, 15.4],
           [0.15, 15.53], [0.15, 15.7], [0.13, 15.08], [0.21, 15.75], [0.21, 15.37], [0.25, 16.56], [0.07, 15.1], [0.19, 15.5],
           [0.16, 15.7], [0.1, 15.13], [0.21, 15.46], [0.2, 15.14], [0.15, 15.51]]
      - label: "Other cold white dwarfs new in DR4"
        style: points
        points:
          [[0.42, 16.63], [0.15, 15.6], [0.25, 16.71], [0.26, 15.74], [0.26, 15.89], [0.24, 15.9], [0.23, 15.77], [0.16, 15.87],
           [0.39, 16.36], [0.37, 16.32], [0.28, 15.81], [0.47, 17.03], [0.25, 16.02], [0.39, 16], [0.41, 16.58], [0.37, 16.07],
           [0.2, 15.89], [0.39, 16.6], [0.34, 16.05], [0.47, 16.06], [0.36, 16.8], [0.23, 15.57], [0.27, 16.34], [0.14, 15.69],
           [0.27, 15.53], [0.25, 15.66]]
      - label: "This page"
        style: points
        points:
          [[-0.49, 16.39], [-0.48, 16.26], [-0.32, 16.01], [-0.41, 15.91], [-0.09, 16.04]]
---

## Plain-language summary
White dwarfs are the cores left when stars like the Sun die. They cool for billions of years and turn redder. A few rare ones do the opposite: gas pressed into molecules blocks their red and infrared light, so they look blue although they are cold. About a hundred were known. The newest Gaia distances show five more candidates within about 320 light-years.

## Introduction
In a cold, dense atmosphere, colliding hydrogen and helium absorb infrared light. Stars with this effect test our models of old white dwarfs, which are used to date the oldest parts of the Milky Way. They are faint and their colours resemble those of distant galaxies and quasars, so a parallax is the surest way to find them.

## Methods
We took all DR4 sources within 133 pc with a parallax at least ten times its error, 15 or more visibility periods, a good fit and a motion above 40 mas a year. Of these, 4,653 are fainter than absolute G of 15 and have a white dwarf colour or no colour. DR3 has no parallax under the same number for 257 of them.

For those 257 we looked up magnitudes in Pan-STARRS and in DECam images (the NOIRLab Source Catalog). We picked out the stars that are fainter in i than in r by more than their errors.

To rule out false parallaxes, we measured the motion again without Gaia's. We fitted a straight line through the places in other surveys.

## Results
| Name | Gaia DR4 number | Distance (pc) | Parallax (mas) | g | r | i | z | Motion east, north (mas/yr) | Motion without Gaia |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| J2251-4224 | 6544436870884157568 | 80 | 12.49 ± 1.24 | 20.91 | 20.81 | 21.30 | 21.79 | 42, -134 | 42, -135 ± 6 |
| J1417-1747 | 6296306817669089536 | 79 | 12.66 ± 1.06 | 20.75 | 20.63 | 21.11 | 21.86 | 35, 54 | 32, 56 ± 5 |
| J2119-2625 | 6791150512604901120 | 91 | 10.94 ± 0.92 | 20.82 | 20.45 | 20.77 | 20.7 | 228, -96 | 224, -91 ± 6 |
| J0539+0516 | 3332703070450422912 | 92 | 10.84 ± 0.67 | 20.73 | 20.24 | 20.65 | 21.0 | 12, -93 | 26, -113 ± 14 |
| J0310+2725 | 115609872385172864 | 99 | 10.13 ± 0.80 | 21.01 | 20.57 | 20.66 | 20.82 | 7, -102 | see below |

J2251-4224 and the z value of J1417-1747 are from DECam. The rest are from Pan-STARRS.

For J0310+2725 we have no DECam images. Pan-STARRS saw it 0.46 arcsec north of Gaia's 2017.5 place in 2012, and SDSS saw it 0.9 arcsec north a few years earlier. Both fit Gaia's motion.

Second surveys agree on the colours. The Dark Energy Survey gives J2251-4224 r - i = -0.47. SDSS gives r - i of about -0.6 to -0.9 for J1417-1747 and -0.14 for J0310+2725.

## Discussion
A warm white dwarf can also be blue. But one with the g - r colour of J2251-4224 should be about three magnitudes brighter than this star is. Nearly all white dwarfs that are both this blue and this faint are infrared-faint.

J0310+2725 is the mildest case. Bergeron et al. have several known stars with its colours.

Bergeron et al. also showed that such stars are often not as cold as once thought, because helium makes the effect stronger. So we do not give temperatures.

## Limitations
- None has a spectrum. Carbon bands can also change the colours of a white dwarf. A spectrum without lines or bands would support our reading.
- The z magnitudes of J2119-2625 and J0539+0516 are poor (errors of 0.4 and 0.2), so the fading beyond i is not shown well for them.
- We have no good infrared magnitudes. VHS has a weak detection of J1417-1747 at J = 20.3 ± 0.3.
- A sixth star, J1910-3548 (Gaia DR4 6743326700305039104, 114 pc), is almost as faint but has a bluer g - r than the known stars at its r - i. We do not count it.
- We looked only at stars without a DR3 parallax. Others may hide among the rest.
