---
id: white-dwarf-pairs-missing-from-dr3-lists
name: "35 pairs of white dwarfs that older Gaia lists could not include"
batch_count: 35
short_description: "35 pairs of dead stars 108 to 194 parsecs away; older Gaia data had no good distance for both stars"
claim: "Gaia DR4 shows 35 pairs of white dwarfs, 0.66 to 4.6 arcsec apart (80 to 743 au on the sky) and 108 to 194 pc away, that we found in no earlier list of pairs. In each pair the two distances agree within 3 sigma and the two stars move together slowly enough to be bound, within the errors. In 26 pairs the colours of both stars are clearly those of white dwarfs; 9 are probable. About two of the pairs may be chance neighbours. DR3 gave no distance at all for one or both stars in 19 pairs. We also show that LP 367-160, listed in 2015 as one white dwarf 32 pc away, is two at 53 pc; SIMBAD already names two components."
claim_type: new discovery
status: candidate
kind: pairs of white dwarfs
uat:
- White dwarf stars
- Visual binary stars
- Trigonometric parallax
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 91.53450
  dec_deg: 37.28383
identifiers:
- J0606+3717
- Gaia DR4 3454075582059972736
- Gaia DR4 3454075582062556288
- J0746+1734
- Gaia DR4 668162740774715008
- Gaia DR4 668162740775965440
- J0304-0317
- Gaia DR4 5186479159484441472
- Gaia DR4 5186479159483974656
- J0729-0118
- Gaia DR4 3062210630058748800
- Gaia DR4 3062210634355403904
- J2353-2228
- Gaia DR4 2340849436512541312
- Gaia DR4 2340849436513286656
- J2303+0917
- Gaia DR4 2713967053836470784
- Gaia DR4 2713967058131098624
- J0939-2153
- Gaia DR4 5664826537871702656
- Gaia DR4 5664826533575942016
- J1351-4240
- Gaia DR4 6109026860376849920
- Gaia DR4 6109026864673836928
- J0026-4046
- Gaia DR4 4996893457587924608
- Gaia DR4 4996893461882939904
- J2209-1027
- Gaia DR4 2614048247467990528
- Gaia DR4 2614048251762881792
- J1307-8637
- Gaia DR4 5766135809837484416
- Gaia DR4 5766135814133236736
- J1448-5214
- Gaia DR4 5894927211757448064
- Gaia DR4 5894927211757447936
- J1440-1236
- Gaia DR4 6323711114199412096
- Gaia DR4 6323711114199411968
- J1538-1800
- Gaia DR4 6255143503211960448
- Gaia DR4 6255143507508177792
- J2103-5155
- Gaia DR4 6477022029118731904
- Gaia DR4 6477022033414439808
- J0941-1144
- Gaia DR4 5691692894043300608
- Gaia DR4 5691692898337201280
- J0606+2026
- Gaia DR4 3374861747872612608
- Gaia DR4 3374861816592088448
- J0034-0659
- Gaia DR4 2526528500581788928
- Gaia DR4 2526528500580640640
- J0511-7305
- Gaia DR4 4649873916993699456
- Gaia DR4 4649873916984077568
- J2144-0849
- Gaia DR4 2666242652848993536
- Gaia DR4 2666242652848278016
- J1003+2419
- Gaia DR4 642537106165519872
- Gaia DR4 642537110460695552
- J0105-7219
- Gaia DR4 4687488927092312576
- Gaia DR4 4687488931336596992
- J1646+7134
- Gaia DR4 1650427808683860736
- Gaia DR4 1650427808684755840
- J1308-0319
- Gaia DR4 3684378046367981824
- Gaia DR4 3684378046369979136
- J2155-1332
- Gaia DR4 6840533153221196416
- Gaia DR4 6840533153221196544
- J1032+1400
- Gaia DR4 3885767211746733952
- Gaia DR4 3885767207451501312
- J0942+2348
- Gaia DR4 641616544350077440
- Gaia DR4 641616544350077312
- J0439-0620
- Gaia DR4 3200098802749623424
- Gaia DR4 3200098807044516992
- J1223+6809
- Gaia DR4 1683229431701066112
- Gaia DR4 1683229435996090368
- J1921+2625
- Gaia DR4 2024081201728501760
- Gaia DR4 2024081201728501632
- J2245+7852
- Gaia DR4 2282617995037780736
- Gaia DR4 2282617990742526208
- J0758-7316
- Gaia DR4 5215058043671328384
- Gaia DR4 5215058039375448064
- J2329-6446
- Gaia DR4 6390288055089590144
- Gaia DR4 6390288055089590016
- J2122-2631
- Gaia DR4 6790972116843346048
- Gaia DR4 6790972116844763520
- J0354-4101
- Gaia DR4 4843149300727617664
- Gaia DR4 4843149300728332672
summary_rows:
- label: New pairs
  value: 35 (26 firm, 9 probable)
  dim: firm and probable refer to the white dwarf test
- label: Distances
  value: 108 to 194 pc
  dim: Gaia DR4, both stars together
- label: Separations
  value: 0.66 to 4.6 arcsec, 80 to 743 au
  dim: as seen on the sky
- label: Chance pairs expected
  value: about 2
  dim: mean of six runs with shifted positions (0 to 8)
reproduce:
  files:
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/pairs.csv
    label: The 35 new pairs, 6 known doubles and 6 doubtful pairs, with measured values
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/chart.csv
    label: The numbers in the chart
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/PROTOCOL.md
    label: Rules, written before the query, with later changes
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/get_sample.py
    label: Gets the DR4 sample
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/match_pairs.py
    label: Finds the pairs
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/chance_pairs.py
    label: Counts chance pairs
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/known_by_number.py
    label: Removes known pairs by Gaia number
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/known_by_position.py
    label: Removes known pairs by position
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/dr3pos.py
    label: Matches DR4 stars to DR3 by position
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/gaia_pair_tables.py
    label: Looks the pairs up in Gaia's own pair tables
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/other_lists.py
    label: Checks other lists
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/wider_members.py
    label: Looks for wider members
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/mass_test.py
    label: Compares published masses
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/measurements.py
    label: Groups, table and chart data
  - path: findings/code/white-dwarf-pairs-missing-from-dr3-lists/final_list.py
    label: Final list
  repo: null
  data_inputs: "Gaia DR4 and DR3 (Gaia@AIP); El-Badry et al. 2021; Shariat et al. 2025; white dwarf lists on VizieR; SIMBAD"
credit:
  observed_by: "ESA Gaia / DPAC"
  measured_by: "Gaia DPAC (distances, motions, colours)"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis. The use of the DR4 pseudocolour to tell white dwarfs from red dwarfs follows the Skydex page gaia-dr4-white-dwarfs-beside-brighter-stars. Six of the pairs are in Gaia's own table of resolved pairs, without a type"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC"
known_check:
  date: '2027-01-02'
  sources:
  - "El-Badry et al. 2021 (pairs) and Shariat et al. 2025 (triples and quadruples), by Gaia number and by position"
  - "Heintz et al. 2022, Andrews et al. 2015, Hartman & Lepine 2020, Jimenez-Esteban et al. 2018, O'Brien et al. 2024, by position"
  - "WDS within 20 arcsec and SIMBAD within 20 arcsec"
  - "Skydex: close-white-dwarf-pairs-euclid-gaia-dr4, j1946-2708 and all other files, by Gaia number"
  - "Gaia DR4 tables nss_resolved_pair and optical_pair; arXiv and Zenodo by topic"
  - "GitHub code search, by Gaia number"
  - "Not checked: ADS full text"
  result: "None of the 35 is listed as a pair in these sources, apart from six in Gaia's table of resolved pairs, which gives no type. Many of the single stars were known white dwarfs or candidates (Gentile Fusillo et al. 2021; Vincent et al. 2024). Six other pairs from the search were known doubles and are not counted: G 158-39, LP 649-15, LP 367-160, J0926+1321, J2032-0848 and J1005+3328."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/white-dwarf-pairs-missing-from-dr3-lists/chart.csv", "x": "abs_G", "y": ["pseudocolour"], "by": "group"}
    mode: "scatter"
    x_label: "Absolute G (fainter to the right)"
    y_label: "Gaia DR4 pseudocolour (bluer is higher)"
    series:
      - label: "Single white dwarfs"
        style: points
        points:
          [[14.16, 1.58], [10.94, 1.83], [14.82, 1.489], [13.14, 1.627], [12.86, 1.648], [13.32, 1.64], [15.12, 1.528], [13.28, 1.599],
           [12.14, 1.728], [11.23, 1.817], [12.96, 1.711], [14.19, 1.515], [14.02, 1.535], [12.42, 1.77], [13.13, 1.636], [11.27, 1.829],
           [14.41, 1.572], [15.23, 1.574], [13.6, 1.617], [11.37, 1.761], [13.38, 1.667], [12.73, 1.683], [11.67, 1.731], [12.45, 1.664],
           [10.79, 1.785], [12.7, 1.594], [12.86, 1.617], [12.85, 1.599], [12.6, 1.668], [13.16, 1.786], [10.92, 1.84], [12.44, 1.703],
           [11.78, 1.774], [12.47, 1.727], [14.19, 1.531], [13.65, 1.602], [13.93, 1.577], [14.98, 1.531], [12.43, 1.688], [13.17, 1.612],
           [14.21, 1.558], [14.85, 1.471], [14.17, 1.526], [10.93, 1.829], [13.11, 1.62], [11.7, 1.77], [12.92, 1.693], [14.08, 1.553],
           [14.29, 1.476], [13.55, 1.605], [11.82, 1.766], [13.13, 1.673], [12.4, 1.625], [13.47, 1.572], [11.25, 1.797], [12.37, 1.736],
           [13.72, 1.557], [13.16, 1.59], [13.48, 1.559], [13.71, 1.527], [14.89, 1.492], [13.64, 1.579], [14.58, 1.508], [12.46, 1.653],
           [11.44, 1.805], [13, 1.58], [12.98, 1.643], [14.34, 1.45], [14.29, 1.464], [13.16, 1.572], [11.67, 1.747], [12.85, 1.668],
           [12.92, 1.679], [13.07, 1.654], [13.19, 1.482], [10.97, 1.638], [13.19, 1.658], [14.92, 1.51], [13.13, 1.651], [12.18, 1.732],
           [14.72, 1.494], [11.85, 1.741], [13.44, 1.577], [13.11, 1.661], [11.17, 1.815], [14.14, 1.56], [13.73, 1.626], [12.46, 1.687],
           [13.19, 1.603], [12.26, 1.693], [14.89, 1.456], [13.55, 1.627], [14.72, 1.452], [14.04, 1.555], [14.54, 1.573], [11.44, 1.832],
           [13.49, 1.506], [12.02, 1.722], [12.11, 1.654], [10.97, 1.828], [14.77, 1.449], [11.43, 1.793], [12.66, 1.717], [14.38, 1.522],
           [11, 1.797], [14.43, 1.487], [10.78, 1.856], [14.61, 1.459], [13.91, 1.59], [13.41, 1.63], [12.88, 1.688], [12.68, 1.631],
           [13.18, 1.664], [10.96, 1.858], [14.03, 1.527], [13.65, 1.548], [11.7, 1.763], [12.18, 1.774], [14.11, 1.535], [13.57, 1.629],
           [13.48, 1.59], [12.85, 1.584], [14.79, 1.468], [14.37, 1.57], [13.23, 1.6], [13.07, 1.64], [12.14, 1.722], [13.02, 1.665],
           [15.03, 1.362], [12.49, 1.647], [14.08, 1.575], [13.06, 1.581], [13.65, 1.59], [11.65, 1.754], [15.19, 1.484], [13.57, 1.574],
           [14.46, 1.51], [14.89, 1.497], [11.63, 1.773], [13.8, 1.559], [12.5, 1.701], [13.86, 1.578], [13.21, 1.605], [11.92, 1.727],
           [11.7, 1.816], [12.87, 1.621], [11.25, 1.795], [14.58, 1.482], [12.37, 1.658], [14.59, 1.435], [14.23, 1.533], [12.13, 1.864],
           [13.17, 1.697], [14.8, 1.486], [11.87, 1.748], [12.76, 1.739], [13.51, 1.572], [12.59, 1.635], [11.44, 1.804], [12.12, 1.771],
           [13.6, 1.624], [13.89, 1.57], [14.8, 1.524], [14.18, 1.529], [11.89, 1.733], [14.28, 1.561], [13.73, 1.586], [12.52, 1.654],
           [11.63, 1.729], [14.29, 1.405], [12.96, 1.694], [15.4, 1.465], [14.12, 1.526], [14.63, 1.529], [12.24, 1.683], [14.82, 1.56],
           [13.66, 1.558], [12.31, 1.725], [11.56, 1.741], [13.65, 1.598], [14.2, 1.561], [14.3, 1.489], [14.86, 1.401], [14.6, 1.45],
           [13.66, 1.605], [11.95, 1.73], [11.96, 1.76], [13.68, 1.589], [15.06, 1.402], [13.28, 1.732], [12.34, 1.667], [13.02, 1.558],
           [12.92, 1.722], [13.36, 1.617], [15.08, 1.418], [14.95, 1.477], [12.46, 1.651], [12.34, 1.702], [14.56, 1.441], [13.6, 1.565],
           [12.49, 1.708], [13.27, 1.641], [13.81, 1.586], [13.61, 1.559], [14.96, 1.413], [13.24, 1.615], [13.01, 1.683], [13.85, 1.68],
           [11.53, 1.765], [13.61, 1.647], [15.28, 1.376], [14.08, 1.515], [13.57, 1.617], [13.29, 1.636], [13.31, 1.505], [14.28, 1.438],
           [14.03, 1.598], [11.55, 1.789], [14.64, 1.485], [12.36, 1.706], [10.57, 1.868], [13.71, 1.62], [15.17, 1.518], [11.81, 1.803],
           [12.6, 1.684], [13.66, 1.599], [14.51, 1.541], [11.6, 1.783], [12.48, 1.612], [14.69, 1.493], [13.3, 1.595], [13.19, 1.665],
           [12.88, 1.676], [14.69, 1.568], [11.92, 1.676], [14.03, 1.626], [13.76, 1.653], [11.06, 1.769], [12.18, 1.71], [13.13, 1.642],
           [13.39, 1.588], [12.35, 1.733], [11.77, 1.764], [12.38, 1.688], [12.98, 1.718], [12.13, 1.722], [12.29, 1.678], [14.13, 1.478],
           [14.27, 1.596], [12.37, 1.672], [11.84, 1.754], [14.96, 1.566], [13.26, 1.611], [12.83, 1.648], [14.03, 1.562], [14.53, 1.604],
           [15.02, 1.451], [14.38, 1.583], [13.24, 1.633], [12.57, 1.671], [12.96, 1.636], [13.65, 1.517], [15.05, 1.443], [11.87, 1.645],
           [11.61, 1.737], [13.67, 1.6], [15.04, 1.482], [14.76, 1.492], [13.18, 1.663], [13.11, 1.639], [13.42, 1.566], [12.92, 1.632],
           [12.73, 1.725], [14.79, 1.533], [13.3, 1.692], [14, 1.473], [13.14, 1.624], [13.31, 1.71], [14.72, 1.507], [13.24, 1.649],
           [10.91, 1.843], [12.74, 1.67], [14.47, 1.474], [11.42, 1.778], [14.2, 1.532], [14.97, 1.414], [13.32, 1.6], [13.71, 1.562],
           [12.49, 1.694], [13.92, 1.537], [13.27, 1.633], [12.73, 1.57], [13.56, 1.633], [14.07, 1.546], [13.18, 1.595], [13.24, 1.624],
           [14, 1.52], [13.14, 1.738], [14.68, 1.505], [13.38, 1.577], [11.91, 1.769], [13.56, 1.648], [13.04, 1.617], [14.19, 1.543],
           [11.2, 1.819], [12.66, 1.7], [13.89, 1.611], [12.85, 1.691], [12.72, 1.641], [13.36, 1.554], [13.71, 1.621], [13.21, 1.644],
           [14.54, 1.502], [12.37, 1.66], [13.81, 1.589], [14.08, 1.523], [13.9, 1.526], [12.17, 1.722], [12.52, 1.701], [14.01, 1.526]]
      - label: "Single red dwarfs"
        style: points
        points:
          [[11.26, 1.233], [12.72, 1.217], [12.23, 1.224], [12.28, 1.238], [10.57, 1.28], [13.38, 1.185], [11.54, 1.263], [11.99, 1.237],
           [11.96, 1.24], [14.45, 1.147], [10.56, 1.262], [11.31, 1.292], [10.66, 1.265], [11.6, 1.237], [14.52, 1.29], [14.81, 1.126],
           [11.2, 1.239], [12.14, 1.283], [11.79, 1.218], [13.89, 1.22], [14.37, 1.127], [11.15, 1.25], [13.43, 1.186], [11.16, 1.258],
           [12.37, 1.241], [11.19, 1.241], [11.62, 1.247], [12.89, 1.241], [11.13, 1.235], [11.22, 1.231], [12.08, 1.251], [13.43, 1.19],
           [11.64, 1.251], [10.97, 1.271], [11.08, 1.242], [11.9, 1.246], [11.13, 1.253], [12.44, 1.227], [10.8, 1.287], [11.16, 1.26],
           [14.58, 1.145], [12.25, 1.188], [10.68, 1.242], [11.24, 1.251], [10.6, 1.256], [11.65, 1.225], [10.88, 1.268], [10.56, 1.246],
           [10.69, 1.271], [11.06, 1.237], [11.33, 1.223], [11.23, 1.232], [12.17, 1.216], [12.54, 1.21], [13.62, 1.153], [12.92, 1.184],
           [12.95, 1.206], [11.1, 1.259], [13.17, 1.216], [13.24, 1.244], [12.35, 1.24], [12.64, 1.23], [10.99, 1.267], [11.47, 1.236],
           [12.11, 1.215], [12.35, 1.225], [14.26, 1.199], [11.59, 1.259], [11.11, 1.255], [12.39, 1.216], [11.33, 1.275], [12.71, 1.217],
           [13.01, 1.221], [11.36, 1.241], [10.93, 1.277], [11.13, 1.252], [11.52, 1.242], [11.3, 1.249], [10.51, 1.245], [13.61, 1.218],
           [11.05, 1.225], [11.96, 1.208], [10.91, 1.244], [13.71, 1.156], [11.9, 1.241], [12.46, 1.23], [10.76, 1.276], [11.73, 1.24],
           [10.76, 1.271], [13.56, 1.175], [12.84, 1.199], [12.67, 1.194], [12.11, 1.235], [10.92, 1.241], [12.78, 1.217], [10.84, 1.257],
           [10.57, 1.242], [12.77, 1.245], [11.15, 1.291], [11.35, 1.254], [13.69, 1.207], [12.62, 1.196], [11.38, 1.256], [10.64, 1.252],
           [11.16, 1.276], [13.78, 1.166], [11.94, 1.21], [12.96, 1.198], [10.51, 1.253], [10.67, 1.281], [12.96, 1.236], [12.58, 1.213],
           [15.8, 1.197], [13.3, 1.164], [15.09, 1.15], [10.87, 1.248], [11.14, 1.257], [13.86, 1.099], [11.03, 1.262], [14.1, 1.151],
           [14.22, 1.176], [11.28, 1.223], [11.34, 1.272], [11.82, 1.231], [12.14, 1.235], [12.22, 1.227], [10.56, 1.295], [14.42, 1.177],
           [10.69, 1.254], [10.59, 1.258], [10.59, 1.285], [13.25, 1.168], [13.29, 1.186], [12.78, 1.208], [11.02, 1.258], [12.7, 1.231],
           [10.98, 1.236], [11.42, 1.24], [14.12, 1.169], [11.69, 1.246], [11.99, 1.244], [15.72, 1.101], [12.04, 1.231], [10.73, 1.266],
           [13.9, 1.198], [10.81, 1.256], [14.79, 1.133], [11.92, 1.229], [11.24, 1.265], [10.7, 1.267], [14.16, 1.157], [11.32, 1.246],
           [14.56, 1.173], [11.82, 1.233], [11.6, 1.214], [11.86, 1.224], [13.78, 1.176], [11.7, 1.228], [11.32, 1.254], [13.03, 1.193],
           [13.54, 1.207], [12.33, 1.244], [14.08, 1.217], [12.16, 1.234], [12.17, 1.276], [10.58, 1.285], [12.6, 1.21], [14.48, 1.104],
           [13.95, 1.188], [13.52, 1.171], [10.98, 1.263], [10.9, 1.293], [11.38, 1.281], [11, 1.287], [10.77, 1.251], [12.64, 1.243],
           [10.86, 1.274], [12.44, 1.224], [12.4, 1.225], [12.95, 1.204], [11.6, 1.239], [13.7, 1.179], [12.38, 1.221], [10.6, 1.256],
           [12.53, 1.209], [14.13, 1.188], [10.81, 1.255], [11.04, 1.259], [12.21, 1.217], [11.07, 1.258], [12.49, 1.221], [11.09, 1.254],
           [13.3, 1.172], [11.39, 1.259], [11.09, 1.25], [13.45, 1.188], [10.64, 1.28], [11.99, 1.256], [12.9, 1.204], [10.57, 1.263]]
      - label: "Brighter star of a new pair"
        style: points
        points:
          [[13.88, 1.56], [12.59, 1.74], [13.72, 1.64], [14.92, 1.55], [13.31, 1.54], [13.73, 1.5], [15, 1.54], [14.33, 1.59],
           [12.53, 1.67], [11.21, 1.79], [14.41, 1.64], [14.18, 1.55], [14.14, 1.64], [14.59, 1.53], [12.78, 1.65], [13.84, 1.67],
           [13.64, 1.58], [11.47, 1.81], [14.34, 1.57], [11.78, 1.76], [13.32, 1.66], [14.37, 1.54], [14.2, 1.56], [13.26, 1.67],
           [13.55, 1.54], [13.73, 1.53], [14.94, 1.45], [15, 1.43], [14.75, 1.5], [14.56, 1.49], [14.32, 1.46]]
      - label: "Fainter star of a new pair"
        style: points
        points:
          [[15.66, 1.45], [13.15, 1.53], [14.46, 1.52], [14.6, 1.45], [14.36, 1.5], [14.84, 1.46], [14.75, 1.51], [14.97, 1.51],
           [14.71, 1.6], [13.61, 1.46], [14.65, 1.49], [14.75, 1.5], [14.7, 1.5], [14.26, 1.46], [14.63, 1.55], [14.48, 1.47],
           [13.45, 1.56], [12.17, 1.67], [14.29, 1.53], [13.81, 1.46], [13.33, 1.72], [14.77, 1.45], [15.03, 1.46], [13.76, 1.5],
           [14.48, 1.54], [13.71, 1.55], [14.67, 1.45], [15.64, 1.46], [15.33, 1.4], [14.96, 1.42], [14.65, 1.39]]
---

## Plain-language summary
A white dwarf is the small, dim core that a star like the Sun leaves behind. Some come in pairs. To list a pair, astronomers need a good distance for both stars, and older Gaia data often had it for only one. The fourth release fills that gap. We found 35 new pairs.

## Methods
We took DR4 stars within 200 pc that are as faint as white dwarfs and have the right colour, or no colour. We kept pairs up to 5 arcsec apart with the same distance and a slow enough relative motion. This gave 760 pairs after cuts on motion. The list of El-Badry et al. (2021) already has most of them.

Ground and Gaia colours often mix the light of two close stars. DR4 has a second colour, the pseudocolour, which comes from the position data of each star alone. Single red dwarfs of this brightness stay below 1.30. All stars in the pairs 0.75 arcsec or more apart are at 1.39 or higher, where white dwarfs are (chart). Four closer pairs rest mainly on the ordinary colour and count as probable.

Some stars have a new number in DR4. We therefore compared the pairs with older lists by position as well, which removed 13 known ones.

## Results

| Name | Group | Distance (pc) | Apart (arcsec) | Apart (au) | Absolute G | Gaia DR4, brighter star |
| --- | --- | --- | --- | --- | --- | --- |
| J0606+3717 | firm | 108 | 1.49 | 160 | 13.9 / 15.7 | 3454075582059972736 |
| J0746+1734 | firm | 120 | 0.75 | 90 | 12.6 / 13.2 | 668162740774715008 |
| J0304-0317 | firm | 126 | 1.36 | 172 | 13.7 / 14.5 | 5186479159484441472 |
| J0729-0118 | firm | 127 | 1.18 | 150 | 14.9 / 14.6 | 3062210630058748800 |
| J2353-2228 | firm | 128 | 0.97 | 125 | 13.3 / 14.4 | 2340849436512541312 |
| J2303+0917 | firm | 129 | 1.2 | 154 | 13.7 / 14.8 | 2713967053836470784 |
| J0939-2153 | firm | 133 | 1.02 | 136 | 15.0 / 14.8 | 5664826537871702656 |
| J1351-4240 | firm | 134 | 2.41 | 324 | 14.3 / 15.0 | 6109026860376849920 |
| J0026-4046 | firm | 141 | 1.16 | 164 | 12.5 / 14.7 | 4996893457587924608 |
| J2209-1027 | firm | 143 | 0.75 | 107 | 11.2 / 13.6 | 2614048247467990528 |
| J1307-8637 | firm | 148 | 1.16 | 172 | 14.4 / 14.7 | 5766135809837484416 |
| J1448-5214 | firm | 153 | 1.32 | 201 | 14.2 / 14.8 | 5894927211757448064 |
| J1440-1236 | firm | 153 | 4.59 | 702 | 14.1 / 14.7 | 6323711114199412096 |
| J1538-1800 | firm | 157 | 2.03 | 319 | 14.6 / 14.3 | 6255143503211960448 |
| J2103-5155 | firm | 159 | 2.04 | 323 | 12.8 / 14.6 | 6477022029118731904 |
| J0941-1144 | firm | 162 | 4.21 | 680 | 13.8 / 14.5 | 5691692894043300608 |
| J0606+2026 | firm | 162 | 4.58 | 743 | 13.6 / 13.4 | 3374861747872612608 |
| J0034-0659 | firm | 163 | 1.08 | 175 | 11.5 / 12.2 | 2526528500581788928 |
| J0511-7305 | firm | 167 | 0.88 | 148 | 14.3 / 14.3 | 4649873916993699456 |
| J2144-0849 | firm | 170 | 0.87 | 148 | 11.8 / 13.8 | 2666242652848993536 |
| J1003+2419 | firm | 170 | 0.78 | 132 | 13.3 / 13.3 | 642537106165519872 |
| J0105-7219 | firm | 172 | 1.37 | 236 | 14.4 / 14.8 | 4687488927092312576 |
| J1646+7134 | firm | 174 | 3.54 | 614 | 14.2 / 15.0 | 1650427808683860736 |
| J1308-0319 | firm | 177 | 2.23 | 395 | 13.3 / 13.8 | 3684378046367981824 |
| J2155-1332 | firm | 191 | 2.56 | 489 | 13.6 / 14.5 | 6840533153221196416 |
| J1032+1400 | firm | 194 | 1.84 | 356 | 13.7 / 13.7 | 3885767211746733952 |
| J0942+2348 | probable | 116 | 1.02 | 119 | 14.9 / 14.7 | 641616544350077440 |
| J0439-0620 | probable | 117 | 0.68 | 80 | 14.7 / 14.8 | 3200098802749623424 |
| J1223+6809 | probable | 124 | 1.82 | 225 | 15.0 / 15.6 | 1683229431701066112 |
| J1921+2625 | probable | 128 | 0.68 | 87 | 14.4 / 14.9 | 2024081201728501760 |
| J2245+7852 | probable | 135 | 0.94 | 126 | 14.8 / 15.3 | 2282617995037780736 |
| J0758-7316 | probable | 147 | 2.56 | 377 | 14.6 / 15.0 | 5215058043671328384 |
| J2329-6446 | probable | 170 | 0.86 | 147 | 14.3 / 14.7 | 6390288055089590144 |
| J2122-2631 | probable | 172 | 0.66 | 113 | 13.7 / 14.0 | 6790972116843346048 |
| J0354-4101 | probable | 178 | 0.72 | 129 | 14.5 / 14.5 | 4843149300727617664 |

Names use the position of the brighter star in the year 2000. Both Gaia numbers and all values are in `pairs.csv`.

**LP 367-160: two stars taken for one.** Limoges et al. (2015) listed this white dwarf at about 32 pc. They had no parallax and worked from its brightness. DR4 shows two almost equal white dwarfs, 1.08 arcsec apart, at 53 pc. Two stars together look brighter, so a single star seemed closer. DR2 already had a distance for one of them, and SIMBAD names two components, so we do not count it as new.

**Are published masses too low?** We expected blended pairs to look too light in catalogues that assume one star. The sign is as expected but weak. For pairs 0.8 to 1.5 arcsec apart the median mass is 0.54 Suns against 0.60 for single stars in Kilic et al. (2026), from 21 stars, and 0.58 against 0.61 in Swan et al. (2026), from 20. This includes known pairs.

## Limitations
- Gaia marks the astrometry of one or both stars as unreliable in 9 of the 35 pairs (column in `pairs.csv`). Their distances need extra care. 7 of the 35 pairs are linked by number in Gaia's own table `nss_multiplicity`, without a type. Both notes were added on 2027-01-02.
- Most of the stars have no spectrum, and we took none.
- About two pairs may be chance neighbours. Crowded fields, such as those of J0105-7219 and J0511-7305 in front of the Magellanic Clouds, need the most care.
- Six more pairs are marked doubtful in `pairs.csv` and not counted. ESA lists five of them as chance neighbours, and one has a poor fit.
- The cut on the pseudocolour was set after the query.
- The list is not complete: each star needs a parallax eight times its error.
