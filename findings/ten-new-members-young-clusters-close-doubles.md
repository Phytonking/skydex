---
id: ten-new-members-young-clusters-close-doubles
name: "Ten new member systems of four nearby star clusters, nine of them close double stars that hid in older Gaia data"
batch_count: 10
short_description: "Gaia DR4 splits close doubles in young clusters and shows that both halves belong"
claim: "We list ten star systems, G 12.6 to 16.3, as new likely members of IC 2391 (six), NGC 2451A (two), IC 2602 (one) and Coma Berenices (one). Nine are close doubles, 0.15 to 0.52 arcsec or 29 to 79 au apart, and both halves have parallaxes near that of the cluster. Gaia DR3 gave seven of the ten no parallax and the other three a poor one. We found none of them in the cluster lists and papers we checked. Five of the nine with eROSITA coverage are X-ray sources, as often as known members of the same brightness. The ten come from a search of nine clusters, in which the main DR3 member list lacks 95 of 3,071 systems brighter than G 17. Of those 95, 67 percent are double in DR4, against 16 percent of the listed ones."
claim_type: new discovery
status: candidate
kind: open-cluster-members
uat:
- Open star clusters
- Young star clusters
- Visual binary stars
- M dwarf stars
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
coords:
  ra_deg: 129.06072
  dec_deg: -52.69206
identifiers:
- Gaia DR4 4010139431596752896
- Gaia DR4 4010139431596752768
- Gaia DR4 5251650374792768640
- Gaia DR4 5251650374792768768
- Gaia DR4 5321209672232354816
- Gaia DR4 5321209672232354688
- Gaia DR4 5322240597516707072
- Gaia DR4 5322240601818763520
- Gaia DR4 5318565552929883776
- Gaia DR4 5318565552929883904
- Gaia DR4 5321785919409562496
- Gaia DR4 5323701199947025024
- Gaia DR4 5323701199943200384
- Gaia DR4 5318114787518582400
- Gaia DR4 5318114787507907840
- Gaia DR4 5587290146119654784
- Gaia DR4 5587290146114573312
- Gaia DR4 5587651988528706176
- Gaia DR4 5587651988528706307
summary_rows:
- label: New member systems
  value: "10"
  dim: nine of them split into two stars by Gaia DR4
- label: Clusters
  value: IC 2391, IC 2602, NGC 2451A, Coma Berenices
  dim: 86 to 193 pc away
- label: X-ray sources
  value: 5 of 9 covered by eROSITA
  dim: "known members of similar brightness: 39 of 78; shifted positions: 0 of 78"
- label: Chance members
  value: about 2 in all nine clusters
  dim: same search with the cluster motion turned to other angles
- label: Doubles among systems the DR3 list lacks
  value: 64 of 95
  dim: 16 percent of the 2,976 listed systems
reproduce:
  files:
  - path: findings/code/ten-new-members-young-clusters-close-doubles/offsets.csv
    label: The numbers in the chart
  - path: findings/code/ten-new-members-young-clusters-close-doubles/members.csv
    label: The ten systems and the possible one, all measured values
  - path: findings/code/ten-new-members-young-clusters-close-doubles/missing_95.csv
    label: The 95 member systems absent from the DR3 list
  - path: findings/code/ten-new-members-young-clusters-close-doubles/PROTOCOL.md
    label: Rules, written before each step
  - path: findings/code/ten-new-members-young-clusters-close-doubles/hyades_get.py
    label: Gets stars around the Hyades
  - path: findings/code/ten-new-members-young-clusters-close-doubles/hyades_select.py
    label: Picks Hyades members, with turned motions
  - path: findings/code/ten-new-members-young-clusters-close-doubles/clusters.py
    label: Picks members of eight other clusters
  - path: findings/code/ten-new-members-young-clusters-close-doubles/false_rate.py
    label: Chance members at other angles
  - path: findings/code/ten-new-members-young-clusters-close-doubles/listed_get.py
    label: Gets the DR3 member list
  - path: findings/code/ten-new-members-young-clusters-close-doubles/missing.py
    label: Finds members absent from it and counts doubles
  - path: findings/code/ten-new-members-young-clusters-close-doubles/papers.py
    label: Checks papers in SIMBAD
  - path: findings/code/ten-new-members-young-clusters-close-doubles/member_lists.py
    label: Checks other member lists
  - path: findings/code/ten-new-members-young-clusters-close-doubles/xray.py
    label: Checks eROSITA
  - path: findings/code/ten-new-members-young-clusters-close-doubles/table.py
    label: Builds the table
  repo: null
  data_inputs: "Gaia DR4 and DR3 (Gaia@AIP), including DR4 nss tables; member list of Hunt & Reffert 2024 (VizieR); eROSITA eRASS1 main catalogue (Merloni et al. 2024, VizieR); SIMBAD"
credit:
  observed_by: "ESA Gaia / DPAC; SRG/eROSITA"
  measured_by: "Gaia DPAC (positions, distances, motions); eROSITA-DE (X-ray sources)"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis. Gaia DR4 itself lists most of the close neighbours in its table of multiple sources"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC and eROSITA-DE"
known_check:
  date: '2027-01-01'
  sources:
  - "Hunt & Reffert 2023 and 2024 members; Cantat-Gaudin et al. 2018 and 2020; Babusiaux et al. 2018; Meingast et al. 2021; Kerr et al. 2021; Nisak et al. 2022; van Groeningen et al. 2023; Qin et al. 2023; He et al. 2022; Zerjal et al. 2023, by position, each tested with known members"
  - "Bouma et al. 2019 (collection of older lists); Platais et al. 2007; Jackson et al. 2022; Randich et al. 2018; Kounkel et al. 2019 and 2020, by position; the last five contain only some of our test members"
  - "Tang et al. 2019 and Fürnkranz et al. 2019 for Coma Berenices"
  - "Member tables in S. Douglas's public TESS_young repository, by position; they removed three stars of NGC 2451A"
  - "SIMBAD: objects within 20 arcsec and their papers; GitHub code search and Skydex, by DR3 and DR4 number"
  - "Not checked: ADS full text; Kraus & Hillenbrand 2007 did not answer our test for Coma Berenices"
  result: "None of the ten is in these sources as a member. Two appear in SIMBAD as X-ray sources without papers (2MASS J08361435-5241409 and 2MASS J08243501-5148052), and at least two have a star match in the eROSITA star catalogue of Freund et al. 2024."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/ten-new-members-young-clusters-close-doubles/offsets.csv", "x": "east", "y": ["north"], "by": "half"}
    mode: "scatter"
    x_label: "Motion east, minus that of the cluster (mas/yr)"
    y_label: "Motion north, minus that of the cluster (mas/yr)"
    series:
      - label: "Brighter half"
        style: points
        points:
          [[-1.95, -3.74], [-3.21, -0.38], [0.66, -1.8], [0.3, 0.99], [2.12, 1.76], [0.63, -0.66], [-0.7, -0.25], [1.56, 0.3],
           [-1.19, -0.76]]
      - label: "Fainter half"
        style: points
        points:
          [[2.06, 0.44], [-0.16, 1.5], [-0.83, 0.8], [-1.87, 0.5], [-2.01, -0.66], [-0.34, -0.6], [1.96, 0.37], [-0.43, 0.79],
           [2.39, -0.76]]
---

## Plain-language summary
Stars in a cluster were born together, so they share distance and motion. If a star is really two stars very close together, Gaia's older data often failed to measure it, and it dropped out of the list of cluster members. The newest data split many of these pairs. We found ten pairs or stars that belong to four nearby clusters and that we can find in no earlier list.

## Introduction
Members of a cluster share one age, which makes them useful for testing how stars develop. Most modern member lists need a good Gaia parallax. We asked what this rule removed.

## Methods
We searched Gaia DR4 in nine clusters: the Hyades, Coma Berenices, Pleiades, Praesepe, Alpha Persei, IC 2602, IC 2391, Blanco 1 and NGC 2451A. A member must lie within 10 pc of the centre (on the sky, except for the Hyades), match the parallax, and move within 1.5 km/s of the cluster motion seen from that direction, with an allowance for errors. We repeated the search with the cluster motion turned to other angles. Counted to G 17, that gave about two chance members in all nine clusters together.

We then looked for each system in the DR3 member list of Hunt & Reffert 2024, and checked the absent ones in other lists and papers.

## Results
Gaia DR4 shows 3,071 member systems brighter than G 17. The DR3 list has 2,976 of them, or 97 percent. Of the 95 it lacks, 64 are double in DR4's tables or have two measured halves. Only 16 percent of the listed systems are. Adding the 95 raises the share of doubles from 15.8 to 17.4 percent, so the DR3 list undercounts them slightly.

Most of the 95 were already known as members from other lists. These ten were not:

| Cluster | Gaia DR4 number | G | Separation (arcsec) | Separation (au) | Parallax (mas) | Cluster (mas) | Speed from cluster (km/s) | X-ray source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coma Berenices | 4010139431596752896 | 12.60 and 13.73 | 0.41 | 36 | 11.66 ± 0.01 and 11.66 ± 0.03 | 11.64 | 0.67 | not covered |
| IC 2602 | 5251650374792768640 | 14.64 and 14.72 | 0.29 | 43 | 6.73 ± 0.07 and 6.76 ± 0.05 | 6.58 | 1.28 | 1eRASS J102225.7-642543 |
| IC 2391 | 5321209672232354816 | 13.35 and 13.80 | 0.52 | 79 | 6.51 ± 0.01 and 6.47 ± 0.02 | 6.60 | 0.36 | 1eRASS J083614.6-524134 |
| IC 2391 | 5322240597516707072 | 15.04 and 15.18 | 0.41 | 62 | 6.59 ± 0.02 and 6.63 ± 0.02 | 6.60 | 0.78 | 1eRASS J082435.0-514807 |
| IC 2391 | 5318565552929883776 | 15.36 and 15.43 | 0.22 | 34 | 6.02 ± 0.11 and 6.16 ± 0.08 | 6.60 | 0.40 | none |
| IC 2391 | 5321785919409562496 | 15.63 | not split |  | 7.21 ± 0.34 | 6.60 | 0.26 | none |
| IC 2391 | 5323701199947025024 | 15.87 and 16.04 | 0.37 | 55 | 6.73 ± 0.05 and 6.92 ± 0.03 | 6.60 | 0.47 | none |
| IC 2391 | 5318114787518582400 | 16.09 and 16.15 | 0.24 | 36 | 6.69 ± 0.03 and 6.61 ± 0.03 | 6.60 | 0.45 | 1eRASS J083920.9-532213 |
| NGC 2451A | 5587290146119654784 | 14.45 and 14.78 | 0.33 | 63 | 5.05 ± 0.02 and 4.88 ± 0.09 | 5.19 | 0.72 | 1eRASS J074803.1-364813 |
| NGC 2451A | 5587651988528706176 | 16.25 and 17.65 | 0.15 | 29 | 5.17 ± 0.40 and 4.74 ± 0.05 | 5.19 | 0.88 | none |

The speed is that of the average of the two halves. In each pair the halves move differently by 1 to 6 mas a year, as they should if they orbit each other.

Two facts were not used in the search and support membership. The stars with a colour lie near or slightly above the sequence of their cluster, as doubles should. Five of the nine in the area of eROSITA are X-ray sources, which is normal for young red dwarfs.

## Discussion
One more pair, Gaia DR4 5252568501361246208 in IC 2602, fits in parallax and is an X-ray source. Its average motion is 4.0 km/s from that of the cluster, so we call it only possible. We left out a star in IC 2391, Gaia DR4 5318113619285315840, because its radial velocity is 21 km/s off.

These pairs are useful because they could give masses of red dwarfs at a known young age. At these sizes an orbit takes a few centuries, but the yearly motion is large enough that images over some decades should show part of it. Their sizes of 30 to 80 au suit imaging with large telescopes.

## Limitations
- None has a radial velocity from Gaia, so membership rests on distance, motion, colour and X-rays. A spectrum could test it with the radial velocity and lithium.
- One or two of the ten could be chance members. The star in IC 2391 that DR4 does not split, and the one in NGC 2451A at 0.15 arcsec, have large parallax errors and are the weakest.
- Coma Berenices is not in the public eROSITA area.
- X-ray positions are good to a few arcsec, so they cannot say which half is the source.
