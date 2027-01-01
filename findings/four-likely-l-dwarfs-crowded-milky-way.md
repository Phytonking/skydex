---
id: four-likely-l-dwarfs-crowded-milky-way
name: "Four likely L dwarfs 29 to 79 parsecs away, three of them against crowded Milky Way fields"
batch_count: 4
short_description: "Gaia DR4 gives first distances to four very cool dwarfs; one crossed 7 arcsec of sky since 1999"
claim: "Gaia DR4 gives a first parallax to four faint red objects that fit L dwarfs: J1751-1559 (28.7 pc), J0613+0144 (31.5 pc), J1912-0142 (42.9 pc) and J2008-4524 (79 pc). Their infrared brightness at those distances suggests types near L4, L2.5, L2 and L0, each good to about one type. An independent survey shows each one moving as Gaia says. None is in SIMBAD, in the UltracoolSheet or in the other lists of ultracool dwarfs that we checked. None has a spectrum yet."
claim_type: new discovery
status: candidate
kind: brown-dwarf-candidates
uat:
- L dwarfs
- Brown dwarfs
- Solar neighborhood
- Proper motions
- Trigonometric parallax
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
images:
  cutout: findings/assets/four-likely-l-dwarfs-crowded-milky-way/j1912.webp
  fov_arcsec: 30
  survey: auto
coords:
  ra_deg: 288.2332
  dec_deg: -1.7109
identifiers:
- J1751-1559
- Gaia DR4 4147977542165727488
- J0613+0144
- Gaia DR4 3122964286784239232
- J1912-0142
- Gaia DR4 4261497479196695424
- J2008-4524
- Gaia DR4 6673363199175999360
summary_rows:
- label: Nearest
  value: J1751-1559, 28.7 ± 0.7 pc
  dim: 94 light-years; type near L4 from its brightness
- label: Fastest
  value: J1912-0142, 0.43 arcsec a year
  dim: 42.9 pc; 88 km/s across the sky
- label: Types
  value: about L0 to L4
  dim: estimated from infrared brightness, not from a spectrum
- label: Independent motion
  value: all four
  dim: CatWISE, NSC, or 2MASS with VHS
reproduce:
  files:
  - path: findings/code/four-likely-l-dwarfs-crowded-milky-way/colours.csv
    label: The numbers in the chart
  - path: findings/code/four-likely-l-dwarfs-crowded-milky-way/dwarfs.csv
    label: The four dwarfs and two others, with measured values
  - path: findings/code/four-likely-l-dwarfs-crowded-milky-way/types.py
    label: Estimates the types
  - path: findings/code/four-likely-l-dwarfs-crowded-milky-way/surveys.py
    label: Looks for each one in older surveys
  - path: findings/code/four-likely-l-dwarfs-crowded-milky-way/known_check.py
    label: Checks lists of known objects
  - path: findings/code/four-likely-l-dwarfs-crowded-milky-way/picture.py
    label: Draws the picture
  repo: null
  data_inputs: "Gaia DR4 and DR3 (Gaia@AIP); 2MASS, AllWISE, CatWISE2020, Pan-STARRS1 and VHS (VizieR); NOIRLab Source Catalog DR2; UltracoolSheet; 2MASS and Pan-STARRS images (CDS)"
credit:
  observed_by: "ESA Gaia / DPAC; 2MASS; WISE; Pan-STARRS1; VISTA Hemisphere Survey; DECam"
  measured_by: "Gaia DPAC (distances, motions); CatWISE and NSC teams (independent motions); UltracoolSheet authors (comparison dwarfs)"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC and the surveys"
known_check:
  date: '2027-01-01'
  sources:
  - "SIMBAD, within 45 arcsec of the place in the year 2000"
  - "UltracoolSheet; Baig et al. 2024; Sarro et al. 2023; Reylé 2018; Best et al. 2018; Schneider et al. 2016; Kirkpatrick et al. 2014 and 2016; Luhman 2014; Ahmed & Warren 2019; Smith et al. 2018"
  - "The 216 Gaia DR4 ultracool candidates of J. Gagné (Zenodo 24783628)"
  - "Cold neighbours (Zenodo 25392554), all files"
  - "E. Roske's public list (version of today), GitHub code search and all Skydex files"
  - "Not checked: ADS full text. We did not test every list with a known dwarf, so an absence there proves less"
  result: "No source describes any of the four. The raw Gaia downloads inside Cold neighbours hold J0613+0144 and J1912-0142 as rows, but its results do not mention them."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/four-likely-l-dwarfs-crowded-milky-way/colours.csv", "x": "j_minus_k", "y": ["abs_j"], "by": "group"}
    mode: "scatter"
    x_label: "J - K colour"
    y_label: "Absolute J magnitude (fainter is lower)"
    invert_y: true
    series:
      - label: "Known M7 to M9"
        style: points
        points:
          [[1.19, 10.46], [1.24, 11.01], [1, 11.06], [1.22, 11.41], [0.98, 10.53], [1.39, 11.48], [1.03, 10.47], [1.17, 11.13],
           [0.82, 10.96], [1.13, 10.84], [1.03, 10.42], [1.1, 10.8], [1.24, 11.22], [1.07, 10.59], [1.2, 10.88], [1.19, 10.61],
           [1.14, 11.24], [1.21, 10.16], [1.03, 10.4], [1.14, 10.94], [1.14, 10.64], [0.41, 10.43], [1.08, 10.62], [1.13, 10.58],
           [1.16, 11.71], [1.15, 10.03], [1.19, 10.43], [1.1, 9.85], [1.51, 12.09], [1.07, 10.61], [1.03, 9.85], [1.16, 10.65],
           [1.14, 11.36], [0.93, 9.88], [1.12, 10.43], [1.1, 11.18], [1.11, 10.93], [1.38, 11.5], [0.97, 11.5], [1.25, 11.05],
           [1.1, 10.73], [1.06, 11.24], [1.23, 11.34], [1.12, 11.49], [1.3, 11.68], [1.22, 11.63], [1.09, 9.53], [1.06, 11.38],
           [1.22, 11.45], [0.98, 11.56], [1.14, 11.22], [1.02, 10.88], [1.14, 11.63], [0.88, 10.68], [1.14, 10.5], [1.13, 9.94],
           [1.1, 10.59], [1.04, 11.34], [1.19, 10.13], [0.82, 10.37], [1.12, 10.46], [0.96, 10.71], [1.18, 10.66], [1.11, 9.79],
           [1.16, 11.38], [1.06, 10.88], [1.06, 10.29], [1, 10.33], [1.2, 10.93], [1.2, 10.93]]
      - label: "Known L0 to L2"
        style: points
        points:
          [[1.44, 11.95], [1.33, 12.24], [1.61, 11.98], [1.29, 11.98], [1.45, 12.22], [1.07, 11.82], [1.36, 11.96], [1.27, 12.1],
           [1.47, 12.24], [1.36, 11.58], [1.18, 12.41], [1.61, 12.92], [1.2, 12.41], [1.89, 12.57], [1.45, 12.61], [1.34, 12.16],
           [1.06, 10.85], [1.18, 11.58], [1.57, 12], [1.49, 12.43], [1.35, 12.09], [1.19, 11.69], [1.24, 12.01], [1.22, 11.65],
           [1.16, 11.65], [1.03, 11.51], [1.29, 12.01], [1.08, 11.37], [1.44, 11.94], [1.41, 11.95], [1.04, 11.22], [1.31, 11],
           [1.63, 12.15], [1.31, 11.92], [1.09, 11.92], [1.46, 11.92], [0.91, 11.64], [1.24, 10.98], [1.65, 12.73], [1.13, 11.83],
           [1.31, 11.99], [1.48, 12.18], [1.11, 11.83], [1.42, 11.31], [1.51, 12.09], [1.18, 11.71], [1.15, 11.33], [1.68, 12.93],
           [1.32, 11.89], [0.85, 11.56], [1.49, 12.56], [1.51, 11.42], [1.25, 11.89], [1.26, 11.1], [1.36, 11.88], [1.69, 12.38],
           [1.18, 12.23], [1.12, 11.62], [1.33, 10.71], [1.18, 12.21], [1.36, 11.99], [1.19, 11.59], [1.23, 11.73], [1.23, 11.87],
           [1.57, 12.02], [1.31, 11.96], [1.32, 11.84], [1.26, 11.67], [1.78, 12.72], [1.53, 12.38]]
      - label: "Known L3 to L6"
        style: points
        points:
          [[1.53, 12.5], [1.4, 13.01], [1.51, 13.83], [2.18, 13.94], [1.88, 14.05], [1.85, 13.1], [1.75, 13.88], [1.56, 13.49],
           [1.76, 13.17], [1.58, 12.85], [1.66, 13], [2.21, 13.28], [2.01, 13.85], [1.65, 12.8], [1.57, 13.15], [1.65, 12.83],
           [2.04, 13.28], [1.96, 13.55], [1.62, 12.74], [2.52, 14.24], [1.65, 13.17], [1.66, 13.47], [1.34, 12.92], [1.52, 12.27],
           [1.62, 12.8], [1.86, 13.91], [2.01, 12.93], [1.81, 12.65], [1.77, 13.16], [1.45, 13.47], [2.02, 14.45], [1.63, 12.68],
           [1.35, 12.79], [1.85, 13.21], [1.92, 13.67], [1.25, 12.35], [1.89, 13.65], [1.42, 13.05], [1.58, 12.56], [1.68, 12.74],
           [1.39, 13.82], [1.65, 12.59], [1.53, 13.11], [1.73, 13.88], [2, 12.84], [1.77, 13.25], [2.01, 13.04], [1.5, 12.92],
           [1.79, 13.1], [1.56, 13.12], [1.94, 11.17], [1.2, 13.38], [1.54, 13.32], [1.45, 12.98], [1.44, 12.28], [1.62, 13.02],
           [1.67, 13.54], [1.51, 11.86], [1.61, 14.15], [1.71, 12.69], [1.03, 12.33], [1.99, 13.47], [1.29, 13.53], [2.02, 13.38],
           [1.72, 13.08], [1.35, 12.16], [1.94, 13.38], [1.85, 13.73], [1.93, 13.6], [2.37, 14.18]]
      - label: "This page"
        style: points
        points:
          [[1.58, 12.74], [1.19, 13.04], [1.64, 12.83], [1.49, 12.37], [1.08, 11.29], [1.16, 11.56]]
---

## Plain-language summary
L dwarfs are dim, dark-red objects between the smallest stars and planets. Many near us are still unlisted, above all where the Milky Way crowds the sky with other stars. The newest Gaia data show four that we could find in no list. The nearest is 94 light-years away. One moves so fast that it has visibly shifted in old pictures.

## Introduction
The count of brown dwarfs near the Sun tells us how often such small bodies form. Searches by colour often skip the band of the Milky Way, where there are too many red background stars. A parallax does not have that problem.

## Methods
We took them from two searches of Gaia DR4 for stars with a parallax there but none in DR3: one within 40 pc, and one for motions above 250 mas a year. We kept sources with a parallax error below 1 mas that are much too faint and red for an M dwarf.

A false parallax is the main danger at this faintness. So each one also had to show the same motion in a survey that does not use Gaia's parallax. For J1912-0142 we used positions: 2MASS saw it in 1999 and VHS saw it years later, each within 0.5 arcsec of where the motion puts it.

To estimate a type, we took the 25 dwarfs in the UltracoolSheet with the nearest absolute J, H and K magnitudes. Their median is the estimate. On dwarfs of known type this is right to about one type.

## Results
| Name | Gaia DR4 number | Distance (pc) | Parallax (mas) | G | J | J - K | Motion east, north (mas/yr) | Motion in the other survey | Type estimate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| J1751-1559 | 4147977542165727488 | 28.7 | 34.88 ± 0.85 | 20.45 | 15.33 | 1.19 | 239, 25 | 271, 59 (CatWISE) | L4 (L3 to L5) |
| J0613+0144 | 3122964286784239232 | 31.5 | 31.71 ± 0.54 | 20.30 | 15.23 | 1.58 | 172, -120 | 186, -115 (CatWISE) | L2.5 (L2 to L4) |
| J1912-0142 | 4261497479196695424 | 42.9 | 23.29 ± 0.74 | 20.43 | 15.53 | 1.49 | -150, -406 | 2MASS and VHS places | L2 |
| J2008-4524 | 6673363199175999360 | 79.1 | 12.64 ± 0.75 | 20.69 | 16.05 | 1.16 | 226, -116 | 221, -114 (NSC) | L0 (M9 to L0) |

![J1912-0142 in 1999 (blue) and where it was in 2017 (pink). The field is 30 arcsec wide.](findings/assets/four-likely-l-dwarfs-crowded-milky-way/j1912.webp)

In 1999 J1912-0142 stood alone. By 2017 it was among several background stars, which may be why it was missed.

## Discussion
L dwarfs can be very small stars or brown dwarfs. Brightness alone cannot tell which. A near-infrared spectrum would settle the types and could show whether any is young. J0613+0144 and J1912-0142 are bright enough in K (13.7 and 14.0) for a 3-metre telescope.

Two more came out of the same search. J1856-0552 (Gaia DR4 4254074298206166400, 28.7 pc) is an L2 or L3 by the same test, but its number is already on J. Gagné's list. J1518-5336 (5887283338258173056, 64 pc) is probably a late M dwarf.

## Limitations
- The types come from brightness and could be wrong if a dwarf is double.
- J1751-1559 has only 17 visibility periods, and CatWISE differs from Gaia by 47 mas a year. A background star 2 arcsec away can pull the infrared position.
- J2008-4524 could be a late M dwarf.
- We found these in searches with motion limits, so the four say nothing about how many L dwarfs are missing.
