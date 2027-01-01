---
id: 23-nearby-red-dwarf-systems-first-distances
name: "23 red dwarf systems within about 40 parsecs that are missing from the lists of nearby stars, 19 of them close doubles"
batch_count: 23
short_description: "Gaia DR4 gives a first distance to 23 near systems; one fast star had slipped in front of another"
claim: "We list 23 red dwarf systems (42 stars), 27 to 40 pc away, that have a parallax in Gaia DR4 but none in DR3. None is in SIMBAD, in the Gaia Catalogue of Nearby Stars or in the other lists of near stars with measured distances that we checked. Nineteen are close doubles, 0.17 to 0.54 arcsec or 5 to 21 au apart, which older Gaia data could not handle. Infrared surveys support them: 21 have a CatWISE motion that fits Gaia's, and all 23 are in 2MASS within 2 arcsec of where the motion puts them around 2000. The fastest, J0652+2231 at 33 pc, moves 0.93 arcsec a year and was 1.2 arcsec from a brighter background star in Gaia's reference year."
claim_type: new discovery
status: candidate
kind: nearby-stars
uat:
- Solar neighborhood
- M dwarf stars
- Visual binary stars
- Proper motions
- Trigonometric parallax
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
images:
  cutout: findings/assets/23-nearby-red-dwarf-systems-first-distances/j0652.webp
  fov_arcsec: 50
  survey: auto
coords:
  ra_deg: 103.1416
  dec_deg: 22.5127
identifiers:
- J0837-0646
- Gaia DR4 5755065518747229440
- Gaia DR4 5755065518748335744
- J1007-2014
- Gaia DR4 5667669668783041664
- Gaia DR4 5667669668782133760
- J0429-2930
- Gaia DR4 4890941360337589120
- J1027-7005
- Gaia DR4 5232151910442525568
- Gaia DR4 5232151910435092736
- J2029+0549
- Gaia DR4 4246502064695477888
- Gaia DR4 4246502064693391872
- J2208+6357
- Gaia DR4 2206132289723231744
- Gaia DR4 2206132182342082944
- J1620-3117
- Gaia DR4 6037313761386084608
- Gaia DR4 6037313761386084736
- J0652+2231
- Gaia DR4 3378723232712833280
- J0607-0326
- Gaia DR4 3021745239196345856
- Gaia DR4 3021745239200306176
- J1034-2837
- Gaia DR4 5467559823839327360
- Gaia DR4 5467559823837809920
- J1802-0027
- Gaia DR4 4275329056255474688
- Gaia DR4 4275328957480636288
- J2341-0709
- Gaia DR4 2439605474976924032
- J2106+0637
- Gaia DR4 1736763282765239040
- Gaia DR4 1736763282765238912
- J0805-1450
- Gaia DR4 5724567196497239168
- Gaia DR4 5724567196502241408
- J0018+0622
- Gaia DR4 2747608471811555968
- J1741-1511
- Gaia DR4 4149029568693276416
- Gaia DR4 4149029568684351872
- J2037+2550
- Gaia DR4 1855809193422622976
- Gaia DR4 1855809193411020672
- J1110-4836
- Gaia DR4 5350251004133446656
- Gaia DR4 5350251004125876480
- J1307+1113
- Gaia DR4 3736186282650385024
- Gaia DR4 3736186282649543296
- J1558-3748
- Gaia DR4 6010196059430333952
- Gaia DR4 6010196059417087744
- J1218+7412
- Gaia DR4 1690807579372225408
- Gaia DR4 1690807579373074560
- J2205-0549
- Gaia DR4 2620922535897870720
- Gaia DR4 2620922535898293376
- J0900-2354
- Gaia DR4 5654329947041197568
- Gaia DR4 5654329947041197696
summary_rows:
- label: Systems
  value: 23, with 42 stars
  dim: 19 are close doubles; four are not split
- label: Distances
  value: 27 to 40 pc (88 to 132 light-years)
  dim: first parallaxes, from Gaia DR4
- label: Nearest
  value: J0837-0646, 27 pc
  dim: two red dwarfs 0.40 arcsec or 11 au apart
- label: Fastest
  value: J0652+2231, 0.93 arcsec a year
  dim: 146 km/s across the sky at 33 pc
- label: Independent motion
  value: 21 of 23
  dim: CatWISE infrared motions fit those of Gaia
reproduce:
  files:
  - path: findings/code/23-nearby-red-dwarf-systems-first-distances/motions.csv
    label: The numbers in the chart
  - path: findings/code/23-nearby-red-dwarf-systems-first-distances/neighbours.csv
    label: The 23 systems with all measured values
  - path: findings/code/23-nearby-red-dwarf-systems-first-distances/left_out.csv
    label: Seven systems left out, with reasons
  - path: findings/code/23-nearby-red-dwarf-systems-first-distances/PROTOCOL.md
    label: Rules, written before the search
  - path: findings/code/23-nearby-red-dwarf-systems-first-distances/get_dr4.py
    label: Gets DR4 stars with large parallaxes
  - path: findings/code/23-nearby-red-dwarf-systems-first-distances/compare_dr3.py
    label: Finds those without a parallax in DR3
  - path: findings/code/23-nearby-red-dwarf-systems-first-distances/simbad.py
    label: Looks each one up in SIMBAD
  - path: findings/code/23-nearby-red-dwarf-systems-first-distances/surveys.py
    label: Looks for each star in older surveys and lists
  - path: findings/code/23-nearby-red-dwarf-systems-first-distances/brightness.py
    label: Compares brightness with other stars of the same colour
  - path: findings/code/23-nearby-red-dwarf-systems-first-distances/other_lists.py
    label: Checks more lists of nearby and moving stars
  - path: findings/code/23-nearby-red-dwarf-systems-first-distances/simbad_wide.py
    label: SIMBAD again, within 45 arcsec
  - path: findings/code/23-nearby-red-dwarf-systems-first-distances/table.py
    label: Builds the table
  - path: findings/code/23-nearby-red-dwarf-systems-first-distances/picture.py
    label: Draws the picture
  repo: null
  data_inputs: "Gaia DR4 and DR3 (Gaia@AIP); SIMBAD; 2MASS, AllWISE, CatWISE2020, Pan-STARRS1, USNO-B1.0 and the lists named under the known-object check (VizieR); DSS2, 2MASS and Pan-STARRS images (CDS)"
credit:
  observed_by: "ESA Gaia / DPAC; 2MASS; WISE; Pan-STARRS1; photographic sky surveys"
  measured_by: "Gaia DPAC (positions, distances, motions); CatWISE team (infrared motions); USNO-B1.0 (early motion of J0652+2231)"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis. Cook et al. 2016 had five of the 23 as red dwarf candidates"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC and the surveys"
known_check:
  date: '2027-01-01'
  sources:
  - "SIMBAD, within 45 arcsec of the place in the year 2000"
  - "Gaia Catalogue of Nearby Stars, accepted and rejected tables; LSPM-North; Washington Double Star Catalog; Gaia DR2 parallaxes"
  - "Winters et al. 2021; Sebastian et al. 2021; Finch et al. 2014, 2016 and 2018; Lépine & Gaidos 2011; Gaidos et al. 2014; Frith et al. 2013; Cook et al. 2016; Kirkpatrick et al. 2014 and 2016; Luhman 2014; Schneider et al. 2016; Best et al. 2018; Ahmed & Warren 2019, by position"
  - "UltracoolSheet; Baig et al. 2024; E. Roske's public list (version of today), which removed two pairs"
  - "GitHub code search and all Skydex files, by DR3 and DR4 number"
  - "Several of these lists were not tested with a known star, so an absence there proves less. The Catalogue of Nearby Stars version 5 ends at 25 pc, short of all 23. Not checked: ADS full text"
  result: "No source describes any of the 23 as a near star with a measured distance. Bulk tables made from Gaia DR4 hold them by number, such as the 200 pc sample of J. Gagné (Zenodo 24783628) in all likelihood. A Skydex table of DR4 pair orbits has four of the doubles (J1007-2014, J1027-7005, J1558-3748 and J1741-1511), and a Skydex page on light bending has tried to weigh J0652+2231. USNO-B1.0 lists the motion of J0652+2231."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/23-nearby-red-dwarf-systems-first-distances/motions.csv", "x": "gaia", "y": ["catwise"], "by": "direction"}
    mode: "scatter"
    x_label: "Motion from Gaia DR4 (mas/yr)"
    y_label: "Motion from CatWISE, infrared (mas/yr)"
    series:
      - label: "East"
        style: points
        points:
          [[-43, -42], [-25, -15], [-84, -84], [-133, -133], [114, 116], [124, 120], [4, 4], [21, 29],
           [48, 45], [28, 32], [150, 128], [75, 88], [-113, -110], [55, 72], [-25, -30], [131, 125],
           [-72, -56], [66, 88], [-65, -60], [-88, -83], [-17, -14]]
      - label: "North"
        style: points
        points:
          [[-182, -189], [-122, -128], [-70, -80], [-2, 2], [-66, -62], [0, -11], [45, 45], [98, 110],
           [-69, -76], [-50, -54], [104, 116], [-23, -18], [81, 84], [-62, -72], [-55, -58], [19, 18],
           [21, 28], [-4, 3], [-7, -8], [20, 22], [49, 61]]
---

## Plain-language summary
Gaia has measured the distances of nearly two billion stars, but some close to us were missed. Many of these are really two stars almost touching on the sky, which confused the older data. The newest data measure both stars. We found 23 such systems within about 130 light-years that we could find in no list of the Sun's neighbours.

## Introduction
A full list of near stars is needed to count how common each kind of star is, and to choose targets for planet searches. Red dwarfs in close pairs are the ones most easily lost.

## Methods
We took all DR4 sources with a parallax above 25 mas. Most are false, so we kept those with an error below 1 mas, at least 12 visibility periods and a motion above 40 mas a year: 18,885 stars. Then we removed every star with a parallax in DR3, or with such a star within 2 arcmin. Of the 526 that remained, SIMBAD has a parallax above 20 mas for 300, knows 176 without one, and has no entry for 50.

We checked the 50 in two ways that do not use the Gaia parallax. A near star must have moved since 2000, so it should be in 2MASS at its earlier place and have a matching motion in CatWISE. Its brightness must also fit its colour at the claimed distance. Seven entries at "5 to 7 pc" failed badly and are false.

## Results
| Name | Gaia DR4 number | Distance (pc) | Parallax (mas) | G | Separation (arcsec) | Separation (au) | Motion east, north (mas/yr) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J0837-0646 | 5755065518747229440 | 27.1 | 37.95 ± 0.11, 36.84 ± 0.02 | 14.08, 14.11 | 0.40 | 11 | -43, -182 |
| J1007-2014 | 5667669668783041664 | 28.0 | 35.68 ± 0.04, 37.80 ± 0.32 | 14.95, 15.22 | 0.25 | 7 | -25, -122 |
| J0429-2930 | 4890941360337589120 | 31.2 | 32.03 ± 0.22 | 14.73 | not split |  | -84, -70 |
| J1027-7005 | 5232151910442525568 | 31.9 | 31.29 ± 0.03, 31.92 ± 0.08 | 16.10, 16.38 | 0.31 | 10 | -133, -2 |
| J2029+0549 | 4246502064695477888 | 31.9 | 31.74 ± 0.06, 30.80 ± 0.08 | 16.48, 16.49 | 0.35 | 11 | 114, -66 |
| J2208+6357 | 2206132289723231744 | 32.2 | 31.08 ± 0.03, 31.06 ± 0.03 | 15.38, 15.69 | 0.29 | 9 | 124, 0 |
| J1620-3117 | 6037313761386084608 | 32.9 | 30.78 ± 0.37, 30.40 ± 0.07 | 14.98, 15.04 | 0.17 | 5 | 4, 45 |
| J0652+2231 | 3378723232712833280 | 33.0 | 30.29 ± 0.13 | 17.29 | not split |  | 405, -840 |
| J0607-0326 | 3021745239196345856 | 35.3 | 28.60 ± 0.07, 27.96 ± 0.08 | 16.59, 16.70 | 0.34 | 12 | 21, 98 |
| J1034-2837 | 5467559823839327360 | 35.7 | 27.93 ± 0.04, 28.03 ± 0.04 | 13.31, 13.93 | 0.29 | 10 | 48, -69 |
| J1802-0027 | 4275329056255474688 | 35.7 | 27.96 ± 0.07, 28.01 ± 0.09 | 16.72, 16.95 | 0.53 | 19 | 28, -50 |
| J2341-0709 | 2439605474976924032 | 36.7 | 27.26 ± 0.87 | 12.82 | not split |  | 150, 104 |
| J2106+0637 | 1736763282765239040 | 37.2 | 26.69 ± 0.10, 27.80 ± 0.20 | 16.66, 16.68 | 0.25 | 9 | 75, -23 |
| J0805-1450 | 5724567196497239168 | 37.7 | 26.62 ± 0.07, 26.26 ± 0.11 | 16.75, 16.81 | 0.46 | 17 | -113, 81 |
| J0018+0622 | 2747608471811555968 | 38.0 | 26.33 ± 0.78 | 15.41 | not split |  | 55, -62 |
| J1741-1511 | 4149029568693276416 | 38.5 | 25.22 ± 0.43, 26.60 ± 0.37 | 12.53, 13.48 | 0.23 | 9 | -25, -55 |
| J2037+2550 | 1855809193422622976 | 38.5 | 25.67 ± 0.08, 26.70 ± 0.13 | 17.55, 17.62 | 0.35 | 13 | 131, 19 |
| J1110-4836 | 5350251004133446656 | 39.0 | 25.71 ± 0.04, 25.52 ± 0.05 | 16.06, 16.29 | 0.47 | 18 | -72, 21 |
| J1307+1113 | 3736186282650385024 | 39.2 | 25.68 ± 0.05, 25.39 ± 0.03 | 14.80, 15.01 | 0.54 | 21 | 66, -4 |
| J1558-3748 | 6010196059430333952 | 39.6 | 25.78 ± 0.20, 25.22 ± 0.02 | 12.59, 13.20 | 0.24 | 9 | -65, -7 |
| J1218+7412 | 1690807579372225408 | 39.7 | 25.19 ± 0.03, 25.20 ± 0.02 | 14.08, 14.52 | 0.25 | 10 | -88, 20 |
| J2205-0549 | 2620922535897870720 | 40.0 | 24.89 ± 0.05, 25.18 ± 0.05 | 14.33, 14.35 | 0.45 | 18 | 166, 5 |
| J0900-2354 | 5654329947041197568 | 40.4 | 25.14 ± 0.21, 24.73 ± 0.06 | 16.08, 16.55 | 0.32 | 13 | -17, 49 |

### J0652+2231
![The fast star J0652+2231 (pink) moving towards a brighter star far behind it (blue). Each field is 50 arcsec wide.](findings/assets/23-nearby-red-dwarf-systems-first-distances/j0652.webp)

This red dwarf crosses the sky at 146 km/s, far faster than most near stars. It was well separated from other stars until about 2000. By 2017.5 it was 1.2 arcsec from a star of magnitude 14.3, and it has no parallax in DR3. Its motion in USNO-B1.0, from photographic plates, is 424 mas a year east and 840 south. Gaia DR4 gives 405 and 840.

## Discussion
The doubles are 5 to 21 au apart. Two red dwarfs at such distances circle each other in roughly 15 to 150 years, so their masses can be measured. Gaia DR4 already has orbits for four of them.

The 176 stars known to SIMBAD without a parallax are not on this list. Many were already thought to be near from their brightness.

## Limitations
- Parallaxes of close pairs can be off by more than their errors. The two stars of J1007-2014 and J0837-0646 differ by 2.1 and 1.1 mas, so those distances are good to about 5 percent.
- J0018+0622, J0429-2930 and J2341-0709 are not split but have a poor fit. They are probably double too.
- Colours of close pairs are blended, so the brightness test is only good to about a factor of two.
- None has a spectrum that we know of.
- Three objects that look like L dwarfs at 29 to 32 pc are not in the table. Two of them now have [their own page](/findings/four-likely-l-dwarfs-crowded-milky-way); the third was already on a public list.
