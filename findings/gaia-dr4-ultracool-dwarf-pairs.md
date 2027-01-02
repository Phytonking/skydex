---
id: gaia-dr4-ultracool-dwarf-pairs
name: "21 pairs of ultracool dwarfs split by Gaia DR4, with DENIS J1454-6604"
batch_count: 21
short_description: "Gaia DR4 separates 21 pairs of the dimmest stars, one of them an L dwarf only 35 light-years away"
claim: "Gaia DR4 gives both members of 21 close pairs of ultracool dwarfs (absolute G fainter than 14.3, about type M7 and later) their own distance and motion. They are 11 to 97 pc away and 0.16 to 0.54 arcsec apart (4 to 44 au on the sky). We found none of them in ESA's table of resolved pairs or in earlier lists as a resolved pair. 10 are firm and 11 probable. The nearest is the L3.5 dwarf DENIS J1454-6604 at 10.7 pc: its companion was inferred in 2014 from a wobble, and DR4 separates it at 0.41 arcsec (4.4 au). The L0 dwarf DENIS J1347-7610 also splits, which makes its system at least triple."
claim_type: new discovery
status: candidate
kind: close pairs of ultracool dwarfs
uat:
- Brown dwarfs
- Low mass stars
- Visual binary stars
- Solar neighborhood
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 223.538996
  dec_deg: -66.081581
identifiers:
- Gaia DR4 5848753805085988352
- Gaia DR4 5848753805093944704
- Gaia DR4 6437777371050066304
- Gaia DR4 6437777371050066176
- Gaia DR4 5789842624867709824
- Gaia DR4 5789842624867709952
- Gaia DR4 3812715384319859200
- Gaia DR4 3812715384319028096
- Gaia DR4 6039360742783758720
- Gaia DR4 6039360738489826688
- Gaia DR4 6362911383791898496
- Gaia DR4 6362911383791898368
- Gaia DR4 709739016337152000
- Gaia DR4 709739020631933824
- Gaia DR4 5685564151805544064
- Gaia DR4 5685564151804733696
- Gaia DR4 889323526111407872
- Gaia DR4 889323526111407744
- Gaia DR4 3314477943667310464
- Gaia DR4 3314477943667310467
- Gaia DR4 4329787042547326592
- Gaia DR4 4329787042547326595
- Gaia DR4 1422931671711942016
- Gaia DR4 1422931667416766723
- Gaia DR4 5418869772475834368
- Gaia DR4 5418869772475834499
- Gaia DR4 6424888242910539904
- Gaia DR4 6424888242910539907
- Gaia DR4 2604110139821047936
- Gaia DR4 2604110144116594688
- Gaia DR4 4968996962102882816
- Gaia DR4 4968996962102882944
- Gaia DR4 5879764534082768256
- Gaia DR4 5879764534082768259
- Gaia DR4 876362139443574912
- Gaia DR4 876362139443574915
- Gaia DR4 2397928692884284544
- Gaia DR4 2397928692884284547
- Gaia DR4 2797203902286511488
- Gaia DR4 2797203902286511360
- Gaia DR4 5802713164383487488
- Gaia DR4 5802713164383487491
summary_rows:
- label: Pairs
  value: 21
  dim: 10 firm, 11 probable
- label: Distances
  value: 11 to 97 pc
  dim: 7 pairs are within 50 pc
- label: Separations
  value: 0.16 to 0.54 arcsec, 4 to 44 au
  dim: as seen on the sky
- label: Gaia quality flag
  value: 19 of 21
  dim: pairs in which Gaia marks one star's astrometry as unreliable
- label: Chance pairs
  value: 1 in six control runs
  dim: same cuts, sky positions shifted
reproduce:
  files:
  - path: findings/code/gaia-dr4-ultracool-dwarf-pairs/pairs.csv
    label: All 54 pairs with measured values
  - path: findings/code/gaia-dr4-ultracool-dwarf-pairs/left_out.csv
    label: Pairs left out, with the reason
  - path: findings/code/gaia-dr4-ultracool-dwarf-pairs/chart.csv
    label: The numbers in the chart
  - path: findings/code/gaia-dr4-ultracool-dwarf-pairs/PROTOCOL.md
    label: Rules, written before matching, with later changes
  - path: findings/code/gaia-dr4-ultracool-dwarf-pairs/match_pairs.py
    label: Finds pairs
  - path: findings/code/gaia-dr4-ultracool-dwarf-pairs/sample_and_flags.py
    label: Takes the ultracool pairs and gets flags
  - path: findings/code/gaia-dr4-ultracool-dwarf-pairs/flags.py
    label: Reads the Gaia flags
  - path: findings/code/gaia-dr4-ultracool-dwarf-pairs/dr3pos.py
    label: Matches DR4 stars to DR3 by position
  - path: findings/code/gaia-dr4-ultracool-dwarf-pairs/clean_light_and_lists.py
    label: Cuts, chance pairs, light test and known lists
  - path: findings/code/gaia-dr4-ultracool-dwarf-pairs/dr3_entries.py
    label: Compares with the DR3 entries
  - path: findings/code/gaia-dr4-ultracool-dwarf-pairs/papers.py
    label: Looks through paper titles and tables
  - path: findings/code/gaia-dr4-ultracool-dwarf-pairs/final_list.py
    label: Final list
  repo: null
  data_inputs: "Gaia DR4 and DR3 (Gaia@AIP); El-Badry et al. 2021; Shariat et al. 2025; WDS; SIMBAD; UltracoolSheet; tables of the papers named below"
credit:
  observed_by: "ESA Gaia / DPAC"
  measured_by: "Gaia DPAC (distances, motions, brightness)"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC"
known_check:
  date: '2027-01-02'
  sources:
  - "El-Badry et al. 2021 and Shariat et al. 2025, by position"
  - "WDS, full file, within 15 arcsec; SIMBAD within 11 arcsec; UltracoolSheet with its notes on binaries, within 10 arcsec"
  - "Titles of papers that SIMBAD links to each named star; arXiv searches on ultracool binaries"
  - "Vrijmoet et al. 2020, Dieterich et al. 2014, Bardalez Gagliuffi et al. 2014 and Deacon et al. 2017"
  - "Gaia DR4 table nss_resolved_pair; the GitHub project phillippro/Gaia-DR4; all Skydex files by Gaia number"
  - "Not checked: ADS full text and the ESO archive"
  result: "None of the 21 was found as a resolved pair. Dieterich et al. (2014, arXiv:1312.1736) inferred the companion of DENIS J1454-6604 from its wobble. 6 further pairs are in phillippro/Gaia-DR4 and are not claimed."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-ultracool-dwarf-pairs/chart.csv", "x": "distance_pc", "y": ["separation_au"], "by": "group"}
    mode: "scatter"
    x_label: "Distance (parsecs)"
    y_label: "Separation on the sky (au)"
    series:
      - label: "New, firm"
        style: points
        points:
          [[10.7, 4.4], [26.4, 11.2], [30.4, 10.5], [44, 20.8], [63.3, 34.3], [65.2, 21.7], [65.7, 30.9], [83.5, 44.3],
           [87.1, 29.6], [96.6, 34.7]]
      - label: "New, probable"
        style: points
        points:
          [[41.9, 6.6], [42.1, 6.6], [47.6, 8], [56, 10.2], [73.7, 12.9], [74.6, 19.9], [77, 14.8], [79.5, 13.2],
           [86.3, 15.6], [87.8, 18.7], [93.3, 18.2]]
      - label: "In the Gaia pair table"
        style: points
        points:
          [[36.8, 12.8], [37.6, 8.6], [38.1, 17.9], [42.9, 17.4], [45.5, 14.7], [46.2, 16.3], [46.5, 16], [48.3, 13.4],
           [51.9, 13.9], [54.6, 12.3], [58.6, 20.2], [59.7, 16.7], [61.2, 18.2], [62, 21], [62.1, 16.8], [63.3, 22.2],
           [64.9, 15], [69, 29.6], [71.8, 35.9], [72, 32.8], [77.7, 25.9], [80.2, 18.4], [80.3, 19.3], [83.1, 20],
           [91.2, 35.9], [93.4, 43.4]]
      - label: "In the 420-pair page"
        style: points
        points:
          [[49.4, 22.2], [52.4, 15.1], [69.8, 24.8], [77.5, 22.9], [82.3, 41.7], [93.6, 45.5], [95.4, 53.9]]
---

## Plain-language summary
Ultracool dwarfs are the smallest stars and the brown dwarfs, which are too light to shine like a star. To weigh them, astronomers need close pairs that they can watch in orbit, and few are known nearby. The fourth Gaia release separates many objects that looked like one before. We found 21 such pairs that we could not find in earlier lists. In one of them, 35 light-years away, astronomers had already noticed a wobble and asked for a picture that shows both objects.

## Methods
We searched DR4 stars within about 107 pc for pairs in which both members have absolute G fainter than 14.3. The distances had to agree within 3 sigma and the relative motion had to allow an orbit. We removed pairs in which Gaia flags both stars, in which neither has a colour, or whose colour is too blue for two cool dwarfs, because a white dwarf could be present.

That left 129 pairs before the colour cut and the check for known ones. Six control runs with shifted positions gave one chance pair in total.

BP and RP take in the light of both stars, while G is measured for each. The extra light in BP and RP is therefore a separate sign of a second star. A pair is firm if Gaia flags neither star, or if it is at least 0.25 arcsec wide and shows 0.6 to 1.6 times the expected extra light. DENIS J1454-6604 is at 1.8 times and counts as firm because of its earlier wobble.

## Results

| Name | Group | Distance (pc) | Apart (arcsec) | Apart (au) | Absolute G | Gaia DR4, brighter star |
| --- | --- | --- | --- | --- | --- | --- |
| DENIS J145407.8-660447 | firm | 11 | 0.41 | 4 | 18.3 / 20.3 | 5848753805085988352 |
| 2MASS J18315290-6435471 | firm | 26 | 0.42 | 11 | 15.6 / 18.1 | 6437777371050066304 |
| DENIS J134759.0-761005 | firm | 30 | 0.34 | 10 | 16.1 / 16.3 | 5789842624867709824 |
| 2MASS J11230124+0400411 | firm | 44 | 0.47 | 21 | 14.8 / 15.4 | 3812715384319859200 |
| J1556-3211 | firm | 63 | 0.54 | 34 | 14.7 / 15.0 | 6039360742783758720 |
| 2MASS J19564606-7747177 | firm | 65 | 0.33 | 22 | 15.0 / 15.3 | 6362911383791898496 |
| 2MASS J08344342+3203196 | firm | 66 | 0.47 | 31 | 15.1 / 16.3 | 709739016337152000 |
| J0944-1538 | firm | 84 | 0.53 | 44 | 14.9 / 15.8 | 5685564151805544064 |
| J0656+3132 | firm | 87 | 0.34 | 30 | 14.9 / 15.2 | 889323526111407872 |
| J0426+1819 | firm | 97 | 0.36 | 35 | 14.4 / 15.0 | 3314477943667310464 |
| 2MASS J16184503-1321297 | probable | 42 | 0.16 | 7 | 16.0 / 16.8 | 4329787042547326592 |
| 2MASSI J1743348+584411 | probable | 42 | 0.16 | 7 | 16.2 / 16.4 | 1422931671711942016 |
| J1002-4106 | probable | 48 | 0.17 | 8 | 15.5 / 15.9 | 5418869772475834368 |
| J2034-6714 | probable | 56 | 0.18 | 10 | 14.4 / 15.4 | 6424888242910539904 |
| J2300-1131 | probable | 74 | 0.17 | 13 | 15.5 / 15.7 | 2604110139821047936 |
| J0155-3520 | probable | 75 | 0.27 | 20 | 15.1 / 15.0 | 4968996962102882816 |
| J1456-5901 | probable | 77 | 0.19 | 15 | 14.3 / 14.8 | 5879764534082768256 |
| J0800+2904 | probable | 80 | 0.17 | 13 | 14.5 / 15.2 | 876362139443574912 |
| J2250-2048 | probable | 86 | 0.18 | 16 | 14.3 / 15.2 | 2397928692884284544 |
| J0013+1847 | probable | 88 | 0.21 | 19 | 14.9 / 15.7 | 2797203902286511488 |
| J1702-7346 | probable | 93 | 0.20 | 18 | 14.3 / 14.7 | 5802713164383487488 |

Names without a catalogue use the DR4 position. All values are in `pairs.csv`.

**DENIS J1454-6604.** Dieterich et al. (2014) followed this L3.5 dwarf for four years and saw it wobble. They wrote that one sharp image of both objects, together with the full wobble, would give the two masses. DR4 lists the second object 0.41 arcsec away at position angle 122 degrees and 2.2 magnitudes fainter in G. For a total of about 0.15 Suns, an orbit of that size takes roughly 24 years. Gaia flags the second object's astrometry as unreliable. Its parallax is 89.8 ± 1.3 mas, against 93.36 ± 0.16 mas for the brighter one. Update, same day: public Hubble images from December 2014 (program 13724, PI Todd Henry) show both objects, so this pair is confirmed. Masses are in the finding `denis-j1454-6604-brown-dwarf-masses`.

**DENIS J1347-7610.** This L0 dwarf at 30 pc is a known companion of the star UCAC4 070-020389, 17 arcsec away. DR4 shows two nearly equal objects 0.35 arcsec apart (about 10 au).

**Pairs that Gaia already links.** 26 more pairs pass the same cuts and are in ESA's table `nss_resolved_pair`, which gives their motion but no type. We found no earlier mention of them as pairs of ultracool dwarfs. 7 others are in our list of 420 red dwarf pairs. Both groups are in `pairs.csv` and the chart, and we do not count them as new here.

## Limitations
- Gaia flags one star's astrometry as unreliable in 19 of the 21 pairs. An image from a large telescope or Hubble should confirm each one.
- The 11 probable pairs are mostly closer than 0.25 arcsec, near the limit of what Gaia can separate. Two 2003 papers on Hubble images of ultracool dwarfs include one of them, 2MASSI J1743348+584411, and we know of no close companion reported from those images.
- Types are inferred from brightness, except where a spectrum exists. Those spectra hold the light of both objects.
- No orbit has been measured. The separations are as seen on the sky, and the period is a rough size estimate.
- The list is not complete: each star needs a parallax ten times its error.

## What would settle it
Sharp images, as now found for DENIS J1454-6604. We searched the Hubble and Keck NIRC2 archives for all 54 pairs in `pairs.csv`. Only that one and 2MASSI J1743348+584411 have Hubble images.
