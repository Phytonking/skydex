---
id: red-dwarf-pairs-split-by-gaia-dr4
name: "420 close pairs of red dwarfs within 107 parsecs that Gaia DR4 splits"
batch_count: 420
short_description: "420 nearby red dwarfs turn out to have a close partner; 29 of these pairs have a third star or more"
claim: "Gaia DR4 gives both stars of 420 close pairs of low-mass stars their own distance and motion, 28 to 107 pc away and 0.16 to 1.14 arcsec apart (10 to 108 au on the sky). DR3 gave no distance for at least one star of each. In every pair the distances agree within 3 sigma and the relative motion allows an orbit. A separate test agrees: BP and RP take in both stars, and they show the extra light expected from the second (median ratio 0.96). About 3 chance pairs are expected before that test. We found none of the 420 in WDS or the other pair lists that we checked. Gaia's own table nss_multiplicity links 401 by number, without distance, type or orbit. 29 pairs have at least one wider member."
claim_type: new discovery
status: candidate
kind: close pairs of red dwarfs
uat:
- Low mass stars
- Visual binary stars
- Trigonometric parallax
- Solar neighborhood
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-02'
coords:
  ra_deg: 118.08998
  dec_deg: -57.45201
identifiers:
- Gaia DR4 5295291743615915776
- Gaia DR4 5295291743615915648
- Gaia DR4 3033134118088433024
- Gaia DR4 3033134118088432896
- Gaia DR4 1697488139007837312
- Gaia DR4 1697488143304155264
- Gaia DR4 2393137467885624704
- Gaia DR4 2393137467885624832
- Gaia DR4 3725667804664460672
- Gaia DR4 3725667804664460544
- Gaia DR4 2706200898267940480
- Gaia DR4 2706200898267940352
- Gaia DR4 5726110532872810752
- Gaia DR4 5726110532874133376
- Gaia DR4 2227934368348292352
- Gaia DR4 2227934368344898176
- Gaia DR4 5238165414425124864
- Gaia DR4 5238165414425124736
- Gaia DR4 6432549536855110016
- Gaia DR4 6432549536849364608
- Gaia DR4 2598534104039407744
- Gaia DR4 2598534108334889856
- Gaia DR4 3793073055767296128
- Gaia DR4 3793073055767296000
- Gaia DR4 6549824370485770112
- Gaia DR4 6549824374780768384
- Gaia DR4 2674666664265081984
- Gaia DR4 2674666664265081856
- Gaia DR4 2731801789569179264
- Gaia DR4 2731801789568583936
- Gaia DR4 6606528422808806912
- Gaia DR4 6606528422808378240
- Gaia DR4 489325074278151680
- Gaia DR4 489325078573106560
- Gaia DR4 2448404248059450624
- Gaia DR4 2448404248059450496
- Gaia DR4 6516623384234393728
- Gaia DR4 6516623384234393600
- Gaia DR4 6540497629960898304
- Gaia DR4 6540497629961727744
- Gaia DR4 6112935525432472064
- Gaia DR4 6112935525432471936
- Gaia DR4 5200551980609832192
- Gaia DR4 5200552358568228352
- Gaia DR4 6516926368404375168
- Gaia DR4 6516926368404375040
- Gaia DR4 6058025777340878976
- Gaia DR4 6058025777361644928
- Gaia DR4 2790883634570755968
- Gaia DR4 2790883634570196608
summary_rows:
- label: Pairs
  value: 420
  dim: 401 are linked by number in a Gaia DR4 table, 19 are not
- label: Distances
  value: 28 to 107 pc
  dim: 31 pairs are within 50 pc
- label: Separations
  value: 0.16 to 1.14 arcsec, 10 to 108 au
  dim: as seen on the sky
- label: Light of the second star
  value: 0.96 of the expected amount
  dim: median; 0.87 to 1.05 for the middle 68% (pairs outside 0.6 to 1.5 were left out)
- label: Chance pairs expected
  value: about 3
  dim: mean of six runs with shifted positions, before the light test
reproduce:
  files:
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/pairs.csv
    label: All 420 pairs with measured values
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/chart.csv
    label: The numbers in the chart
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/PROTOCOL.md
    label: Rules, written before matching, with later changes
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/match_pairs.py
    label: Finds pairs and counts chance pairs
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/gaia_tables.py
    label: Looks pairs up in Gaia's pair tables
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/dr3pos.py
    label: Matches DR4 stars to DR3 by position
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/known_pairs.py
    label: Removes pairs in earlier lists
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/wds_and_skydex.py
    label: Checks WDS and Skydex
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/light_test.py
    label: Tests for the light of the second star
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/simbad.py
    label: Checks SIMBAD
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/imaging_surveys.py
    label: Checks imaging surveys
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/robo_ao_test.py
    label: Tests the match with Robo-AO
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/paper_tables.py
    label: Checks tables in papers
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/gaia_flags.py
    label: Gets Gaia's flags and pair links
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/wider_members.py
    label: Looks for wider members
  - path: findings/code/red-dwarf-pairs-split-by-gaia-dr4/final_list.py
    label: Final list
  repo: null
  data_inputs: "Gaia DR4 and DR3 (Gaia@AIP); El-Badry et al. 2021; Shariat et al. 2025; WDS; SIMBAD; Lamman et al. 2020; Winters et al. 2019; tables of the speckle surveys named below"
credit:
  observed_by: "ESA Gaia / DPAC"
  measured_by: "Gaia DPAC (distances, motions, brightness), which also links 401 of the pairs in its table nss_multiplicity"
  found_by: "Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC"
known_check:
  date: '2027-01-02'
  sources:
  - "El-Badry et al. 2021 and Shariat et al. 2025, by Gaia number and by position"
  - "WDS, full file, within 10 arcsec; SIMBAD double stars within 12 arcsec"
  - "Robo-AO (Lamman et al. 2020) and Winters et al. 2019, by position"
  - "POKEMON I, II and IV, SOAR (Vrijmoet et al. 2022), Mason et al. 2018 and VLT/NaCo (arXiv:2302.03746), by position or Gaia number"
  - "Gaia DR4 tables nss_resolved_pair, optical_pair and nss_multiplicity; all Skydex files by Gaia number"
  - "Added after publication: exopo.st (Thompson et al. 2026, arXiv:2611.12841, with its Gaia DR4 sets) and OpenOrbit v2.4 (arXiv:2612.30798), by Gaia number"
  - "Not checked: ADS full text, GitHub, and papers that suspected a pair without splitting it"
  result: "None of the 420 is in the first five groups of lists, except that nss_multiplicity links 401 by number. In 82 of the 420 pairs, the automatic fits of exopo.st (December 2026) give at least one star a companion with a chance above 90%, which will often be the partner listed here. OpenOrbit has an orbit for one star in the 420 pairs. 4,929 other pairs from the search are in nss_resolved_pair and are not claimed. 2MASS J01460119-4545263 was named a possible binary from its spectrum (Bardalez Gagliuffi et al. 2014)."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/red-dwarf-pairs-split-by-gaia-dr4/chart.csv", "x": "expected", "y": ["seen"], "by": "group"}
    mode: "scatter"
    x_label: "Extra light expected from the second star"
    y_label: "Extra light seen in BP and RP"
    series:
      - label: "Pairs in the Gaia team table (control)"
        style: points
        points:
          [[0.129, 0.126], [0.075, 0.09], [0.146, 0.209], [0.359, 1.263], [0.914, 0.011], [0.494, 0.728], [0.014, 0.019], [0.311, 0.42],
           [0.588, 0.66], [0.899, 0.627], [0.055, 0.074], [0.963, 0.962], [0.932, 0.937], [0.054, 0.064], [0.294, 0.356], [0.966, 0.93],
           [0.052, 0.034], [0.797, 0.565], [0.425, 0.588], [0.998, 1.044], [0.909, 0.905], [0.833, 0.476], [0.953, 0.929], [0.152, 0.14],
           [0.943, 0.43], [0.122, 0.131], [0.035, 0.029], [0.884, 0.846], [0.519, 0.381], [0.041, 0.032], [0.596, 0.486], [0.239, 0.192],
           [0.283, 0.266], [0.891, 0.087], [0.517, 0.456], [0.695, 0.703], [0.982, 0.461], [0.443, 0.436], [0.708, 0.438], [0.674, 0.711],
           [0.964, 0.308], [0.315, 0.332], [0.967, 0.675], [0.816, 0.824], [0.034, 0.036], [0.139, 0.131], [0.359, 0.33], [0.876, 1.101],
           [0.134, 0.136], [0.509, 0.538], [0.025, 0.028], [0.575, 0.034], [0.679, 0.621], [0.096, 0.101], [0.173, 0.139], [0.383, 0.399],
           [0.932, 0.926], [0.242, 0.311], [0.061, 0.049], [0.591, 0.634], [0.105, 0.118], [0.115, 0.083], [0.061, 0.046], [0.139, 0.151],
           [0.035, 0.051], [0.449, 0.26], [0.384, 0.38], [0.493, 0.583], [0.318, 0.228], [0.595, 0.378], [0.862, 0.876], [0.395, 0.427],
           [0.757, 0.485], [0.916, 0.452], [0.799, 0.954], [0.516, 0.682], [0.038, 0.054], [0.804, 0.813], [0.946, 0.056], [0.904, 0.897],
           [0.245, 0.314], [0.133, 0.024], [0.167, 0.224], [0.248, 0.189], [0.319, 0.464], [0.673, 0.426], [0.636, 0.317], [0.681, 0.679],
           [0.671, 0.454], [0.85, 0.848], [0.148, 0.129], [0.625, 0.654], [0.422, 0.457], [0.044, 0.045], [0.941, 0.607], [0.2, 0.239],
           [0.843, 0.311], [0.574, 0.057], [0.261, 0.277], [0.026, 0.031], [0.808, 0.002], [0.983, 0.042], [0.576, 0.558], [0.396, 0.374],
           [0.337, 0.281], [0.686, 0.715], [0.334, 0.38], [0.148, 0.144], [0.973, 1.286], [0.034, 0.04], [0.911, 0.598], [0.626, 0.662],
           [0.881, 0.904], [0.024, 0.01], [0.021, 0.024], [0.241, 0.29], [0.684, 0.105], [0.944, 0.977], [0.066, 0.068], [0.726, 0.72],
           [0.404, 0.407], [0.87, 0.416], [0.547, 0.626], [0.804, 0.24], [0.851, 0.61], [0.008, 0.009], [0.398, 0.27], [0.053, 0.033],
           [0.188, 0.192], [1, 0.966], [0.037, 0.028], [0.398, 0.46], [0.954, 0.775], [0.141, 0.09], [0.052, 0.035], [0.745, 0.21],
           [0.048, 0.069], [0.042, 0.033], [0.731, 0.846], [0.323, 0.31], [0.38, 0.453], [0.276, 0.258], [0.781, 0.141], [0.446, 0.42],
           [0.03, 0.028], [0.678, 0.225], [0.813, 0.803], [0.992, 0.413], [0.312, 0.236], [0.15, 0.174], [0.633, 0.659], [0.834, 0.882],
           [0.873, 0.273], [0.514, 0.151], [0.632, 0.638], [0.149, 0.111], [0.913, 0.911], [0.629, 0.667], [0.279, 0.344], [0.366, 0.568],
           [0.795, 0.86], [0.571, 0.7], [0.077, 0.109], [0.898, 0.724], [0.304, 0.342], [0.175, 0.114], [0.987, 0.993], [0.41, 0.393],
           [0.966, 0.954], [0.771, 0.779], [0.812, 0.522], [0.071, 0.055], [0.72, 0.728], [0.32, 0.325], [0.23, 0.261], [0.723, 0.698],
           [0.09, 0.108], [0.823, 0.785], [0.471, 0.475], [0.051, 0.031], [0.883, 0.785], [0.294, 0.363], [0.805, 0.798], [0.397, 0.381],
           [0.889, 0.122], [0.766, 0.214], [0.506, 0.443], [0.423, 0.479], [0.299, 0.275], [0.922, 0.371], [0.107, 0.105], [0.977, 0.583],
           [0.074, 0.081], [0.949, 1.002], [0.849, 0.878], [0.837, 0.84], [0.552, 0.411], [0.371, 0.407], [0.912, 0.906], [0.394, 0.361],
           [0.944, 0.074], [0.826, 0.931], [0.494, 0.461], [0.164, 0.093], [0.159, 0.161], [0.383, 0.384], [0.722, 0.7], [0.552, 0.01],
           [0.973, 0.921], [0.691, 0.713], [0.872, 0.88], [0.763, 0.79], [0.868, 0.473], [0.413, 0.379], [0.539, 0.066], [0.925, 0.93],
           [0.631, 0.663], [0.199, 0.204], [0.564, 0.539], [0.185, 0.154], [0.296, 0.223], [0.396, 0.178], [0.401, 0.341], [0.741, 0.491],
           [0.812, 0.864], [0.017, 0.01], [0.533, 0.524], [0.345, 0.352], [0.739, 0.581], [0.046, 0.042], [0.041, 0.033], [0.864, 0.494],
           [0.781, 0.857], [0.047, 0.041], [0.2, 0.231], [0.912, 0.545], [0.07, 0.045], [0.616, 0.417], [0.691, 0.708], [0.411, 0.47],
           [0.554, 0.258], [0.216, 0.188], [0.12, 0.115], [0.307, 0.258], [0.403, 0.473], [0.495, 0.529], [0.198, 0.191], [0.955, 0.952],
           [0.728, 0.729], [0.852, 0.895], [0.216, 0.237], [0.141, 0.155], [0.909, 0.792], [0.947, 0.657], [0.942, 0.944], [0.524, 0.582],
           [0.971, 0.899], [0.871, 0.876], [0.241, 0.218], [0.029, 0.037], [0.774, 0.723], [0.598, 0.41], [0.982, 0.945], [0.123, 0.122],
           [0.188, 0.158], [0.822, 0.622], [0.931, 0.928], [0.261, 0.258], [0.294, 0.191], [0.984, 0.46], [0.109, 0.083], [0.729, 0.755],
           [0.676, 0.723], [0.125, 0.121], [0.957, 0.926], [0.333, 0.308], [0.467, 0.462], [0.704, 0.692], [0.976, 0.944], [0.074, 0.094],
           [0.675, 1.124], [0.854, 0.65], [0.79, 0.483], [0.334, 0.314], [0.077, 0.037], [0.049, 0.041], [0.987, 0.975], [0.958, 0.566],
           [0.918, 0.605], [0.225, 0.244], [0.921, 0.927], [0.268, 0.27], [0.214, 0.229], [0.154, 0.161], [0.04, 0.028], [0.026, 0.016],
           [0.99, 0.992], [0.005, 0.002], [0.434, 0.443], [0.576, 0.599], [0.416, 0.46], [0.141, 0.121], [0.502, 0.496], [0.024, 0.019],
           [0.162, 0.092], [0.229, 0.225], [0.212, 0.316], [0.112, 0.08], [0.998, 0.918], [0.367, 0.376], [0.985, 0.909], [0.302, 0.362],
           [0.854, 0.627], [0.488, 0.491], [0.847, 0.843], [0.278, 0.183], [0.271, 0.291], [0.034, 0.025], [0.9, 0.087], [0.187, 0.216],
           [0.133, 0.152], [0.931, 0.502], [0.399, 0.401], [0.519, 0.551], [0.841, 0.622], [0.525, 0.588], [0.217, 0.142]]
      - label: "New pairs"
        style: points
        points:
          [[0.284, 0.268], [0.201, 0.186], [0.27, 0.257], [0.337, 0.292], [0.31, 0.291], [0.34, 0.341], [0.208, 0.173], [0.183, 0.164],
           [0.314, 0.317], [0.081, 0.076], [0.03, 0.03], [0.086, 0.077], [0.273, 0.26], [0.119, 0.142], [0.043, 0.039], [0.781, 0.645],
           [0.146, 0.14], [0.123, 0.116], [0.533, 0.589], [0.576, 0.493], [0.352, 0.312], [0.451, 0.422], [0.048, 0.048], [0.206, 0.195],
           [0.675, 0.487], [0.23, 0.279], [0.102, 0.096], [0.044, 0.044], [0.359, 0.367], [0.506, 0.61], [0.964, 0.985], [0.304, 0.317],
           [0.696, 0.658], [0.138, 0.128], [0.754, 0.76], [0.062, 0.044], [0.044, 0.035], [0.649, 0.423], [0.052, 0.054], [0.8, 0.772],
           [0.238, 0.238], [0.4, 0.402], [0.783, 0.775], [0.18, 0.166], [0.399, 0.366], [0.438, 0.466], [0.104, 0.125], [0.267, 0.261],
           [0.036, 0.034], [0.932, 0.755], [0.206, 0.236], [0.189, 0.242], [0.457, 0.621], [0.065, 0.058], [0.49, 0.482], [0.146, 0.153],
           [0.363, 0.445], [0.796, 0.56], [0.131, 0.164], [0.522, 0.507], [0.875, 0.807], [0.772, 0.772], [0.114, 0.108], [0.717, 0.639],
           [0.043, 0.04], [0.228, 0.185], [0.123, 0.087], [0.452, 0.378], [0.14, 0.121], [0.443, 0.427], [0.775, 0.691], [0.7, 0.667],
           [0.223, 0.21], [0.164, 0.211], [0.215, 0.198], [0.03, 0.029], [0.098, 0.097], [0.123, 0.116], [0.711, 0.679], [0.103, 0.085],
           [0.436, 0.389], [0.484, 0.471], [0.158, 0.168], [0.148, 0.119], [0.9, 1.137], [0.204, 0.224], [0.5, 0.502], [0.135, 0.186],
           [0.139, 0.128], [0.061, 0.055], [0.121, 0.11], [0.728, 0.676], [0.42, 0.392], [0.168, 0.152], [0.422, 0.454], [0.662, 0.627],
           [0.436, 0.384], [0.499, 0.532], [0.315, 0.284], [0.063, 0.048], [0.098, 0.098], [0.064, 0.067], [0.245, 0.228], [0.052, 0.047],
           [0.6, 0.582], [0.114, 0.099], [0.409, 0.315], [0.384, 0.385], [0.286, 0.194], [0.888, 0.813], [0.202, 0.193], [0.095, 0.105],
           [0.547, 0.552], [0.136, 0.117], [0.307, 0.301], [0.285, 0.334], [0.987, 0.604], [0.36, 0.304], [0.544, 0.533], [0.207, 0.221],
           [0.834, 0.912], [0.477, 0.306], [0.795, 0.818], [0.189, 0.177], [0.76, 0.726], [0.889, 0.81], [0.65, 0.669], [0.145, 0.13],
           [0.33, 0.263], [0.244, 0.151], [0.382, 0.307], [0.915, 0.732], [0.213, 0.245], [0.079, 0.105], [0.582, 0.595], [0.321, 0.262],
           [0.224, 0.21], [0.78, 0.716], [0.313, 0.294], [0.034, 0.026], [0.39, 0.325], [0.514, 0.513], [0.917, 0.865], [0.069, 0.068],
           [0.173, 0.17], [0.405, 0.386], [0.593, 0.535], [0.124, 0.094], [0.179, 0.184], [0.077, 0.073], [0.329, 0.308], [0.45, 0.375],
           [0.225, 0.215], [0.52, 0.528], [0.82, 1.095], [0.391, 0.298], [0.237, 0.255], [0.233, 0.243], [0.144, 0.114], [0.178, 0.165],
           [0.244, 0.169], [0.031, 0.028], [0.917, 0.923], [0.821, 0.844], [0.133, 0.161], [0.134, 0.143], [0.905, 0.779], [0.044, 0.051],
           [0.157, 0.152], [0.465, 0.456], [0.923, 0.709], [0.181, 0.142], [0.734, 0.673], [0.72, 0.618], [0.635, 0.665], [0.505, 0.378],
           [0.372, 0.374], [0.703, 0.703], [0.146, 0.139], [0.374, 0.316], [0.296, 0.349], [0.112, 0.103], [0.807, 0.817], [0.146, 0.143],
           [0.647, 0.682], [0.842, 0.783], [0.197, 0.192], [0.175, 0.156], [0.291, 0.27], [0.212, 0.208], [0.076, 0.068], [0.085, 0.087],
           [0.953, 0.984], [0.247, 0.218], [0.571, 0.572], [0.665, 0.568], [0.394, 0.366], [0.103, 0.102], [0.434, 0.457], [0.516, 0.517],
           [0.942, 0.909], [0.443, 0.435], [0.932, 0.912], [0.41, 0.396], [0.825, 0.646], [0.08, 0.07], [0.929, 0.953], [0.589, 0.627],
           [0.117, 0.131], [0.456, 0.453], [0.132, 0.115], [0.693, 0.801], [0.167, 0.19], [0.75, 0.783], [0.595, 0.665], [0.869, 0.876],
           [0.508, 0.486], [0.185, 0.168], [0.235, 0.243], [0.346, 0.359], [0.844, 0.807], [0.679, 0.795], [0.218, 0.203], [0.07, 0.064],
           [0.152, 0.143], [0.605, 0.554], [0.14, 0.132], [0.278, 0.299], [0.429, 0.43], [0.075, 0.077], [0.236, 0.218], [0.096, 0.125],
           [0.769, 0.795], [0.834, 0.79], [0.046, 0.055], [0.9, 0.577], [0.695, 0.617], [0.752, 0.677], [0.141, 0.181], [0.349, 0.31],
           [0.624, 0.487], [0.386, 0.401], [0.969, 1.002], [0.378, 0.341], [0.113, 0.102], [0.769, 0.782], [0.502, 0.478], [0.886, 0.937],
           [0.819, 0.736], [0.095, 0.085], [0.914, 0.946], [0.075, 0.072], [0.042, 0.049], [0.033, 0.036], [0.369, 0.357], [0.116, 0.132],
           [0.366, 0.344], [0.264, 0.231], [0.204, 0.206], [0.158, 0.134], [0.602, 0.595], [0.099, 0.09], [0.185, 0.17], [0.452, 0.455],
           [0.889, 0.901], [0.456, 0.448], [0.043, 0.037], [0.106, 0.107], [0.599, 0.586], [0.978, 0.818], [0.337, 0.332], [0.713, 0.534],
           [0.136, 0.131], [0.9, 0.877], [0.655, 0.652], [0.398, 0.352], [0.28, 0.266], [0.076, 0.072], [0.661, 0.681], [0.113, 0.111],
           [0.24, 0.242], [0.837, 0.693], [0.14, 0.121], [0.958, 1.019], [0.575, 0.613], [0.646, 0.527], [0.468, 0.551], [0.864, 0.849],
           [0.332, 0.302], [0.927, 0.947], [0.562, 0.567], [0.179, 0.194], [0.04, 0.042], [0.715, 0.74], [0.04, 0.035], [0.337, 0.36],
           [0.208, 0.203], [0.107, 0.089], [0.64, 0.665], [0.402, 0.362], [0.49, 0.458], [0.101, 0.099], [0.857, 0.888], [0.916, 0.903],
           [0.989, 0.935], [0.389, 0.281], [0.155, 0.154], [0.096, 0.08], [0.514, 0.465], [0.047, 0.047], [0.314, 0.287], [0.629, 0.559],
           [0.209, 0.194], [0.032, 0.035], [0.918, 0.854], [0.78, 0.813], [0.205, 0.186], [0.672, 0.645], [0.871, 0.876], [0.679, 0.447],
           [0.702, 0.685], [0.262, 0.239], [0.391, 0.401], [0.43, 0.453], [0.63, 0.623], [0.312, 0.299], [0.318, 0.341], [0.981, 0.793],
           [0.117, 0.12], [0.072, 0.077], [0.251, 0.216], [0.335, 0.311], [0.796, 0.541], [0.076, 0.088], [0.871, 0.873], [0.883, 0.897],
           [0.657, 0.614], [0.236, 0.264], [0.405, 0.408], [0.593, 0.594], [0.942, 0.982], [0.704, 0.718], [0.115, 0.116], [0.842, 0.938],
           [0.159, 0.161], [0.259, 0.213], [0.338, 0.325], [0.195, 0.179], [0.88, 0.586], [0.927, 0.918], [0.244, 0.248], [0.61, 0.559],
           [0.564, 0.595], [0.351, 0.332], [0.315, 0.307], [0.484, 0.502], [0.522, 0.466], [0.85, 0.824], [0.276, 0.236], [0.238, 0.219],
           [0.287, 0.302], [0.403, 0.383], [0.618, 0.611], [0.414, 0.367], [0.532, 0.535], [0.791, 0.789], [0.243, 0.207], [0.925, 0.896],
           [0.182, 0.195], [0.892, 0.713], [0.168, 0.204], [0.709, 0.683], [0.182, 0.173], [0.061, 0.064], [0.386, 0.379], [0.801, 0.847],
           [0.136, 0.135], [0.251, 0.229], [0.499, 0.481], [0.116, 0.107], [0.277, 0.271], [0.456, 0.51], [0.173, 0.167], [0.276, 0.259],
           [0.592, 0.61], [0.75, 0.793], [0.934, 0.854], [0.147, 0.137], [0.082, 0.07], [0.58, 0.579], [0.681, 0.657], [0.543, 0.575],
           [0.385, 0.375], [0.567, 0.604], [0.158, 0.157], [0.095, 0.1], [0.538, 0.468], [0.919, 0.953], [0.101, 0.084], [0.611, 0.572],
           [0.827, 0.818], [0.63, 0.643], [0.438, 0.437], [0.258, 0.239], [0.743, 0.745], [0.235, 0.236], [0.775, 0.704], [0.6, 0.531],
           [0.823, 0.847], [0.485, 0.465], [0.704, 0.71], [0.339, 0.335], [0.102, 0.092], [0.43, 0.438], [0.035, 0.031], [0.647, 0.63],
           [0.117, 0.119], [0.896, 0.891], [0.11, 0.107], [0.271, 0.254]]
---

## Plain-language summary
Red dwarfs are the smallest and most common stars. Many have a partner so close that the two look like one star from the ground. Gaia's fourth release can tell the two apart and measure each one. We found 420 such pairs within 350 light-years that are in no list of double stars that we checked.

## Methods
We took DR4 stars with good distances out to 107 pc. We looked for two stars with the same distance and a slow relative motion, at most 1.5 arcsec apart. We removed pairs in earlier lists and in the Gaia team's table of resolved pairs. Some stars got a new number in DR4, so we compared with DR3 by position.

Gaia's own reliability flag had to be clear for both stars.

**The light test.** Gaia's G brightness belongs to one star, but its BP and RP detectors blur stars this close into one. So BP and RP should hold extra light, and the brightness of the second star tells how much. Each new pair shows 0.6 to 1.5 times the expected amount (chart). One star entered twice by mistake would show none. Most pairs from the Gaia team's table behave the same way.

## Results
All 420 pairs are in `pairs.csv`. These are the 25 nearest:

| Name | SIMBAD name | Distance (pc) | Apart (arcsec) | Apart (au) | Absolute G | Gaia DR4, brighter star |
| --- | --- | --- | --- | --- | --- | --- |
| J0752-5727 | RX J0752.3-5727 | 28 | 0.34 | 10 | 9.8 / 11.2 | 5295291743615915776 |
| J0717-1227 | LP  722-17 | 30 | 0.39 | 12 | 10.0 / 11.8 | 3033134118088433024 |
| J1542+7345 | 2MASS J15424252+7345292 | 32 | 0.59 | 19 | 10.1 / 11.5 | 1697488139007837312 |
| J2327-1901 | LEHPM 5840 | 33 | 1.01 | 33 | 9.6 / 10.8 | 2393137467885624704 |
| J1337+0908 | PM J13372+0908 | 34 | 0.37 | 12 | 9.6 / 10.8 | 3725667804664460672 |
| J2240+0532 | LSPM J2240+0532 | 34 | 0.57 | 19 | 13.1 / 14.3 | 2706200898267940480 |
| J0802-1305 | LP  724-16 | 34 | 0.5 | 17 | 9.6 / 11.3 | 5726110532872810752 |
| J2340+7226 | Gaia DR3 2227934368348292352 | 35 | 0.87 | 30 | 11.4 / 13.2 | 2227934368348292352 |
| J1058-6708 | 2MASS J10581073-6708207 | 36 | 0.47 | 17 | 13.0 / 14.3 | 5238165414425124864 |
| J1801-7000 | SCR J1801-7000 | 37 | 0.75 | 28 | 10.1 / 12.8 | 6432549536855110016 |
| J2239-1235 | G 156-35 | 37 | 0.81 | 30 | 10.6 / 14.4 | 2598534104039407744 |
| J1144-0144 | PM J11440-0144 | 38 | 0.46 | 18 | 8.2 / 10.9 | 3793073055767296128 |
| J2310-3802 | LEHPM 5562 | 39 | 0.8 | 31 | 9.4 / 10.8 | 6549824370485770112 |
| J2143-0147 | PM J21432-0147 | 41 | 0.49 | 20 | 9.8 / 12.1 | 2674666664265081984 |
| J2237+1318 | LP  520-45 | 42 | 1.01 | 43 | 9.7 / 13.2 | 2731801789569179264 |
| J2301-2849 | - | 44 | 0.93 | 41 | 12.3 / 12.6 | 6606528422808806912 |
| J0419+6608 | PM J04194+6608 | 44 | 0.62 | 28 | 8.6 / 10.7 | 489325074278151680 |
| J0006-0232 | LP  644-39 | 44 | 0.83 | 37 | 10.1 / 12.4 | 2448404248059450624 |
| J2250-4548 | L  358-12 | 45 | 0.45 | 20 | 9.6 / 10.3 | 6516623384234393728 |
| J2258-4531 | Gaia DR3 6540497629960898304 | 46 | 0.93 | 43 | 11.2 / 11.8 | 6540497629960898304 |
| J1335-4137 | - | 46 | 0.88 | 41 | 10.0 / 11.2 | 6112935525432472064 |
| J1102-7923 | Gaia DR3 5200551980609832192 | 46 | 0.92 | 42 | 10.5 / 11.4 | 5200551980609832192 |
| J2235-4952 | 2MASS J22352261-4952413 | 46 | 0.92 | 43 | 8.3 / 11.6 | 6516926368404375168 |
| J1226-6045 | Gaia DR3 6058025777340878976 | 47 | 0.8 | 37 | 9.5 / 11.2 | 6058025777340878976 |
| J0110+2204 | LP  350-66 | 47 | 0.98 | 46 | 10.2 / 10.6 | 2790883634570755968 |

Names use the position of the brighter star in the year 2000.

- 29 pairs have one or more stars farther out with the same distance and motion, so they are triples or larger. In 14 of them the wider star was already in a list of pairs. Shifted positions gave 0 or 1 chance matches.
- In 18 pairs the fainter star has an absolute G above 14.3, near type M7 or later.
- SIMBAD has no entry for 150 of the pairs.

## Limitations
- Gaia already links 401 of the pairs by number. What is new here is the distances and motions read as a pair, the light test, and the check against earlier lists.
- We have no spectra and no images. Star types are not given.
- The limits of the light test and the reliability cut were added after the first match. Of the other pairs, 297 pass the light test but have a reliability flag, and 342 do not pass it. Some of those may be real.
- A pair can be known from a paper that is not in WDS. Few of these stars were ever studied one by one.
- The list is not complete, mostly because of these cuts.
