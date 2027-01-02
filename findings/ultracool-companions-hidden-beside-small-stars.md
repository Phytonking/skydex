---
id: ultracool-companions-hidden-beside-small-stars
name: "29 dim companions hidden beside small stars, 28 of them new, with two triples and a fourth star for HD 18498"
batch_count: 29
short_description: "Gaia DR4 separates 29 very small, dim companions from nearby red dwarfs; 27 get a first distance"
claim: "Gaia DR4 shows 29 faint companions 0.27 to 1.5 arcsec (20 to 119 au) from red dwarfs 32 to 103 pc away. Distance and motion agree in each pair, and shifted positions give no chance pairs. Their absolute G of 14.3 to 16.9 is that of dwarfs near types M7 to L1. The colour of the blended light speaks against a white dwarf at more than 3 sigma for 23 and at 2.5 to 3 sigma for 5; the last is a new inner member of J1629-4304, which makes it a triple. LP 771-73, a known wide companion of HD 18498 AB, is itself a pair, which makes four stars. We found 28 of the 29 in none of the lists we checked; the middle star of J1629-4304 was listed by Shariat et al. (2025). None has a spectrum of its own."
claim_type: new discovery
status: candidate
kind: ultracool-companions
uat:
- Low mass stars
- Brown dwarfs
- Visual binary stars
- Trigonometric parallax
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 196.5181
  dec_deg: 46.0548
identifiers:
- J1306+4603
- Gaia DR4 1554029879069331968
- J1353-0805
- Gaia DR4 3619076886858879872
- J2029+6339
- Gaia DR4 2243783209982686208
- J0815-1706
- Gaia DR4 5720129533206732160
- J0835+6254
- Gaia DR4 1090578581132259712
- J0328+6325
- Gaia DR4 487842215345285760
- J1501+7414
- Gaia DR4 1700545232304707584
- J0256+1622
- Gaia DR4 34953238423968512
- J1158-1312
- Gaia DR4 3573944614599805568
- J1438+0713
- Gaia DR4 1171875268299805312
- J0418+3137
- Gaia DR4 166498947011020160
- J1900+0600
- Gaia DR4 4282562708894909056
- J1545-4118
- Gaia DR4 6007818777839675648
- J2012-1745
- Gaia DR4 6872909235175413376
- J1746-1424
- Gaia DR4 4149188173203840256
- J1932+1054
- Gaia DR4 4314676011925542784
- J1833+7232
- Gaia DR4 2266255131710561408
- J0353+3757
- Gaia DR4 220629622434525056
- J0258-1547
- Gaia DR4 5154141938395550848
- J0432-3522
- Gaia DR4 4867659991890368384
- J1629-4304
- Gaia DR4 5944589059625227904
- J1338+0241
- Gaia DR4 3711795919290356096
- J1354-3332
- Gaia DR4 6170401053977696000
- J0517-4154
- Gaia DR4 4806828789531190656
- J2341-2903
- Gaia DR4 2330763100956360704
- J1319-1037
- Gaia DR4 3623572102710575360
- J0836-0451
- Gaia DR4 3065448455581115008
- J0311-0900
- Gaia DR4 5167372430533801856
- J1629-4304 (inner pair)
- Gaia DR4 5944589059625227776
summary_rows:
- label: Companions
  value: 29 (23 firm, 5 probable, 1 in a triple)
  dim: firm and probable refer to the test against a white dwarf
- label: Distances
  value: 32 to 103 pc
  dim: from the brighter star of each pair, Gaia DR4
- label: Separations
  value: 20 to 119 au
  dim: as seen on the sky
- label: Chance pairs expected
  value: 0
  dim: none in three runs with shifted positions, against 178 real pairs
reproduce:
  files:
  - path: findings/code/ultracool-companions-hidden-beside-small-stars/pairs.csv
    label: All listed pairs with measured values
  - path: findings/code/ultracool-companions-hidden-beside-small-stars/chart.csv
    label: The numbers in the chart
  - path: findings/code/ultracool-companions-hidden-beside-small-stars/PROTOCOL.md
    label: Rules, written before the query, with later changes
  - path: findings/code/ultracool-companions-hidden-beside-small-stars/get_faint.py
    label: Gets the faint DR4 sources
  - path: findings/code/ultracool-companions-hidden-beside-small-stars/get_bright.py
    label: Gets the brighter stars
  - path: findings/code/ultracool-companions-hidden-beside-small-stars/match_pairs.py
    label: Matches the pairs and runs the control
  - path: findings/code/ultracool-companions-hidden-beside-small-stars/known_lists.py
    label: Removes known pairs
  - path: findings/code/ultracool-companions-hidden-beside-small-stars/white_dwarf_test.py
    label: Tests for white dwarf companions by colour
  - path: findings/code/ultracool-companions-hidden-beside-small-stars/pseudocolour.py
    label: Gets the DR4 pseudocolours
  - path: findings/code/ultracool-companions-hidden-beside-small-stars/final_list.py
    label: Makes the final list and chart data
  - path: findings/code/ultracool-companions-hidden-beside-small-stars/wider_members.py
    label: Looks for wider members
  - path: findings/code/ultracool-companions-hidden-beside-small-stars/position_check.py
    label: Matches DR4 stars to DR3 by position and to the earlier lists
  - path: findings/code/ultracool-companions-hidden-beside-small-stars/known_check.py
    label: Checks lists of known objects
  repo: null
  data_inputs: "Gaia DR4 and DR3 (Gaia@AIP); El-Badry et al. 2021; UltracoolSheet; SIMBAD; WDS and other lists (VizieR)"
credit:
  observed_by: "ESA Gaia / DPAC"
  measured_by: "Gaia DPAC (distances, motions, colours); UltracoolSheet (types against brightness)"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis. The use of the DR4 pseudocolour to spot white dwarfs beside brighter stars follows the Skydex page gaia-dr4-white-dwarfs-beside-brighter-stars"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC"
known_check:
  date: '2027-01-02'
  sources:
  - "El-Badry et al. 2021 pairs, by Gaia number"
  - "Triples and quadruples of Shariat et al. 2025 (added after publication), by Gaia number, and by position for stars whose number changed between DR3 and DR4"
  - "SIMBAD, within 45 arcsec, and WDS, within 15 arcsec"
  - "UltracoolSheet, the Gaia ultracool companion catalogue and about 20 lists of nearby and cool stars, by position"
  - "C. Roske's DR4 companion list and the DR4 ultracool list of J. Gagné, by position"
  - "GitHub code search and all Skydex files, by Gaia number"
  - "Web search for four of the brighter stars by name"
  - "Not checked: ADS full text, and high-resolution imaging surveys that are not in WDS"
  result: "No list we checked names 28 of the companions. The middle star of J1629-4304 is in a quadruple of Shariat et al. 2025, under its DR3 number 5944589059624645504. Three other pairs from the search were known and were removed. HD 18498 AB with LP 771-73 is a known wide system (WDS 02580-1550)."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/ultracool-companions-hidden-beside-small-stars/chart.csv", "x": "abs_G_bright", "y": ["bp_rp"], "by": "group"}
    mode: "scatter"
    x_label: "Absolute G of the brighter star (fainter to the right)"
    y_label: "BP - RP colour (redder is higher)"
    series:
      - label: "Single red dwarfs"
        style: points
        points:
          [[11.53, 2.96], [11.95, 2.91], [13.83, 3.82], [11.56, 2.93], [14.49, 4.4], [13.17, 3.61], [13.53, 3.87], [12.08, 3.2],
           [12.34, 3.21], [12.43, 2.92], [14.6, 4.26], [12.23, 3.09], [13.76, 3.97], [12.89, 3.5], [13.59, 3.6], [12.04, 2.98],
           [13.58, 3.76], [12.58, 3.35], [11.58, 2.69], [11.76, 2.96], [12.46, 3.25], [12.71, 3.3], [12.16, 3.05], [12.09, 3.5],
           [13.85, 4.01], [11.94, 2.91], [11.64, 3], [13.35, 3.64], [12.82, 3.35], [12.16, 3.19], [12.71, 3.33], [14.43, 3.75],
           [12.87, 3.17], [12.85, 3.49], [11.68, 2.88], [12.35, 3.21], [12.49, 3.09], [13.2, 3.6], [13.85, 4.19], [11.78, 3.19],
           [11.59, 2.91], [12.45, 3.32], [13.52, 3.82], [13.87, 3.96], [14.84, 4.75], [12.18, 3.15], [11.61, 3], [14.89, 4.78],
           [13.69, 3.73], [12.71, 3.43], [12.48, 3.31], [13.23, 3.63], [14.01, 4.62], [12.2, 3.17], [11.88, 2.68], [15.05, 4.24],
           [11.54, 2.91], [15.29, 4.86], [11.76, 2.85], [13.75, 3.73], [14.71, 4.64], [11.56, 2.9], [12.74, 3.34], [12.62, 3.42],
           [13.3, 3.72], [12.47, 3.32], [11.79, 3.01], [15.09, 4.84], [12.11, 3.15], [13, 3.45], [11.51, 2.9], [12.95, 3.44],
           [12.43, 2.98], [12.42, 3.25], [12.03, 3.13], [11.57, 2.99], [14.43, 4.09], [13.06, 3.48], [15.69, 5.26], [12.14, 3.24],
           [13.29, 3.52], [13.85, 4.16], [11.66, 3.06], [12.93, 3.51], [11.53, 2.88], [14.19, 4.85], [13.07, 3.55], [14.76, 4.46],
           [12.44, 3.4], [14.68, 5.13], [13.09, 3.74], [13.99, 3], [13.48, 3.47], [11.59, 2.97], [14.29, 4.3], [13.56, 3.91],
           [11.85, 2.99], [12, 3.13], [13.66, 4], [12.31, 3.12], [14.04, 4.21], [12.76, 3.46], [12.2, 3.18], [11.5, 2.91],
           [11.86, 2.94], [13.21, 4.24], [11.61, 2.75], [13.85, 4.33], [16.08, 5.14], [11.66, 3.04], [14.69, 4.47], [11.77, 2.85],
           [12.71, 3.48], [11.63, 3.11], [14.73, 4.59], [12.2, 3.06], [11.85, 3.11], [11.53, 2.87], [12.09, 3.26], [13.94, 4.06],
           [13.38, 3.64], [12.83, 3.4], [11.53, 2.86], [13.04, 3.53], [12.86, 3.53], [13.7, 4.2], [13.18, 3.79], [12.04, 3.06],
           [13.32, 4.11], [11.91, 3], [14.17, 4.33], [12.88, 3.41], [13.06, 3.43], [11.98, 2.96], [12.76, 3.21], [14.29, 4.22],
           [13.04, 3.47], [14.43, 4.58], [12.61, 3.32], [14.55, 3.88], [14.67, 4.6], [13.37, 3.88], [12.54, 3.31], [13.95, 4.43],
           [14.33, 4.49], [12.29, 3.32], [12.59, 3.13], [13.38, 3.94], [12.9, 3.49], [12.41, 3.27], [14.8, 3.92], [12.07, 3.06],
           [12.05, 3.17], [14.35, 4.28], [14.05, 4.81], [12.53, 3.26], [12.3, 3.24], [12.96, 3.63], [12.9, 3.29], [12.55, 3.48],
           [12.49, 3.25], [13.99, 4.24], [12.43, 3.37], [14.87, 5.36], [13.11, 3.48], [12.19, 2.92], [12.38, 3.14], [11.87, 3.07],
           [11.85, 3.03], [11.74, 3.11], [11.7, 3.08], [11.86, 3.03], [13.15, 3.54], [11.52, 3.03], [13.06, 3.54], [13.31, 3.68],
           [16.47, 3.99], [15.65, 5.38], [13.59, 3.54], [14, 4.41], [11.68, 3.07], [13.69, 3.83], [11.55, 2.88], [13.61, 3.91],
           [12.26, 3.15], [11.82, 3.03], [13.5, 3.63], [11.61, 2.94], [11.87, 2.85], [13.92, 4.15], [14.31, 5.08], [15.13, 4.16],
           [12.63, 3.21], [12.72, 3.27], [12.02, 3.13], [11.63, 2.92], [14.58, 5.26], [12.62, 3.37], [12.94, 3.52], [12.38, 3.02],
           [13.19, 3.51], [13.26, 3.42], [14.87, 5.05], [11.9, 2.97], [14.28, 4.27], [14.91, 4.14], [14.4, 4.61], [13.43, 3.63],
           [12.63, 3.27], [11.82, 2.92], [13.38, 4.41], [12.08, 3.22], [12.93, 3.48], [13.01, 3.53], [13.37, 3.87], [14.12, 3.89],
           [12.5, 3.44], [12.5, 3.39], [14.31, 4.44], [12.43, 3.21], [12.8, 3.43], [13.67, 3.78], [13.95, 4.23], [13.9, 4.59],
           [11.99, 3.09], [14.81, 4.88], [12.52, 3.33], [11.86, 2.98], [14.18, 4.4], [13.1, 3.63], [12.68, 3.38], [13.28, 3.58],
           [12.02, 2.82], [13.26, 3.56], [12.01, 3.19], [14.09, 4.26], [13.11, 3.53], [14.48, 4.41], [13.86, 3.85], [11.66, 2.97],
           [14.02, 4.14], [13.47, 3.44], [12.21, 2.33], [11.59, 3.11], [12.1, 3.21], [13.11, 3.6], [12.33, 3.21], [14.95, 5.01],
           [12.48, 3.1], [13.58, 3.8], [12.37, 3.19], [12.26, 3.23], [13.05, 3.37], [14.34, 4.27], [12.69, 3.08], [12.15, 3.43],
           [12.37, 3.17], [13.53, 3.86], [11.88, 3.19], [12.28, 3.19], [14.21, 5.2], [13.92, 4.1], [13.52, 3.93], [12.35, 3.24],
           [13.21, 3.65], [11.83, 3.05], [13.19, 3.66], [16.48, 4.41], [12.13, 3.15], [13.28, 3.65], [14.89, 4.71], [12.34, 3.24],
           [14.45, 4.5], [11.91, 2.83], [13.77, 4.08], [12.12, 3.1], [12.25, 3.13], [13.51, 3.69], [11.56, 3.12], [14.75, 4.29],
           [13.3, 3.71], [14.55, 3.88], [13.66, 3.99], [12.64, 3.22], [12.41, 3.32], [12.46, 3.04], [12.07, 3.05], [12.89, 3.29],
           [11.96, 3.28], [13.26, 3.58], [12.17, 3.22], [11.97, 3.01], [11.79, 2.91], [12.19, 2.89], [14.47, 4.42], [14.48, 4.24],
           [13.58, 3.62], [12.31, 3.25], [12.42, 3.09], [12.59, 3.84], [13.17, 3.62], [12.67, 3.36], [12.29, 3.28], [11.56, 2.83],
           [12.93, 3.61], [13.36, 3.69], [13.59, 3.78], [11.61, 2.93], [12.3, 3.02], [13.94, 4.15], [13.52, 3.8], [11.64, 2.94],
           [12.58, 3.64], [12.24, 3.33], [11.96, 3.1], [12.25, 3.22], [13.28, 3.89], [12.83, 3.36], [11.97, 3.01], [13.11, 3.59],
           [11.56, 3.06], [11.96, 3.12], [14.04, 4.32], [11.94, 3.02], [11.98, 3.18], [13.86, 4.07], [15.8, 4.75], [11.96, 2.96],
           [11.52, 2.8], [11.99, 3.04], [11.86, 3.28], [11.94, 2.93], [11.88, 2.73], [13.71, 3.94], [12, 3.13], [15.1, 3.78],
           [12.27, 3.16], [11.68, 2.94], [13.56, 3.72], [11.67, 2.88], [11.76, 3.01], [13.11, 3.61], [12.95, 3.44], [14.05, 4.08],
           [12.93, 3.53], [11.68, 3.29], [11.91, 3.11], [12.45, 3.36], [13.96, 4.13], [11.94, 2.95]]
      - label: "These pairs, as measured"
        style: points
        points:
          [[15.03, 5.14], [14.54, 4.47], [12.99, 3.64], [14.41, 5.41], [14.56, 4.38], [14.18, 4.27], [13.37, 3.85], [14.31, 4.31],
           [12.94, 3.46], [13.39, 3.91], [14.32, 4.51], [14.29, 4.49], [14.54, 4.46], [13.9, 4.14], [14.24, 4.56], [12.49, 3.32],
           [14.24, 5.24], [12.88, 3.65], [13.41, 3.79], [12.08, 3.24], [13.44, 3.89], [13.44, 3.84], [12.93, 3.69], [15.33, 4.81],
           [15.61, 4.36], [15.85, 4.23], [14.48, 4.18], [12.07, 3.18]]
      - label: "The same pairs if the companion were a white dwarf"
        style: points
        points:
          [[15.03, 3.14], [14.54, 3.39], [12.99, 3.27], [14.41, 3.32], [14.56, 3.19], [14.18, 3.19], [13.37, 3.18], [14.31, 3.04],
           [12.94, 3.15], [13.39, 3.17], [14.32, 2.97], [14.29, 2.97], [14.54, 2.8], [13.9, 2.97], [14.24, 2.82], [12.49, 2.95],
           [14.24, 2.58], [12.88, 2.89], [13.41, 2.73], [12.08, 2.81], [13.44, 2.63], [13.44, 2.59], [12.93, 2.66], [15.33, 3.34],
           [15.61, 2.74], [15.85, 2.57], [14.48, 3.41], [12.07, 2.85]]
---

## Plain-language summary
Many small stars have even smaller partners. When the two sit close together, the glare hides the partner. Earlier Gaia releases saw most of these dim dots but could not tell how far away they were. The fourth release can. We found 29 that belong to a nearby small star. They are close to the border between stars and brown dwarfs.

## Methods
We took DR4 sources within 100 pc that have a good parallax but no colour of their own. We looked for a brighter star within 5 arcsec with the same parallax and a motion close enough for a bound pair. This gave 178 pairs. When we shifted the faint sources by 30 or 60 arcsec, it gave none.

We removed pairs that we found in published lists or on Skydex.

A faint companion can also be a cold white dwarf. Gaia's BP and RP light of the brighter star takes in both objects. We worked out how blue that light would be with a white dwarf there. We kept pairs that are clearly redder (chart). We also left out one pair whose DR4 pseudocolour, a second colour from the position data, is as blue as a white dwarf's.

## Results
The type comes from brightness alone, and dwarfs of one type differ by about half a magnitude, so it is good to one or two subtypes.

| Name | Companion, Gaia DR4 | Group | Distance (pc) | Apart (arcsec) | Apart (au) | Absolute G, bright / dim | Type near |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J1306+4603 | 1554029879069331968 | firm | 73 | 0.46 | 34 | 15.0 / 16.7 | L1 |
| J1353-0805 | 3619076886858879872 | firm | 32 | 0.68 | 21 | 14.5 / 16.2 | L0 |
| J2029+6339 | 2243783209982686208 | firm | 73 | 0.82 | 60 | 13.0 / 15.9 | M9 |
| J0815-1706 | 5720129533206732160 | firm | 96 | 0.59 | 57 | 14.4 / 15.9 | M9 |
| J0835+6254 | 1090578581132259712 | firm | 92 | 1.02 | 93 | 14.6 / 15.7 | M9 |
| J0328+6325 | 487842215345285760 | firm | 76 | 0.59 | 45 | 14.2 / 15.5 | M9 |
| J1501+7414 | 1700545232304707584 | firm | 88 | 0.71 | 62 | 13.4 / 15.4 | M8 |
| J0256+1622 | 34953238423968512 | firm | 82 | 0.62 | 50 | 14.3 / 15.4 | M8 |
| J1158-1312 | 3573944614599805568 | firm | 69 | 1.1 | 76 | 12.9 / 15.4 | M8 |
| J1438+0713 | 1171875268299805312 | firm | 76 | 0.51 | 38 | 13.4 / 15.4 | M8 |
| J0418+3137 | 166498947011020160 | firm | 89 | 0.51 | 45 | 14.3 / 15.3 | M8 |
| J1900+0600 | 4282562708894909056 | firm | 45 | 0.56 | 25 | 14.3 / 15.3 | M8 |
| J1545-4118 | 6007818777839675648 | firm | 81 | 0.69 | 56 | 14.5 / 15.2 | M8 |
| J2012-1745 | 6872909235175413376 | firm | 67 | 0.72 | 48 | 13.9 / 15.1 | M8 |
| J1746-1424 | 4149188173203840256 | firm | 65 | 0.69 | 45 | 14.2 / 15.1 | M8 |
| J1932+1054 | 4314676011925542784 | firm | 54 | 0.72 | 39 | 12.5 / 14.9 | M8 |
| J1833+7232 | 2266255131710561408 | firm | 95 | 0.54 | 52 | 14.2 / 14.8 | M7 |
| J0353+3757 | 220629622434525056 | firm | 80 | 0.55 | 43 | 12.9 / 14.7 | M7 |
| J0258-1547 | 5154141938395550848 | firm | 76 | 0.49 | 37 | 13.4 / 14.6 | M7 |
| J0432-3522 | 4867659991890368384 | firm | 103 | 0.51 | 53 | 12.1 / 14.5 | M7 |
| J1629-4304 | 5944589059625227904 | firm | 79 | 1.5 | 119 | 13.4 / 14.5 | M7 |
| J1338+0241 | 3711795919290356096 | firm | 67 | 0.45 | 30 | 13.4 / 14.4 | M7 |
| J1354-3332 | 6170401053977696000 | firm | 79 | 0.56 | 44 | 12.9 / 14.3 | M7 |
| J0517-4154 | 4806828789531190656 | probable | 37 | 0.68 | 25 | 15.3 / 16.9 | L1 |
| J2341-2903 | 2330763100956360704 | probable | 66 | 0.39 | 26 | 15.6 / 16.7 | L1 |
| J1319-1037 | 3623572102710575360 | probable | 63 | 0.32 | 20 | 15.8 / 16.6 | L1 |
| J0836-0451 | 3065448455581115008 | probable | 84 | 0.27 | 23 | 14.5 / 16.1 | L0 |
| J0311-0900 | 5167372430533801856 | probable | 83 | 0.76 | 63 | 12.1 / 14.7 | M7 |
| J1629-4304 | 5944589059625227776 | triple | 82 | 0.27 | 23 | 14.4 / 15.8 | M9 |

Names use the position of the faint star in the year 2000. DR3 gave a parallax for only two of the 29 (J0835+6254 and the middle star of J1629-4304).

Three systems have more members:

- **J1629-4304** is a triple at 79 pc. Shariat et al. (2025) list the two brighter stars, with two far more distant stars, as a possible quadruple; the faintest star is new here. Two dwarfs near M7 and M9 lie 0.27 arcsec (21 au) apart, 1.5 arcsec (119 au) from one near M6.
- **HD 18498.** The F5 star HD 18498 is a known close pair, with LP 771-73 as a known third star 144 arcsec away. J0258-1547 is LP 771-73, and DR4 splits it in two. An F star's age can be estimated, so this could give an age for two very small stars.
- **J2012-1745** has a known wide companion, the red dwarf Gaia DR4 6872909230878231296, 12.5 arcsec (830 au) away.

J1306+4603 is beside an M9 dwarf (2MASS J13060446+4603185). Both stars of that pair are close to the star and brown dwarf border.

## Corrections
- 2027-01-02: The middle star of J1629-4304 is not new, and DR3 did give it a parallax. Its Gaia number changed in DR4, so our check by number missed it. We have now compared all 29 with DR3 by position; the other 28 stand.

## Limitations
- Gaia marks the astrometry of one or both stars as unreliable in 11 of the 29 pairs (column in `pairs.csv`). Their distances need extra care. 19 of the 29 pairs are linked by number in Gaia's own table `nss_multiplicity`, without a type. Both notes were added on 2027-01-02.
- None of the companions has a spectrum of its own.
- The colour test assumes that single red dwarfs of the same brightness are a fair guide. BP is uncertain for the faintest stars, such as J1306+4603 and J0815-1706.
- The test cannot be made for the faintest member of J1629-4304, because its near neighbour has no colour either.
- Glare can disturb Gaia's positions. The parallax of LP 771-73 differs from that of HD 18498 by 3.5 times the error, and DR4 gives no fit quality (RUWE) for some of the brighter stars.
- The list is not complete. Our query needs a parallax ten times its error, and pairs with a bright primary often failed the colour test.
