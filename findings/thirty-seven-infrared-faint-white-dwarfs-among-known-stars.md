---
id: thirty-seven-infrared-faint-white-dwarfs-among-known-stars
name: "35 infrared-faint white dwarf candidates among stars Gaia already knew"
batch_count: 35
short_description: "35 known nearby stars look like a rare kind of cold dead star; a public spectrum backs up one"
claim: "Thirty-five known stars, 44 to 116 pc away by Gaia DR4, have the colours of infrared-faint white dwarfs: their i light is 0.21 to 0.85 magnitude too weak for their g - r colour. None is among the 105 such stars of Bergeron et al. (2022). Scholz (2022) listed 12 of them as unusually blue and faint without settling why. The DESI DR1 spectrum of J1519+2136, which Kilic et al. (2026) list as an ordinary type DC, falls steeply in red light. The other 34 are candidates from colours and distance only. The same test also picked J1515-0119 and J2258+0128, which Kilic et al. had already found."
claim_type: characterization
status: candidate
kind: white-dwarf-candidates
uat:
- White dwarf stars
- Solar neighborhood
- Stellar colors
- Stellar atmospheres
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 229.87425
  dec_deg: 21.60313
identifiers:
- J1901+4300
- Gaia DR4 2105736948138593280
- J1407+6955
- Gaia DR4 1674805012263764352
- J2124+0639
- Gaia DR4 1738863551836243840
- J1843+0433
- Gaia DR4 4283643292604486912
- J1916-6540
- Gaia DR4 6435128127841774464
- J1147-1246
- Gaia DR4 3573539852584541568
- J2229-7018
- Gaia DR4 6385055135655898496
- J2004-8212
- Gaia DR4 6347532750875099392
- J0348+2544
- Gaia DR4 69975466908268416
- J0154+7204
- Gaia DR4 534407181320476288
- J1651-0415
- Gaia DR4 4377579209528621184
- J0454-2136
- Gaia DR4 2974102060336094848
- J0046-3318
- Gaia DR4 5006238623525572992
- J2138-1200
- Gaia DR4 6844676417977418880
- J1519+2136
- Gaia DR4 1214994502274335360
- J0446-0753
- Gaia DR4 3187455278023085312
- J2304-4341
- Gaia DR4 6541832020464292096
- J0017-4216
- Gaia DR4 4995217801867309056
- J2240+4648
- Gaia DR4 1983698716601024512
- J0510-4528
- Gaia DR4 4810556335811436672
- J0118+1641
- Gaia DR4 2591810899675502720
- J0344-1400
- Gaia DR4 5113916546012327552
- J1348-7154
- Gaia DR4 5839918404476044416
- J0614+7246
- Gaia DR4 1113949181819591936
- J1135+1316
- Gaia DR4 3917909853636643712
- J2046+0427
- Gaia DR4 1735166306548695296
- J1138-4159
- Gaia DR4 5379547590230796160
- J2005-6202
- Gaia DR4 6442618211502215552
- J0100-3825
- Gaia DR4 4989211960118907136
- J1505+1821
- Gaia DR4 1212597601284165120
- J0320-2408
- Gaia DR4 5074143533943549824
- J0720+4310
- Gaia DR4 949875177637303168
- J0327-5227
- Gaia DR4 4735979554475417856
- J1205+5235
- Gaia DR4 1548986036976879616
- J1502-0413
- Gaia DR4 6338861456717077504
summary_rows:
- label: Distances
  value: 44 to 116 pc (142 to 380 light-years)
  dim: from Gaia DR4; 22 are within 100 pc
- label: Spectrum
  value: one, J1519+2136
  dim: DESI DR1; smooth, and weak in red light
- label: Light at 9000 angstrom
  value: 41 percent of a plain glow
  dim: J1519+2136, against a black body matched to the blue half
- label: Companions
  value: five of the 35
  dim: two with another white dwarf, three with a red dwarf
reproduce:
  files:
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/colours.csv
    label: The numbers in the chart
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/stars.csv
    label: The 35 stars and the two known ones, with all measured values
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/spectra.csv
    label: Three DESI spectra, averaged in 20 angstrom steps
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/PROTOCOL.md
    label: Rules, written before the search, with the later changes
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/magnitudes.py
    label: Gets Pan-STARRS and DECam magnitudes
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/first_flag.py
    label: First, simpler colour test
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/strict_test.py
    label: The colour test used here
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/other_surveys.py
    label: Infrared surveys, DESI, SDSS and published lists
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/get_spectra.py
    label: Downloads the public spectra
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/line_test.py
    label: Looks for spectral lines
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/companions.py
    label: Looks for companions in DR4
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/tables_and_figure.py
    label: Makes the tables
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/spectrum_figure.py
    label: Makes the spectrum figure
  - path: findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/known_check.py
    label: Checks lists of known objects
  repo: null
  data_inputs: "Gaia DR4 and DR3 (Gaia@AIP); NOIRLab Source Catalog DR2; Pan-STARRS1, VHS, VIKING and UKIDSS (VizieR); DESI DR1 and SDSS DR17 spectra; Bergeron et al. 2022; Scholz 2022; Heintz et al. 2022; SIMBAD"
credit:
  observed_by: "ESA Gaia / DPAC; Pan-STARRS1; DECam; DESI"
  measured_by: "Gaia DPAC (distances, motions); NSC and Pan-STARRS1 teams (magnitudes); DESI (spectra); Bergeron et al. 2022 (comparison stars)"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis. The stars themselves were known, most of them from the Gaia white dwarf catalogues of Gentile Fusillo et al. 2019 and 2021. Scholz 2022 first pointed out 12 of them as faint and blue. Kilic et al. 2026 found J1515-0119 and J2258+0128 to be infrared-faint"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC and the surveys"
known_check:
  date: '2027-01-02'
  sources:
  - "Bergeron et al. 2022 (ApJ 934, 36), all tables"
  - "Kilic et al. 2026 (arXiv 2606.25377), the full table of DESI DR1 white dwarfs, by Gaia number (added after first publication)"
  - "Scholz 2022 (arXiv 2203.02022), by Gaia number"
  - "Tables of Kilic et al. 2020, McCleery et al. 2020, O'Brien et al. 2024 and Jimenez-Esteban et al. 2023, by Gaia number"
  - "SIMBAD, within 45 arcsec of the place in the year 2000, with the papers for four of the stars"
  - "GitHub code search and all Skydex files, by Gaia number"
  - "arXiv and web searches for newer samples of infrared-faint white dwarfs"
  - "Not checked: ADS full text, and the table of Caron et al. 2023 (its four new infrared-faint stars have other names)"
  result: "No source we checked calls any of the 35 infrared-faint. Kilic et al. 2026 call J1515-0119 and J2258+0128 infrared-faint and list J1519+2136 as DC. Most of the others are white dwarf candidates in SIMBAD without a spectral type. Three are in Skydex files for other reasons. The five pairs were known: four are in the wide pair catalogue of El-Badry et al. 2021, and LP 230-20 and LP 230-21 come from Luyten."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/colours.csv", "x": "g_minus_r", "y": ["r_minus_i"], "by": "group"}
    mode: "scatter"
    x_label: "g - r colour (left is bluer)"
    y_label: "r - i colour (lower is weaker in i)"
    series:
      - label: "Other cold white dwarfs"
        style: points
        points:
          [[0.53, 0.05], [0.59, 0.14], [0.32, 0.14], [0.45, 0.14], [0.29, 0.11], [0.73, 0.28], [0.71, 0.3], [0.61, 0.14],
           [0.52, 0.18], [0.94, 0.23], [0.4, 0.14], [0.47, 0.23], [0.82, 0.04], [0.77, 0.34], [0.6, 0.18], [0.74, 1.18],
           [0.39, 0.1], [0.67, 0.25], [0.14, 0.05], [0.49, 0.22], [0.34, 0.13], [0.55, 0.28], [0.6, 0.3], [0.89, 0.3],
           [0.18, 0.02], [0.57, 0.19], [0.72, 0.32], [0.49, 0.29], [0.32, 0.12], [0.52, 0.2], [-0.45, 0.07], [0.65, 0.17],
           [0.52, 0.16], [0.89, 0.56], [0.61, 0.11], [0.48, 0.19], [0.38, 0.14], [0.61, -0.32], [0.28, 0.02], [0.71, 0.32],
           [0.73, 0.38], [0.38, 0.22], [0.48, 0.12], [0.38, 0.04], [0.52, 0.29], [0.23, 0], [0.13, 0.01], [0.71, 0.24],
           [0.48, 0.15], [0.7, 0.31], [0.46, 0.14], [0.6, 0.21], [-0.16, -0.07], [0.62, 0.24], [0.55, 0.16], [0.55, 0.25],
           [0.8, 0.37], [0.14, 0.08], [0.05, -0.47], [0.63, 0.22], [0.64, 0.25], [0.12, 0.03], [0.79, 0.24], [1.04, 0.33],
           [0.05, -0.06], [0.18, 0.05], [0.51, 0.23], [0.73, 0.32], [0.56, 0.17], [0.43, 0.15], [0.62, 0.18], [0.39, 0.14],
           [0.58, 0.15], [0.56, 0.17], [0.89, 0.61], [0.29, 0.06], [0.44, 0.18], [0.16, 0.04], [0.48, 0.21], [0.11, -0.39],
           [0.48, 0.18], [0.41, 0.13], [0.27, 0.06], [-0.12, -0.02], [0.92, 0.19], [0.41, 0.17], [0.12, 0.13], [0.59, 0.24],
           [0.52, 0.1], [0.62, 0.24], [0.02, -0.04], [0.89, 0.35], [0.3, 0.06], [0.34, 0.22], [0.16, 0.05], [0.76, 0.23],
           [0.29, 0.02], [0.79, 0.27], [0.55, 0], [0.33, 0.72], [0.22, 0.1], [0.49, 0.02], [0.6, 0.25], [0.27, 0.08],
           [0.58, 0.14], [0.56, 0.18], [0.22, 0.01], [0.56, 0.16], [0.49, 0], [0.54, 0.25], [0.73, 0.3], [0.35, 0.14],
           [0.33, 0.22], [0.15, 0.19], [0.51, 0.28], [0.71, 0.44], [0.53, 0.03], [0.37, 0.2], [0.74, 0.32], [0.83, 0.43],
           [0.93, -0.07], [0.17, 0.19], [0.41, 0.23], [0.59, 0.22], [0.53, 0.18], [0.56, 0.39], [0.67, 0.31], [0.63, 0.43],
           [0.63, 0.08], [0.62, 0.21], [0.29, 0.25], [0.58, 0.27], [0.6, 1.32], [0.69, 0.31], [0.49, 0.11], [0.37, -0.01],
           [0.43, 0.19], [0.97, 0.4], [0.66, 0.27], [0.81, 0.35], [0.81, 0.33], [0.65, -0.22], [0.76, 0.19], [0.61, 0.2],
           [0.6, 0.3], [1.5, 0.17], [0.16, -0.07], [0.79, 0.32], [1.05, 0.17], [0.75, 0.34], [0.68, 0.24], [0.64, 0.23],
           [0.66, 0.28], [0.59, 0.15], [0.57, 0.44], [0.69, 0.35], [0.68, 0.26], [0.22, 0.11], [0.41, 0.17], [0.67, 0.4],
           [0.35, -0.05], [0.78, 0.23], [0.48, 0.23], [0.62, 0.2], [0.52, 0.14], [0.52, 0.1], [0.19, 0.05], [0.98, 0.42],
           [0.48, 0.25], [0.71, 0.2], [0.46, 0.13], [0.53, 0.27], [0.79, 0.38], [0.69, 0.26], [0.61, 0.21], [0.43, 0.21],
           [0.12, 0.03], [0.3, 0.24], [0.39, 0.21], [-0.34, -0.54], [0.37, 0.22], [0.45, 0.14], [0.65, 0.25], [0.22, 0.06],
           [-0.03, -0.07], [0.56, 0.17], [0.72, 0.19], [0.45, 0.21], [0.16, 0.08], [0.67, 0.27], [0.14, 0.15], [0.76, 0.3],
           [0.95, 0.34], [0.54, 0.14], [0.4, 0.21], [0.7, 0.24]]
      - label: "Picked here"
        style: points
        points:
          [[0.51, -0.03], [0.44, -0.14], [0.51, -0.11], [0.54, -0.15], [-0.03, -0.58], [0.44, -0.25], [0.37, -0.18], [0.17, -0.58],
           [0.26, -0.39], [0.03, -0.46], [-0.39, -0.57], [-0.04, -0.55], [0.51, -0.38], [0.49, -0.3], [0.34, -0.35], [0.29, -0.35],
           [0.11, -0.41], [0.47, -0.23], [0.51, -0.01], [-0.04, -0.7], [0.46, -0.19], [0.2, -0.41], [0.45, -0.08], [0.29, -0.41],
           [0.22, -0.48], [0.53, -0.64], [0.41, -0.18], [0.13, -0.72], [0.23, -0.43], [0.25, -0.49], [0.46, -0.38], [-0.34, -0.61],
           [0.41, -0.36], [-0.44, -0.62], [0.32, -0.44], [-0.04, -0.55], [0.52, -0.11]]
      - label: "Known infrared-faint (Bergeron et al. 2022)"
        style: points
        points:
          [[-0.05, -0.53], [-0.15, -0.62], [0.29, -0.24], [0.56, 0.1], [0.54, -0.14], [0.31, -0.3], [0.2, -0.45], [0.53, -0.02],
           [0.04, -0.55], [0.32, -0.4], [0.39, -0.32], [0.3, -0.63], [0.55, 0.03], [-0.33, -0.57], [0.43, -0.31], [0.54, -0.1],
           [0.56, 0.04], [0.28, -0.49], [0.48, -0.06], [0.44, -0.33], [-0.08, -0.81], [-0.47, -0.68], [0.87, -0.15], [-0.23, -0.43],
           [0.34, -0.44], [0.41, -0.35], [-0.15, -0.53], [0.32, -0.49], [0.54, 0.01], [0.45, -0.22], [0.41, -0.2], [0.31, -0.32],
           [-0.01, -0.43], [0.54, 0.02], [0.46, -0.02], [0.42, -0.29], [0.57, 0.32], [0.13, -0.49], [0.45, -0.35], [0.6, 0.16],
           [0.93, 0.35], [0.43, -0.16], [0.41, -0.33]]
---

**Correction, 2 January 2027.** The first version of this page counted J1515-0119 and J2258+0128 as new and called their DESI spectra unnoticed. That was wrong. Kilic et al. (2026) had already identified both as infrared-faint. We now count 35 stars. We also add the DESI spectrum of J1519+2136.

## Plain-language summary
White dwarfs are the cores left when stars like the Sun die. In a few rare ones, gas pressed into molecules blocks the red and infrared light, so they look blue although they are cold. About a hundred are known. We found 35 more candidates among stars that were already in the catalogues. A public spectrum supports one of them.

## Introduction
Colliding hydrogen and helium in a cold, dense atmosphere absorb infrared light. Models of old white dwarfs are used to date the oldest parts of the Milky Way, and these stars test those models.

The sample of Bergeron et al. (2022) drew on Gaia DR2 and Pan-STARRS. Stars in the far south, and stars with poor early parallaxes, could be missed. We [found five](/findings/five-infrared-faint-white-dwarfs-near-the-sun) that had no DR3 parallax. Here we look at the stars that did have one.

## Methods
We started with 4,396 DR4 stars within 133 pc that are fainter than absolute G of 15, have a white dwarf colour or no colour, move more than 40 mas a year and have a DR3 parallax. We kept the 333 with Gaia G - RP below 0.5. That cut keeps 38 of the 45 Bergeron stars in the sample.

We then compared two colours from Pan-STARRS or DECam. Ordinary white dwarfs follow r - i = -0.11 + 0.60 (g - r). We call the distance below this line the deficit. A candidate needs a deficit beyond -0.20 by more than four times its error, no survey that disagrees, and no rise from i to z.

## Results
| Group | Stars with g, r and i | Middle deficit | Beyond -0.20 |
| --- | --- | --- | --- |
| Known infrared-faint | 43 | -0.37 | 34 |
| Other cold white dwarfs | 196 | -0.01 | 12 |
| Picked here | 37 | -0.42 | 37 |

The 12 in the middle row failed another part of the test or were removed by hand. The 37 picked stars include J1515-0119 and J2258+0128. Kilic et al. (2026) found these two to be infrared-faint from their DESI spectra. We did not know that when we made the test, so they are a check on it. We do not count them.

![DESI spectra of J1519+2136 and the two known stars, with the plain glow that fits their blue half.](findings/assets/thirty-seven-infrared-faint-white-dwarfs-among-known-stars/spectra.webp)

Of the 35, only J1519+2136 has a DESI DR1 spectrum. It is smooth, without hydrogen, calcium, sodium or carbon features that we can detect. At 9000 angstrom the star gives 41 percent of the light of a plain glowing body matched to its blue half. Two stars that Kilic et al. call infrared-faint, WDJ140435.27-020634.66 and WDJ163949.38+010613.09, give 48 and 53 percent. Five other cold white dwarfs we measured the same way give 60 to 85 percent. Kilic et al. list J1519+2136 as DC, with a model of 5,950 K and a mix of hydrogen and helium.

| Name | Gaia DR4 number | Distance (pc) | Absolute G | g - r | r - i | Deficit | Scholz 2022 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J1901+4300 | 2105736948138593280 | 44 | 15.56 | 0.41 | -0.18 | -0.32 ± 0.03 | no |
| J1407+6955 | 1674805012263764352 | 49 | 17.34 | -0.04 | -0.70 | -0.56 ± 0.09 | yes |
| J2124+0639 | 1738863551836243840 | 51 | 16.8 | -0.34 | -0.60 | -0.29 ± 0.06 | yes |
| J1843+0433 | 4283643292604486912 | 55 | 16.56 | 0.53 | -0.63 | -0.85 ± 0.07 | no |
| J1916-6540 | 6435128127841774464 | 57 | 16.07 | 0.13 | -0.72 | -0.68 ± 0.04 | yes |
| J1147-1246 | 3573539852584541568 | 58 | 16.26 | 0.11 | -0.41 | -0.37 ± 0.04 | yes |
| J2229-7018 | 6385055135655898496 | 62 | 16.74 | -0.44 | -0.62 | -0.25 ± 0.05 | yes |
| J2004-8212 | 6347532750875099392 | 63 | 15.86 | 0.23 | -0.43 | -0.45 ± 0.04 | yes |
| J1515-0119 (known) | 4418212520726313472 | 63 | 15.77 | 0.29 | -0.41 | -0.48 ± 0.03 | yes |
| J0348+2544 | 69975466908268416 | 63 | 16.18 | 0.17 | -0.57 | -0.57 ± 0.04 | yes |
| J0154+7204 | 534407181320476288 | 64 | 16.53 | -0.03 | -0.58 | -0.45 ± 0.07 | yes |
| J1651-0415 | 4377579209528621184 | 69 | 16.23 | 0.22 | -0.48 | -0.51 ± 0.07 | yes |
| J2258+0128 (known) | 2655449228235108224 | 70 | 15.56 | -0.03 | -0.55 | -0.41 ± 0.03 | yes |
| J0454-2136 | 2974102060336094848 | 74 | 16.55 | -0.39 | -0.57 | -0.23 ± 0.04 | no |
| J0046-3318 | 5006238623525572992 | 75 | 15.21 | 0.44 | -0.14 | -0.29 ± 0.03 | no |
| J2138-1200 | 6844676417977418880 | 81 | 15.46 | 0.40 | -0.36 | -0.50 ± 0.03 | no |
| J1519+2136 | 1214994502274335360 | 83 | 15.27 | 0.45 | -0.08 | -0.24 ± 0.04 | no |
| J0446-0753 | 3187455278023085312 | 84 | 16.12 | 0.04 | -0.46 | -0.37 ± 0.06 | yes |
| J2304-4341 | 6541832020464292096 | 85 | 15.31 | 0.51 | -0.11 | -0.31 ± 0.03 | no |
| J0017-4216 | 4995217801867309056 | 87 | 15.33 | 0.51 | -0.03 | -0.23 ± 0.03 | no |
| J2240+4648 | 1983698716601024512 | 87 | 15.87 | 0.32 | -0.44 | -0.52 ± 0.05 | yes |
| J0510-4528 | 4810556335811436672 | 89 | 16.12 | -0.04 | -0.55 | -0.42 ± 0.03 | yes |
| J0118+1641 | 2591810899675502720 | 91 | 15.3 | 0.54 | -0.15 | -0.36 ± 0.03 | no |
| J0344-1400 | 5113916546012327552 | 94 | 15.37 | 0.26 | -0.39 | -0.44 ± 0.03 | no |
| J1348-7154 | 5839918404476044416 | 102 | 15.3 | 0.51 | -0.01 | -0.21 ± 0.03 | no |
| J0614+7246 | 1113949181819591936 | 102 | 15.41 | 0.51 | -0.39 | -0.58 ± 0.07 | no |
| J1135+1316 | 3917909853636643712 | 102 | 15.61 | 0.34 | -0.36 | -0.44 ± 0.06 | no |
| J2046+0427 | 1735166306548695296 | 104 | 15.64 | 0.46 | -0.39 | -0.55 ± 0.04 | no |
| J1138-4159 | 5379547590230796160 | 106 | 15.6 | 0.29 | -0.36 | -0.42 ± 0.05 | no |
| J2005-6202 | 6442618211502215552 | 107 | 15.43 | 0.25 | -0.49 | -0.53 ± 0.06 | no |
| J0100-3825 | 4989211960118907136 | 107 | 15.22 | 0.51 | -0.11 | -0.31 ± 0.03 | no |
| J1505+1821 | 1212597601284165120 | 108 | 15.58 | 0.20 | -0.41 | -0.42 ± 0.05 | no |
| J0320-2408 | 5074143533943549824 | 109 | 15.54 | 0.37 | -0.19 | -0.30 ± 0.03 | no |
| J0720+4310 | 949875177637303168 | 112 | 15.42 | 0.50 | -0.30 | -0.48 ± 0.05 | no |
| J0327-5227 | 4735979554475417856 | 113 | 15.2 | 0.44 | -0.25 | -0.40 ± 0.03 | no |
| J1205+5235 | 1548986036976879616 | 115 | 15.48 | 0.47 | -0.23 | -0.41 ± 0.04 | no |
| J1502-0413 | 6338861456717077504 | 116 | 15.49 | 0.46 | -0.19 | -0.36 ± 0.08 | no |

## Companions
Five of the stars share their distance and motion with a neighbour. All five pairs were known (El-Badry et al. 2021; Luyten for LP 230-20 and LP 230-21).

| Star | Companion, Gaia DR4 number | Apart (arcsec) | Companion type |
| --- | --- | --- | --- |
| J1901+4300 (LP 230-20) | 2105737051219960960 (LP 230-21) | 15.5 | red dwarf |
| J1519+2136 | 1214994506568260608 (G 167-36) | 6.3 | red dwarf |
| J2138-1200 | 6844676417977425280 | 22.4 | red dwarf |
| J2005-6202 | 6442618211502216832 | 27.1 | white dwarf |
| J1138-4159 | 5379547590232772352 | 19.6 | white dwarf |

Heintz et al. (2022) used the last two pairs to test white dwarf ages. With ordinary hydrogen atmospheres they got 7,030 K and 1.27 solar masses for J2005-6202, and 7,350 K and 1.27 solar masses for J1138-4159. For J2005-6202 that gives a total age of 3.9 billion years, against 8.9 billion for its companion. Two stars born together should agree.

If J2005-6202 is infrared-faint, that fit used the wrong kind of atmosphere. The star may be neither so heavy nor so young. We have not refitted it.

SIMBAD gives the white dwarf type DC to LP 230-21. In DR4 that star has the colour and brightness of a red dwarf (BP - RP of 3.6, absolute G of 12.8). The label probably belongs to J1901+4300, its neighbour. If so, J1901+4300 already has a spectrum without lines.

## Discussion
A very heavy white dwarf is also faint for its colour, but its r - i stays near the ordinary line. The deficit is what sets these stars apart.

## Limitations
- Only J1519+2136 has a useful spectrum. Its red dwarf neighbour is 6.3 arcsec away. Stray light from it would add red light, not remove it. SDSS also lists spectra at the places of J1135+1316 and J1205+5235, but they contain only noise.
- Six stars have all three colours from two surveys. The rest rely on one.
- J1348-7154, J0017-4216, J0454-2136 and J1519+2136 are close to the -0.20 limit and are the weakest cases.
- J2229-7018, J0454-2136 and J2124+0639 are bluer in g - r than most known examples, where the ordinary line is less well tested.
- The Gaia spectra suggested calcium in J0046-3318 (type "DZ:" in SIMBAD). Metals can also change the colours.
- The line and the -0.20 limit were set after a first, simpler test let in heavy warm stars. PROTOCOL.md records the change.
- We give no temperatures or masses, because the models for these stars are still uncertain.
