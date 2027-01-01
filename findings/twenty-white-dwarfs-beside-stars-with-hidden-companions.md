---
id: twenty-white-dwarfs-beside-stars-with-hidden-companions
name: "20 white dwarfs beside stars with a hidden companion, skipped by later catalogues because the star's distance was wrong"
batch_count: 20
short_description: "Gaia DR4 orbits fix the distances of 20 stars and show that each forms a triple with a white dwarf"
claim: "Twenty stars 48 to 141 pc away have both an unseen close companion, with an orbit in Gaia DR4, and a white dwarf 6 to 88 arcsec away at the same distance. The pairs of star and white dwarf were already listed (19 by Hartman & Lépine 2020), but the catalogues of El-Badry et al. 2021 and Shariat et al. 2025, built on Gaia DR3, do not have them. The DR3 parallaxes of the stars, disturbed by the orbits, differ from those of the white dwarfs by 10 percent in the median case and up to 31 percent. In DR4 the median difference is 0.7 percent. We found no earlier note that these 20 are triples."
claim_type: measurement
status: candidate
kind: triple-stars-with-a-white-dwarf
uat:
- White dwarf stars
- Trinary stars
- Wide binary stars
- Astrometric binary stars
- Trigonometric parallax
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
coords:
  ra_deg: 173.81200
  dec_deg: 12.67232
identifiers:
- HD 100680
- Gaia DR4 3917663631751903360
- WDJ113513.57+124006.37
- Gaia DR4 3917662149987657472
- UCAC4 295-028232
- Gaia DR4 5598404490695076864
- WDJ074112.81-310753.08
- Gaia DR4 5598404421962710528
- HD 39846
- Gaia DR4 3455047825220238848
- WDJ055652.45+354404.19
- Gaia DR4 3455047825218920320
- HD 90843
- Gaia DR4 3781104420726094592
- WDJ102916.08-033134.11
- Gaia DR4 3781104425020491264
- HD 225201
- Gaia DR4 4994600705262107392
- WDJ000418.00-435909.97
- Gaia DR4 4994600705262106880
- Gaia DR4 3201134645781683968
- WDJ043859.16-044401.00
- Gaia DR4 3201134650076709760
- BD+17 2085
- Gaia DR4 631415065014727552
- WDJ092639.66+170715.01
- Gaia DR4 631415133734220800
- TYC 3742-1881-1
- Gaia DR4 280678659712925440
- WDJ050213.34+572612.06
- Gaia DR4 280678659710470016
- Gaia DR4 3700802349202191360
- WDJ122752.06+030551.27
- Gaia DR4 3700802379265207040
- StKM 1-907
- Gaia DR4 3968203641499851776
- WDJ110329.56+135834.75
- Gaia DR4 3968203607140424320
- Gaia DR4 5196628888761687424
- WDJ090816.60-804228.95
- Gaia DR4 5196628781386312192
- TYC 2520-1119-1
- Gaia DR4 757790114012202624
- WDJ111010.20+320807.15
- Gaia DR4 757790251451238400
- Gaia DR4 1123283790723028352
- WDJ083721.18+735150.55
- Gaia DR4 1123283795019416448
- TYC 3692-956-1
- Gaia DR4 505560673434286336
- WDJ014809.01+562619.55
- Gaia DR4 505560497340295296
- HD 78674
- Gaia DR4 5651167334984483584
- WDJ090852.94-240841.04
- Gaia DR4 5651167339278773248
- BD+22 75
- Gaia DR4 2806145440079914624
- WDJ003140.72+234234.09
- Gaia DR4 2806145440079606528
- HD 10805
- Gaia DR4 4711710657086892416
- WDJ014350.34-631224.68
- Gaia DR4 4711710657087696640
- Gaia DR4 369487450835705472
- WDJ011234.75+371625.34
- Gaia DR4 369487446540669824
- UCAC3 55-5800
- Gaia DR4 4721541420614492544
- WDJ025910.05-624535.13
- Gaia DR4 4721541424910724480
- Gaia DR4 2803086323852928768
- WDJ004713.82+225208.96
- Gaia DR4 2803086319558392064
summary_rows:
- label: Triples with an orbit
  value: "20"
  dim: star, unseen close companion and distant white dwarf
- label: Distance error in DR3
  value: 10 percent median, 31 percent at most
  dim: star against its white dwarf; one star had no DR3 parallax
- label: Difference in DR4
  value: 0.7 percent median
  dim: same 20 pairs
- label: Stars with a companion in Gaia's tables
  value: 29 of 34 missed pairs
  dim: against 29 of 187 similar pairs that the 2021 catalogue has
- label: Nearest
  value: HD 100680, 48 pc
  dim: DR3 put the star at 39 pc
reproduce:
  files:
  - path: findings/code/twenty-white-dwarfs-beside-stars-with-hidden-companions/plot.csv
    label: The numbers in the chart
  - path: findings/code/twenty-white-dwarfs-beside-stars-with-hidden-companions/companions.csv
    label: All 34 pairs with measured values
  - path: findings/code/twenty-white-dwarfs-beside-stars-with-hidden-companions/PROTOCOL.md
    label: The test, written before the orbit tables were read
  - path: findings/code/twenty-white-dwarfs-beside-stars-with-hidden-companions/match.py
    label: Matches white dwarfs and stars, with shifted fields
  - path: findings/code/twenty-white-dwarfs-beside-stars-with-hidden-companions/not_in_catalogues.py
    label: Removes pairs in the two big catalogues
  - path: findings/code/twenty-white-dwarfs-beside-stars-with-hidden-companions/orbits.py
    label: Reads the orbits from Gaia DR4
  - path: findings/code/twenty-white-dwarfs-beside-stars-with-hidden-companions/compare.py
    label: Counts hidden companions in both samples
  - path: findings/code/twenty-white-dwarfs-beside-stars-with-hidden-companions/earlier_lists.py
    label: Checks the 2020 pair catalogue
  - path: findings/code/twenty-white-dwarfs-beside-stars-with-hidden-companions/age.py
    label: White dwarf model fit
  - path: findings/code/twenty-white-dwarfs-beside-stars-with-hidden-companions/fit_all.py
    label: Runs the fit on each white dwarf
  - path: findings/code/twenty-white-dwarfs-beside-stars-with-hidden-companions/table.py
    label: Builds the table
  repo: null
  data_inputs: "Gaia DR4 (Gaia@AIP), including nss_two_body_orbit, nss_masses and nss_multiplicity; Gaia DR3; Gentile Fusillo et al. 2021; El-Badry et al. 2021; Shariat et al. 2025; Hartman & Lépine 2020 (VizieR); Montreal white dwarf models, through the WD_models package of S. Cheng"
credit:
  observed_by: "ESA Gaia / DPAC"
  measured_by: "Gaia DPAC (positions, distances, motions, orbits and companion masses)"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis. The white dwarfs were listed by Gentile Fusillo et al. 2021. Nineteen of the pairs were listed by Hartman & Lépine 2020, and BD+17 2085 by A. Badul (Zenodo 24956918)"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC"
known_check:
  date: '2027-01-01'
  sources:
  - "El-Badry et al. 2021 and Shariat et al. 2025 (triples and quadruples), whole tables, by position"
  - "Hartman & Lépine 2020, Tian et al. 2020, El-Badry & Rix 2018, Fouesneau et al. 2019, Oh et al. 2017, Andrews et al. 2017 and Mugrauer 2019, by position, each tested with a known entry"
  - "Kervella et al. 2022; Washington Double Star Catalog; Multiple Star Catalog, at year 2000 positions"
  - "SIMBAD: objects at each position, and titles of papers on them"
  - "Zenodo 24956918; all Skydex files by Gaia number; GitHub code search for four of the stars"
  - "Not checked: ADS full text; Rebassa-Mansergas et al. 2021, whose table did not load"
  result: "All 20 pairs are known: 19 in Hartman & Lépine 2020 and one in Zenodo 24956918. The inner orbits are Gaia's own. An earlier Skydex entry by @SputnikKaputtnik already has the inner orbit of BD+17 2085 and the light of its companion. We found no source that joins an inner orbit to the white dwarf."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/twenty-white-dwarfs-beside-stars-with-hidden-companions/plot.csv", "x": "wd_parallax_dr4", "y": ["star_parallax_dr3", "star_parallax_dr4"]}
    mode: "scatter"
    x_label: "Parallax of the white dwarf (mas)"
    y_label: "Star, Gaia DR3 (mas)"
    series:
      - label: "Star, Gaia DR3 (mas)"
        style: points
        points:
          [[20.74, 25.74], [14.71, 17.16], [14.48, 19.01], [13.61, 15.92], [13.29, 12.41], [12.72, 14.68], [11.69, 13.45], [10.14, 11.2],
           [10.81, 10.01], [10.15, 10.69], [9.65, 9.1], [9.06, 8.97], [9.42, 11.14], [9.27, 9.67], [8.76, 8.54], [8.33, 7.96],
           [7.63, 9.35], [7.34, 7.15], [7.11, 5.97]]
      - label: "Star, Gaia DR4 (mas)"
        style: points
        points:
          [[20.74, 20.88], [14.71, 14.67], [14.48, 14.61], [13.61, 13.57], [13.29, 12.79], [12.72, 12.77], [11.69, 11.42], [10.14, 10.25],
           [10.81, 10.25], [10.15, 10.1], [9.65, 9.59], [9.06, 9.44], [9.42, 9.36], [9.27, 9.26], [8.76, 8.96], [8.33, 8.17],
           [7.63, 7.64], [7.34, 7.38], [7.11, 7.11]]
---

## Plain-language summary
When a star has a close companion that we cannot see, it swings back and forth a little. Gaia's earlier data did not allow for this, so some of these stars got a wrong distance. A white dwarf beside such a star then seemed to be far in front of it or behind it, and large catalogues of star pairs left it out. The newest Gaia data fit the swing. Twenty of these stars now sit at the same distance as their white dwarf, so each is a system of three.

## Introduction
A white dwarf cools at a known rate, so it can give the age of the stars that formed with it. The large pair catalogues based on Gaia DR3 need both stars to have the same parallax. We asked whether this rule removed real pairs in which the bright star is itself a close binary.

## Methods
We matched white dwarfs in Gaia DR4 with brighter stars at the same parallax and with a speed difference that allows an orbit. Repeating the match with the white dwarfs shifted by one degree gave no pairs. We removed pairs in the two DR3 catalogues, in other lists and on Skydex. We kept white dwarfs of Gentile Fusillo et al. 2021 that are at least 4 arcsec from an ordinary star. This left 34 pairs.

Before reading the orbit tables we wrote down the test: these stars should have a companion in Gaia's tables far more often than similar stars whose pairs are in El-Badry et al. 2021. Masses and cooling times of the white dwarfs come from their absolute G and colour, with models for thick hydrogen layers.

## Results
Of the 34 stars, 29 have a companion in Gaia's tables: 20 have an orbit and nine have a close neighbour that Gaia sees separately. In the comparison sample it is 29 of 187, and 26 of those have an orbit. Part of this contrast is expected, because the older catalogue could accept a star only if its DR3 parallax was good. That is the effect we wanted to measure.

The 20 with an orbit:

| Star | Distance (pc) | White dwarf at (arcsec) | Star, DR3 (mas) | Star, DR4 (mas) | White dwarf, DR4 (mas) | Period (days) | Eccentricity | Companion mass (Sun) | White dwarf mass (Sun) | Cooling (billion years) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| HD 100680 | 47.9 | 22.9 | 25.74 | 20.88 | 20.74 | 288 | 0.61 | 0.50 | 0.57 | 5.7 |
| UCAC4 295-028232 | 68.2 | 63.2 | 17.16 | 14.67 | 14.71 | 320 | 0.47 | 0.28 | 0.50 | 2.6 |
| HD 39846 | 68.5 | 9.2 | 19.01 | 14.61 | 14.48 | 351 | 0.27 | 0.49 | 0.66 | 1.4 |
| HD 90843 | 71.8 | 11.5 | none | 13.93 | 13.74 | 1,911 | 0.85 | 0.51 | 0.58 | 0.9 |
| HD 225201 | 73.7 | 9.0 | 15.92 | 13.57 | 13.61 | 719 | 0.11 | 0.38 | 0.46 | 0.2 |
| Gaia DR3 3201134645781683968 | 78.2 | 6.4 | 12.41 | 12.79 | 13.29 | 80 | 0.27 | 0.26 | no fit |  |
| BD+17 2085 | 78.3 | 44.4 | 14.68 | 12.77 | 12.72 | 103 | 0.19 | 1.32 | 0.62 | 3.8 |
| TYC 3742-1881-1 | 87.6 | 8.0 | 13.45 | 11.42 | 11.69 | 1,178 | 0.56 | 0.39 | no fit |  |
| Gaia DR3 3700802349202191360 | 97.5 | 9.9 | 11.20 | 10.25 | 10.14 | 846 | 0.38 | at least 0.12 | 0.75 | 5.5 |
| StKM 1-907 | 97.5 | 23.3 | 10.01 | 10.25 | 10.81 | 1,210 | 0.18 | 0.23 | 0.73 | 6.7 |
| Gaia DR3 5196628888761687424 | 99.0 | 55.1 | 10.69 | 10.10 | 10.15 | 1,005 | 0.37 | at least 0.15 | 0.52 | 2.1 |
| TYC 2520-1119-1 | 104.3 | 87.6 | 9.10 | 9.59 | 9.65 | 2,284 | 0.10 | at least 0.21 | 0.57 | 4.2 |
| Gaia DR3 1123283790723028352 | 106.0 | 19.8 | 8.97 | 9.44 | 9.06 | 1,839 | 0.53 | at least 0.21 | 0.50 | 0.9 |
| TYC 3692-956-1 | 106.8 | 73.4 | 11.14 | 9.36 | 9.42 | 212 | 0.46 | at least 0.32 | 0.56 | 4.4 |
| HD 78674 | 108.0 | 10.8 | 9.67 | 9.26 | 9.27 | 2,015 | 0.28 | at least 0.35 | no fit |  |
| BD+22 75 | 111.6 | 11.3 | 8.54 | 8.96 | 8.76 | 1,906 | 0.87 | at least 0.51 | 0.87 | 4.1 |
| HD 10805 | 122.4 | 14.6 | 7.96 | 8.17 | 8.33 | 254 | 0.59 | 0.56 | 0.51 | 0.4 |
| Gaia DR3 369487450835705472 | 130.9 | 12.0 | 9.35 | 7.64 | 7.63 | 412 | 0.50 | 0.24 | 0.70 | 1.2 |
| UCAC3 55-5800 | 135.5 | 8.9 | 7.15 | 7.38 | 7.34 | 407 | 0.82 | 0.22 | 0.66 | 0.7 |
| Gaia DR3 2803086323852928768 | 140.7 | 17.8 | 5.97 | 7.11 | 7.11 | 370 | 0.66 | 0.31 | 0.51 | 0.7 |

Companion masses are Gaia's; "at least" marks a lower limit. DR4 parallaxes are from its main table. For StKM 1-907 the orbit fit gives 10.87 mas instead of 10.25, closer to the white dwarf.

Five other pairs are in none of the lists we checked. Gaia gives them no orbit, but four have a close neighbour in its tables:

| Star | White dwarf | Distance (pc) | Separation (arcsec) | White dwarf mass (Sun) | Cooling (billion years) |
| --- | --- | --- | --- | --- | --- |
| UCAC2 27954407 | WDJ031738.73-103108.67 | 60.8 | 8.8 | 0.55 | 0.2 |
| Gaia DR3 3554470236446245120 | WDJ103552.29-203149.86 | 92.1 | 9.6 | 0.60 | 0.6 |
| Gaia DR3 6047110062082177792 | WDJ164823.89-240402.95 | 114.0 | 4.7 | 0.56 | 2.1 |
| Gaia DR3 4882002571320287488 | WDJ040610.16-344435.54 | 122.0 | 66.3 | 0.69 | 0.6 |
| TYC 2790-1303-1 | WDJ001430.98+424118.02 | 130.3 | 8.5 | 0.73 | 5.3 |

## Discussion
The best clock is beside BD+22 75. Its white dwarf has about 0.87 solar masses, so it came from a heavy star that died young. Cooling for 4.0 to 4.3 billion years plus a short life before that gives about 4.4 billion years for the system, if the white dwarf has a hydrogen surface and is not the product of a merger. We have no spectrum to show this. Light white dwarfs give only a minimum age.

BD+17 2085 has the heaviest hidden companion, 1.3 solar masses. It is not a good candidate for a neutron star. Another Skydex entry finds that the companion gives about 15 percent of the infrared light, which fits a close pair of red dwarfs. With the white dwarf, that would make four stars.

## Limitations
- We chose the pairs because their DR4 parallaxes agree, so the good agreement in DR4 is partly built in. The large errors in DR3 are not.
- Two white dwarfs in the table have no fit: they are too bright for their colour. They may be double, or have another composition. The fit for HD 78674 falls below 0.45 solar masses, which single stars do not normally produce, so we leave it out too.
- Nothing here shows what the hidden companions are. Some could be white dwarfs themselves.
- One white dwarf, WDJ112813.34-502311.27, is counted twice in the 34, once for each half of a star that Gaia DR4 splits in two.
- Most of these white dwarfs have no spectrum.
- Shared distance and motion make a bound system likely, but nobody has seen the wide orbits turn.
