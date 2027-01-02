---
id: vizier-position-pair-blocks
name: "Two Positions in One Row That Do Not Match in Five VizieR Tables: Exchanged Column Names for 4,310 Stars and 700 Faulty Rows in Four Others"
short_description: "Rows whose equatorial and galactic positions are not the same place"
claim: "In five tables served by VizieR, 5,004 rows read by column name give an equatorial and a galactic position that are not the same place. In J/ApJS/103/433 the names GLON and GLAT are exchanged: the numbers are good, and 4,304 rows read wrongly by name. V/81 places on 320 rows the galactic coordinates of a star 2 to 17 rows further down, and its distance column follows that star's V magnitude. J/AJ/153/252 gives on 273 rows the galactic coordinates of another row's position. In J/A+A/308/573, 65 of rows 2 to 71 differ by 0.1 to 2 degrees from the positions that the IRAS names and columns give. In J/MNRAS/473/849 the right ascension of 42 rows is in hours under a degree heading. Right values follow from the other position in the same row."
claim_type: audit
kind: literature-correction
batch_count: 5004
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "Galactic coordinate system"
  - "Astrometry"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-02"
identifiers:
  - "VizieR J/ApJS/103/433"
  - "VizieR V/81"
  - "VizieR J/A+A/308/573"
  - "1996ApJS..103..433B"
  - "1991AJ....101.2229L"
  - "1996A&A...308..573M"
  - "VizieR J/AJ/153/252"
  - "VizieR J/MNRAS/473/849"
  - "2017AJ....153..252L"
  - "2018MNRAS.473..849D"
summary_rows:
  - label: "J/ApJS/103/433, table3"
    value: "two column names exchanged"
    dim: "4,310 stars; 4,309 fit with GLON and GLAT exchanged, 6 fit as labelled"
  - label: "V/81, catalog"
    value: "320 rows displaced"
    dim: "pair of a star 2 to 17 rows down; 320 of 320 listed distances follow its V magnitude"
  - label: "J/A+A/308/573, table1"
    value: "65 rows, up to 2 deg"
    dim: "rows 2 to 71; rows 72 to 163 agree to 0.02 deg"
  - label: "J/AJ/153/252, table2"
    value: "273 rows displaced"
    dim: "galactic pair is the position of another row, on all 273"
  - label: "J/MNRAS/473/849, table1"
    value: "42 rows in hours"
    dim: "right ascension under a degree heading; 42 of 42 match Schmeja et al. 2014 in hours"
reproduce:
  command: "python3 findings/code/vizier-position-pair-blocks/check.py"
  files:
    - path: findings/code/vizier-position-pair-blocks/rows.csv
      label: "All rows of three tables: position, the two galactic columns as labelled, V, Mv and distance for V/81"
    - path: findings/code/vizier-position-pair-blocks/rows_run2.csv
      label: "All rows of J/AJ/153/252 and J/MNRAS/473/849, same columns"
    - path: findings/code/vizier-position-pair-blocks/check.py
      label: "Recomputes the counts and writes right_values.csv and chart.csv (Python standard library)"
    - path: findings/code/vizier-position-pair-blocks/right_values.csv
      label: "Right values for the affected rows, and right distances for V/81"
    - path: findings/code/vizier-position-pair-blocks/paper3_rows.csv
      label: "Names, longitude and latitude of the sample rows in paper III of the horizontal-branch series"
    - path: findings/code/vizier-position-pair-blocks/simbad_rows.csv
      label: "SIMBAD positions and their references for 20 Be stars and the 42 clusters, as answered on 2027-01-02"
    - path: findings/code/vizier-position-pair-blocks/mwsc_source.csv
      label: "The 42 clusters in J/A+A/568/A51 (Schmeja et al. 2014), right ascension in hours"
    - path: findings/code/vizier-position-pair-blocks/tables_compared.csv
      label: "The tables compared and the rows compared in each"
    - path: findings/code/vizier-position-pair-blocks/tables_listed.csv
      label: "The list of 734 tables, with the reason for each table not compared"
    - path: findings/code/vizier-position-pair-blocks/controls.csv
      label: "Planted blocks found and asked for, as the runs printed them"
    - path: findings/code/vizier-position-pair-blocks/chart.csv
      label: "Distance between the galactic pair and the row's own position, sampled rows"
  data_inputs: "table3.dat of J/ApJS/103/433, catalog.dat of V/81, table1.dat of J/A+A/308/573, table2.dat of J/AJ/153/252, table1.dat of J/MNRAS/473/849 and catalog.dat of J/A+A/568/A51, with ReadMe files, from the China-VO copy of the CDS archive, read 2027-01-02; VizieR column descriptions and single-row queries at the IDIA mirror; VizieR query at the China-VO mirror for J/ApJS/103/433; SIMBAD (IDIA mirror and CfA); arXiv sources of astro-ph/0610282, 1609.08449 and 1707.00744"
credit:
  observed_by: "T. C. Beers and colleagues; P. K. Lu; S. Molinari, J. Labadie-Bartz, S. Dib and colleagues"
  measured_by: "The same authors; files prepared with the Astronomical Data Center and the CDS"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "VizieR J/ApJS/103/433, V/81, J/A+A/308/573, J/AJ/153/252, J/MNRAS/473/849"
  release: "As served on 2027-01-02"
  usage_rules: "Public catalogues, CDS."
known_check:
  date: "2027-01-02"
  sources:
    - "ReadMe files of the five catalogues"
    - "Skydex findings"
    - "Zenodo, arXiv and Crossref searches"
    - "NASA ADS through SciX"
  result: "We found no report of these five faults. The ReadMe files give no note of them. ADS (2027-01-02) showed no erratum to these tables, and its full-text searches of citing papers showed no title about such a fault; it does not cover every remark in every paper. Paper III of the horizontal-branch series prints right values for the same stars without a note on the names. The main CDS site was not opened."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/vizier-position-pair-blocks/chart.csv", "x": "record", "y": ["offset_deg"], "by": "group"}
    mode: "scatter"
    x_label: "Row number in the table"
    y_label: "Distance from the row's own position (degrees)"
    series:
      - label: "J/ApJS/103/433, columns exchanged"
        style: points
        points:
          [[1, 21.36], [22, 12.58], [43, 36.2], [64, 3.17], [85, 60.03], [106, 32.51],
           [127, 12.1], [148, 65.28], [169, 27.63], [190, 8.3], [211, 55.67], [232, 5.73],
           [253, 2.64], [274, 36.39], [295, 35.35], [316, 30.95], [337, 4.15], [358, 5.27],
           [379, 5.42], [400, 82.04], [421, 62.82], [442, 36.22], [463, 44.5], [484, 8.42],
           [505, 14.78], [526, 23.03], [547, 34.18], [568, 45.58], [589, 45.76], [610, 50.35],
           [631, 51.32], [652, 11.06], [673, 21.33], [694, 18.41], [715, 33.15], [736, 31.75],
           [757, 28.77], [778, 42.08], [799, 45.77], [820, 9.03], [841, 6.42], [862, 42.48],
           [883, 49.35], [904, 49.2], [925, 33.09], [946, 37.78], [967, 2.19], [988, 0.09],
           [1009, 30.03], [1030, 6.65], [1051, 87.37], [1072, 85.21], [1093, 48.23], [1114, 45.3],
           [1135, 38.95], [1156, 15.56], [1177, 13.57], [1198, 14.52], [1219, 10.15], [1240, 39.86],
           [1261, 42.12], [1282, 52.33], [1303, 49.8], [1324, 32.65], [1345, 31.83], [1366, 34.34],
           [1387, 66.61], [1408, 26.14], [1429, 9.63], [1450, 11.94], [1471, 51.05], [1492, 45.35],
           [1513, 1.73], [1534, 0.23], [1555, 6.99], [1576, 81.92], [1597, 22.56], [1618, 20.05],
           [1639, 27.18], [1660, 72.42], [1681, 48.12], [1702, 50.14], [1723, 40.34], [1744, 42.39],
           [1765, 41.17], [1786, 13.24], [1807, 20.08], [1828, 75.07], [1849, 49.13], [1870, 51.67],
           [1891, 50.69], [1912, 19.23], [1933, 24.45], [1954, 23.8], [1975, 23.92], [1996, 25.56],
           [2017, 60.77], [2038, 44.9], [2059, 46.51], [2080, 12.67], [2101, 12.45], [2122, 43.22],
           [2143, 39.44], [2164, 60.54], [2185, 56.42], [2206, 54.25], [2227, 13.25], [2248, 24.67],
           [2269, 52.16], [2290, 49.99], [2311, 36.92], [2332, 35.47], [2353, 33.42], [2374, 9.22],
           [2395, 46.97], [2416, 44.2], [2437, 42.35], [2458, 39.16], [2479, 10.58], [2500, 3.03],
           [2521, 36.44], [2542, 9.61], [2563, 15.39], [2584, 41.49], [2605, 38.04], [2626, 15.87],
           [2647, 15.33], [2668, 40.42], [2689, 33.8], [2710, 44.15], [2731, 39.75], [2752, 18.72],
           [2773, 12.09], [2794, 28.92], [2815, 66.61], [2836, 60.41], [2857, 12.46], [2878, 35.51],
           [2899, 37.34], [2920, 14.11], [2941, 21.72], [2962, 18.49], [2983, 18.91], [3004, 47.47],
           [3025, 53.58], [3046, 49.97], [3067, 12.85], [3088, 50.82], [3109, 49.3], [3130, 21.87],
           [3151, 11.09], [3172, 31.37], [3193, 20.62], [3214, 63.07], [3235, 61.04], [3256, 63.01],
           [3277, 49.41], [3298, 26.73], [3319, 55.33], [3340, 17.98], [3361, 56.62], [3382, 59.89],
           [3403, 62.89], [3424, 36.11], [3445, 43.84], [3466, 126.68], [3487, 131.04], [3508, 126.85],
           [3529, 119.41], [3550, 116.02], [3571, 114.38], [3592, 60.98], [3613, 58.93], [3634, 113.19],
           [3655, 112.58], [3676, 111.17], [3697, 111.03], [3718, 109.77], [3739, 107.74], [3760, 107.39],
           [3781, 106.04], [3802, 55.12], [3823, 58.65], [3844, 58.86], [3865, 118.05], [3886, 150.63],
           [3907, 118.57], [3928, 117.09], [3949, 65.43], [3970, 64.75], [3991, 62.68], [4012, 53.04],
           [4033, 52.71], [4054, 109.86], [4075, 111.7], [4096, 112.54], [4117, 121.38], [4138, 124.18],
           [4159, 115.68], [4180, 112.13], [4201, 112.75], [4222, 67.78], [4243, 65.43], [4264, 65.34],
           [4285, 61.91], [4306, 60.32]]
      - label: "V/81, values from other rows"
        style: points
        points:
          [[1, 0.7], [3, 0.49], [4, 0.37], [5, 0.64], [6, 0.38], [7, 0.46],
           [8, 0.59], [9, 0.57], [10, 0.84], [11, 0.43], [14, 43.77], [15, 81.29],
           [16, 89.47], [17, 48.82], [18, 54.54], [19, 112.71], [20, 13.66], [21, 5.31],
           [22, 98.25], [23, 61.89], [24, 75.54], [25, 43.57], [26, 48.27], [27, 72.15],
           [28, 85.92], [29, 20.11], [30, 13.28], [31, 42.52], [32, 76.47], [34, 47.42],
           [35, 5.53], [36, 114.05], [37, 29.42], [38, 43.1], [39, 98.37], [40, 66.4],
           [41, 8.74], [42, 33.4], [44, 35.65], [45, 71.57], [46, 9.89], [47, 67.05],
           [48, 75.17], [49, 55.24], [50, 45.09], [51, 30.18], [52, 29.87], [53, 61.63],
           [54, 83.59], [55, 67.27], [56, 21.32], [57, 63.95], [58, 131.42], [59, 65.95],
           [60, 95.29], [61, 16.24], [62, 31.26], [63, 76.34], [65, 31.27], [66, 6.04],
           [67, 12.75], [68, 43.87], [70, 71.63], [71, 14.27], [72, 64.67], [73, 27.15],
           [74, 57.35], [75, 15.05], [76, 47.5], [77, 50.56], [78, 46.43], [79, 9.73],
           [80, 42.22], [81, 50.73], [82, 43.89], [83, 11.72], [84, 3.69], [85, 19.08],
           [86, 33.29], [87, 34.2], [88, 10.46], [89, 46.01], [90, 18.15], [91, 36.3],
           [92, 90.23], [93, 34.11], [94, 36.15], [95, 54.0], [96, 5.57], [97, 4.42],
           [98, 41.15], [99, 23.0], [100, 19.98], [101, 1.09], [102, 16.05], [103, 13.68],
           [104, 29.23], [105, 25.01], [106, 80.67], [107, 27.76], [108, 35.6], [109, 14.5],
           [110, 16.92], [111, 17.89], [112, 53.39], [113, 19.12], [114, 20.97], [115, 16.06],
           [116, 47.69], [117, 9.47], [118, 10.87], [120, 6.01], [121, 30.93], [122, 17.51],
           [123, 51.68], [124, 22.9], [125, 12.88], [126, 3.7], [127, 109.23], [128, 32.83],
           [130, 31.88], [132, 5.06], [133, 130.39], [134, 45.1], [136, 46.2], [138, 86.57],
           [139, 37.2], [140, 10.5], [141, 5.56], [142, 22.11], [143, 42.87], [144, 19.89],
           [145, 86.4], [146, 40.63], [147, 81.64], [148, 31.9], [150, 20.46], [151, 66.86],
           [153, 31.57], [154, 7.65], [155, 27.49], [156, 23.53], [157, 23.83], [158, 55.65],
           [159, 31.48], [160, 19.84], [161, 11.79], [162, 78.58], [164, 32.44], [165, 15.93],
           [166, 20.48], [167, 4.11], [168, 7.26], [169, 81.6], [170, 20.43], [171, 15.57],
           [172, 26.83], [174, 6.86], [175, 35.89], [176, 58.19], [177, 17.41], [178, 6.55],
           [179, 64.95], [180, 27.78], [181, 58.11], [182, 60.59], [183, 32.78], [184, 6.79],
           [185, 4.46], [187, 18.07], [188, 52.82], [189, 48.4], [190, 36.63], [191, 45.01],
           [192, 56.96], [194, 33.73], [195, 115.21], [196, 34.69], [197, 41.25], [198, 39.42],
           [199, 7.41], [200, 56.89], [201, 56.99], [202, 49.41], [203, 35.33], [204, 11.47],
           [205, 37.96], [206, 32.82], [207, 64.87], [208, 94.25], [209, 10.4], [210, 22.65],
           [211, 37.03], [212, 82.27], [213, 73.37], [214, 40.41], [215, 16.82], [217, 17.09],
           [219, 119.83], [220, 8.7], [221, 27.47], [222, 8.66], [223, 59.16], [224, 48.55],
           [225, 49.93], [226, 13.49], [229, 50.87], [231, 39.82], [232, 25.37], [233, 93.77],
           [234, 45.92], [235, 46.18], [236, 24.77], [237, 52.99], [239, 83.07], [240, 40.74],
           [241, 61.24], [242, 16.71], [243, 10.58], [244, 128.25], [245, 99.53], [246, 30.42],
           [247, 54.6], [248, 41.4], [250, 70.61], [251, 53.29], [254, 61.75], [255, 34.15],
           [256, 79.51], [257, 16.1], [258, 11.49], [259, 49.8], [260, 16.47], [261, 81.85],
           [262, 34.43], [264, 8.64], [265, 21.14], [266, 120.64], [267, 83.59], [269, 71.73],
           [270, 22.74], [271, 27.66], [272, 113.92], [273, 14.08], [274, 21.83], [275, 9.68],
           [276, 75.88], [277, 19.12], [278, 88.18], [279, 45.99], [280, 17.58], [281, 23.15],
           [282, 78.54], [284, 25.87], [285, 6.81], [286, 11.86], [287, 72.89], [288, 17.73],
           [289, 48.58], [291, 54.03], [292, 56.36], [293, 17.57], [294, 51.12], [297, 67.16],
           [298, 22.13], [299, 27.81], [300, 24.94], [302, 120.89], [303, 24.68], [304, 97.27],
           [305, 22.81], [306, 84.38], [308, 42.71], [310, 19.04], [311, 17.09], [312, 54.76],
           [313, 46.33], [314, 22.24], [315, 23.04], [316, 74.27], [317, 37.97], [318, 94.03],
           [319, 18.07], [320, 48.45], [321, 21.81], [322, 38.7], [323, 91.86], [324, 14.94],
           [325, 15.27], [326, 30.79], [327, 90.66], [328, 57.07], [329, 27.13], [330, 51.38],
           [331, 50.09], [332, 62.78], [333, 129.72], [334, 84.36], [335, 59.53], [336, 10.12],
           [337, 32.22], [338, 13.11], [339, 67.26], [340, 36.53], [341, 71.99], [342, 11.81],
           [343, 82.59], [344, 20.17], [346, 85.35], [347, 19.59], [349, 18.57], [350, 35.18],
           [351, 83.85], [352, 19.77], [353, 61.87], [354, 34.54], [355, 66.49], [356, 23.2],
           [357, 18.35], [358, 40.36], [359, 15.12], [361, 53.47], [362, 43.86], [364, 116.28],
           [365, 54.22], [366, 17.92], [368, 38.99], [370, 21.56], [371, 75.19], [372, 19.45],
           [373, 0.61], [374, 0.68], [375, 0.7], [376, 0.68], [378, 0.61], [379, 0.65],
           [381, 0.42], [382, 0.66], [383, 0.4], [385, 0.66], [387, 0.71], [388, 0.45],
           [389, 0.57]]
      - label: "J/A+A/308/573, rows 2 to 71"
        style: points
        points:
          [[1, 0.1], [2, 0.1], [3, 0.12], [4, 0.04], [5, 0.04], [6, 0.06],
           [7, 0.1], [8, 0.26], [9, 0.39], [10, 0.64], [11, 0.96], [12, 1.42],
           [13, 0.44], [14, 0.47], [15, 0.87], [16, 0.92], [17, 0.76], [18, 0.74],
           [19, 0.43], [20, 0.43], [21, 0.54], [22, 1.25], [23, 0.22], [24, 0.3],
           [25, 0.3], [26, 0.22], [27, 0.29], [28, 1.67], [29, 1.7], [30, 1.4],
           [31, 0.82], [32, 0.64], [33, 1.32], [34, 0.96], [35, 1.16], [36, 0.96],
           [37, 0.89], [38, 0.66], [39, 1.06], [40, 1.74], [41, 0.63], [42, 1.07],
           [43, 0.12], [44, 1.41], [45, 0.77], [46, 0.28], [47, 1.45], [48, 1.67],
           [49, 1.63], [50, 0.42], [51, 0.48], [52, 1.6], [53, 1.72], [54, 0.69],
           [55, 0.18], [56, 1.59], [57, 1.41], [58, 1.25], [59, 0.31], [60, 1.96],
           [61, 0.03], [62, 0.07], [63, 0.44], [64, 1.7], [65, 1.26], [66, 1.83],
           [67, 1.39], [68, 1.05], [69, 1.6], [70, 1.0], [71, 0.75], [72, 0.0],
           [73, 0.0], [74, 0.0], [75, 0.0], [76, 0.0], [77, 0.0], [78, 0.0],
           [79, 0.0], [80, 0.0], [81, 0.0], [82, 0.0], [83, 0.0], [84, 0.0],
           [85, 0.0], [86, 0.0], [87, 0.0], [88, 0.0], [89, 0.0], [90, 0.0],
           [91, 0.0], [92, 0.0], [93, 0.0], [94, 0.0], [95, 0.0], [96, 0.01],
           [97, 0.01], [98, 0.01], [99, 0.01], [100, 0.01], [101, 0.01], [102, 0.01],
           [103, 0.01], [104, 0.01], [105, 0.01], [106, 0.01], [107, 0.01], [108, 0.01],
           [109, 0.01], [110, 0.01], [111, 0.01], [112, 0.02], [113, 0.02], [114, 0.02],
           [115, 0.02], [116, 0.02], [117, 0.02], [118, 0.02], [119, 0.02], [120, 0.02],
           [121, 0.02], [122, 0.02], [123, 0.02], [124, 0.02], [125, 0.02], [126, 0.02],
           [127, 0.02], [128, 0.02], [129, 0.02], [130, 0.02], [131, 0.02], [132, 0.02],
           [133, 0.02], [134, 0.02], [135, 0.02], [136, 0.02], [137, 0.02], [138, 0.02],
           [139, 0.02], [140, 0.02], [141, 0.02], [142, 0.02], [143, 0.02], [144, 0.02],
           [145, 0.02], [146, 0.02], [147, 0.02], [148, 0.02], [149, 0.02], [150, 0.02],
           [151, 0.02], [152, 0.02], [153, 0.01], [154, 0.02], [155, 0.02], [156, 0.02],
           [157, 0.02], [158, 0.02], [159, 0.02], [160, 0.02], [161, 0.02], [162, 0.02],
           [163, 0.02]]
      - label: "J/AJ/153/252, values from other rows"
        style: points
        points:
          [[1, 0.0], [4, 0.0], [7, 0.0], [10, 0.0], [13, 0.0], [16, 0.0],
           [19, 0.0], [22, 0.0], [25, 0.0], [28, 0.0], [31, 0.0], [34, 0.0],
           [37, 0.0], [40, 0.0], [43, 0.0], [46, 0.0], [49, 0.0], [52, 0.0],
           [55, 0.0], [58, 0.0], [61, 0.0], [64, 0.0], [67, 0.0], [70, 0.0],
           [73, 0.0], [76, 0.0], [79, 0.0], [82, 0.0], [85, 0.0], [88, 0.0],
           [91, 0.0], [94, 0.0], [97, 0.0], [100, 0.0], [103, 0.0], [106, 0.0],
           [109, 0.0], [112, 0.0], [115, 0.0], [118, 0.0], [121, 0.0], [124, 0.0],
           [127, 0.0], [130, 0.0], [133, 0.0], [136, 0.0], [139, 0.0], [142, 0.0],
           [145, 0.0], [148, 0.0], [151, 0.0], [154, 0.0], [157, 0.0], [160, 0.0],
           [163, 0.0], [166, 0.0], [169, 0.0], [172, 0.0], [175, 0.0], [178, 0.0],
           [181, 0.0], [184, 0.0], [187, 0.0], [190, 0.0], [193, 0.0], [196, 0.0],
           [199, 0.0], [202, 0.0], [205, 0.0], [208, 0.0], [211, 0.0], [214, 0.0],
           [217, 0.0], [220, 0.0], [223, 0.0], [226, 0.0], [229, 0.0], [232, 0.0],
           [235, 0.0], [238, 0.0], [241, 0.0], [244, 0.0], [247, 0.0], [250, 0.0],
           [253, 0.0], [256, 0.0], [259, 0.0], [262, 0.0], [265, 0.0], [268, 0.0],
           [271, 0.0], [274, 0.0], [277, 0.0], [280, 0.0], [283, 0.0], [286, 0.0],
           [289, 0.0], [292, 0.0], [295, 0.0], [298, 0.0], [301, 0.0], [304, 18.56],
           [307, 24.5], [310, 14.87], [313, 12.23], [316, 1.58], [319, 14.67], [322, 13.45],
           [325, 13.95], [328, 3.61], [331, 5.85], [334, 16.25], [337, 8.95], [340, 10.48],
           [343, 18.91], [346, 17.72], [349, 6.13], [352, 18.92], [355, 8.29], [358, 16.6],
           [361, 8.85], [364, 17.22], [367, 13.99], [370, 4.63], [373, 26.84], [376, 24.36],
           [379, 10.24], [382, 23.72], [385, 0.0], [388, 12.56], [391, 7.71], [394, 5.81],
           [397, 8.59], [400, 8.61], [403, 7.95], [406, 0.29], [409, 0.0], [412, 16.32],
           [415, 13.86], [418, 21.76], [421, 2.73], [424, 15.7], [427, 12.65], [430, 15.23],
           [433, 9.8], [436, 9.67], [439, 11.07], [442, 0.0], [445, 0.0], [448, 0.0],
           [451, 0.54], [454, 4.9], [457, 0.0], [460, 17.29], [463, 19.59], [466, 0.0],
           [469, 4.23], [472, 6.59], [475, 15.63], [478, 14.81], [481, 8.18], [484, 0.0],
           [487, 10.66], [490, 3.2], [493, 1.27], [496, 6.52], [499, 2.71], [502, 8.07],
           [505, 2.71], [508, 7.09], [511, 0.76], [514, 10.31], [517, 0.57], [520, 6.56],
           [523, 2.53], [526, 0.26], [529, 4.28], [532, 1.58], [535, 6.13], [538, 7.88],
           [541, 4.39], [544, 1.45], [547, 12.79], [550, 8.55], [553, 3.8], [556, 1.87],
           [559, 6.66], [562, 5.62], [565, 20.32], [568, 4.54], [571, 3.81], [574, 0.26],
           [577, 5.93], [580, 10.38], [583, 20.47], [586, 4.68], [589, 0.0], [592, 14.54],
           [595, 1.47], [598, 0.46], [601, 18.06], [604, 4.99], [607, 0.0], [610, 0.0]]
      - label: "J/MNRAS/473/849, right ascension in hours"
        style: points
        points:
          [[1, 0.01], [7, 0.01], [13, 0.01], [19, 0.01], [25, 0.01], [31, 0.01],
           [37, 0.01], [43, 0.01], [49, 0.01], [55, 0.01], [61, 0.01], [67, 0.01],
           [73, 0.0], [79, 0.01], [85, 0.01], [91, 0.01], [97, 0.01], [103, 0.01],
           [109, 0.01], [115, 0.01], [121, 0.01], [127, 0.01], [133, 0.01], [139, 0.01],
           [145, 0.01], [151, 0.01], [157, 0.01], [163, 0.01], [169, 0.01], [175, 0.01],
           [181, 0.01], [187, 0.01], [193, 0.01], [199, 0.01], [205, 0.01], [211, 0.01],
           [217, 0.01], [223, 0.01], [229, 0.01], [235, 0.01], [241, 0.01], [247, 0.01],
           [253, 0.01], [259, 0.01], [265, 0.01], [271, 0.01], [277, 0.01], [283, 0.01],
           [289, 0.01], [295, 0.01], [301, 0.01], [307, 0.0], [313, 0.01], [319, 0.01],
           [325, 0.01], [331, 0.01], [337, 0.0], [343, 0.01], [349, 0.01], [355, 0.01],
           [361, 0.01], [367, 0.01], [373, 0.01], [379, 0.01], [385, 0.0], [391, 0.01],
           [397, 0.0], [403, 0.01], [409, 0.01], [415, 0.01], [421, 0.0], [427, 0.0],
           [433, 0.0], [439, 0.01], [445, 0.01], [451, 0.01], [457, 0.0], [463, 0.0],
           [469, 0.01], [475, 0.0], [481, 0.0], [487, 0.0], [493, 0.0], [499, 0.0],
           [505, 0.0], [511, 0.0], [517, 0.01], [523, 0.0], [529, 0.0], [535, 0.0],
           [541, 0.0], [547, 0.0], [553, 0.0], [559, 0.0], [565, 0.0], [571, 0.0],
           [577, 0.01], [583, 0.0], [589, 0.0], [595, 0.01], [601, 0.01], [607, 0.01],
           [613, 0.01], [619, 0.01], [625, 0.01], [631, 0.01], [637, 0.01], [643, 0.01],
           [649, 0.01], [655, 0.01], [661, 0.01], [667, 0.01], [673, 0.01], [679, 0.01],
           [685, 0.01], [691, 0.01], [697, 0.01], [703, 0.01], [709, 0.01], [715, 0.01],
           [721, 0.01], [727, 0.01], [733, 0.01], [739, 0.01], [745, 0.0], [751, 0.01],
           [757, 0.01], [763, 0.01], [769, 0.01], [775, 0.01], [781, 0.01], [787, 0.01],
           [793, 0.01], [799, 0.01], [805, 0.01], [811, 0.01], [817, 0.01], [823, 0.01],
           [829, 0.01], [835, 0.01], [841, 0.01], [847, 0.01], [853, 0.01], [859, 0.01],
           [865, 0.01], [871, 0.01], [877, 0.01], [883, 0.01], [889, 0.01], [895, 0.01],
           [901, 0.01], [907, 0.01], [913, 0.01], [919, 0.01], [925, 0.01], [931, 0.01],
           [937, 0.01], [943, 0.01], [949, 0.01], [955, 0.01], [961, 0.01], [967, 0.01],
           [973, 0.01], [979, 0.01], [985, 0.01], [991, 0.01], [997, 0.01], [1003, 0.01],
           [1009, 0.01], [1015, 0.01], [1021, 0.01], [1027, 0.0], [1033, 0.0], [1039, 0.0],
           [1045, 0.01], [1051, 0.01], [1057, 0.01], [1063, 0.0], [1069, 0.0], [1075, 0.0],
           [1081, 0.0], [1087, 0.0], [1093, 0.0], [1099, 0.0], [1105, 0.0], [1111, 0.0],
           [1117, 0.0], [1123, 0.01], [1129, 0.01], [1135, 0.0], [1141, 0.0], [1147, 0.0],
           [1153, 0.0], [1159, 0.01], [1165, 0.01], [1171, 0.01], [1177, 0.01], [1183, 0.01],
           [1189, 0.01], [1195, 0.01], [1201, 0.0], [1207, 0.01], [1213, 0.01], [1219, 0.01],
           [1225, 0.01], [1231, 0.01], [1237, 111.44], [1243, 115.08], [1249, 117.85], [1255, 19.45],
           [1261, 21.87], [1267, 67.59], [1273, 70.86]]
---

## Plain-language summary
Many star tables give each object's place twice: once on the sky grid tied to the Earth's axis, and once on a grid tied to the Milky Way. The two must describe the same point. In five tables at VizieR they do not, on 5,004 rows. 4,304 of these are one exchange of column names in one table, where the numbers are good. On 658 rows of three tables the galactic values are the ones to change, and on 42 rows of the last table it is the right ascension.

## The five tables
**J/ApJS/103/433, candidate horizontal-branch and A-type stars.** The column labelled GLON holds the galactic latitude and GLAT the longitude. The ReadMe shows it by itself: it gives GLAT a range of 0 to 360 and GLON a range of -90 to 90. VizieR's column descriptions carry the same ranges. In the file 2,790 of the GLAT numbers are above 90 degrees, which no latitude can be. Exchanged, 4,309 of 4,310 rows lie within 0.1 degree of the star's position. One row fits neither way. Only six lie that close as labelled. The authors' later catalogue, paper III of the series (arXiv astro-ph/0610282), prints the longitude found in the GLAT numbers and the latitude found in the GLON numbers, on all 30 sample rows checked, so the fault is in the two names. A VizieR query at the China-VO mirror returns GLON 59.7 and GLAT 80.2 for record 1, whose longitude is 80.2.

**V/81, barium stars.** Of 343 rows with galactic coordinates, 23 carry their own. On the other 320 the pair matches the position of a star further down the table, 2 rows down at row 14 and up to 17 rows down. The listed distance follows from the V magnitude of that other star with the row's own Mv, on all 320 rows. With the row's own V and Mv it does so on 8. The reduced proper motion Hm also follows the V and proper motion of the other star, on 291 of 291 rows that can be tested, and the height above the plane Zdis is the listed distance times the sine of the listed latitude. The ReadMe defines the columns as the star's galactic longitude, latitude and spectroscopic distance.

**J/AJ/153/252, photometry of Be stars.** On 273 rows between 302 and 605 the galactic pair is the position of another row of the table, to 0.002 degree. For 272 of them that other row is in the same span. The step from a row to its source runs from 233 rows up to 120 rows down, so no single shift explains the block. 31 rows inside the span agree. SIMBAD's positions for 20 of the 273 stars, taken from other catalogues, agree with the right ascension and declination on all 20 and with the galactic pair on none.

**J/A+A/308/573, IRAS sources observed in ammonia.** On 65 of rows 2 to 71 the galactic pair differs from the position by 0.1 to 2 degrees. Rows 72 to 163 agree to 0.02 degrees. The IRAS name of each source encodes its 1950 position and agrees with the right ascension and declination, so the galactic pair is the one that differs. We did not find where the numbers of rows 2 to 71 come from. No single equinox or shift of rows explains them.

**J/MNRAS/473/849, structure of open clusters.** The ReadMe gives the right ascension in degrees. On rows 1235 to 1276, clusters numbered MWSC 5011 to 5963, the numbers are hours. They equal the hour column of the catalogue of those clusters (Schmeja et al. 2014, J/A+A/568/A51) on all 42 rows, with the same declination and galactic pair. Multiplied by 15 they fit the galactic pair within 0.015 degree. The other 1,234 rows fit as they stand. On 2027-01-02 SIMBAD's position for each of the 42 clusters, under its [KPS2012] MWSC identifier, was the served number read as degrees, with the 2018 paper as reference (IDIA mirror, and CfA for one of them). To use them, multiply the right ascension by 15, or take the 2014 table, which has one more digit.

## Method
A row disagrees when the galactic pair, moved to the equatorial grid, lies more than 0.1 degree from the row's own right ascension and declination, or more than three printing steps. A block is a run of ten or more such rows making up at least 80 percent of the run, or ten rows sharing one fault. Sign slips and wrong equinox labels were left out. Each of two runs had its rule written before its tables were compared. One of them added one amendment, before the comparison, that let in tables from a second mirror, and it asked for the wrong side to be shown on at least ten rows of a block by an independent position.

One run compared 232 tables and 1,171,073 rows and gave J/ApJS/103/433, V/81 and J/A+A/308/573. The other compared 327 more tables and 166,187 rows and gave J/AJ/153/252 and J/MNRAS/473/849. Of a list of 734 tables, 222 were not compared: 175 were not reached in time, 37 had no data file at the mirror and 10 did not give both systems. 27 more of the list were control tables.

## Controls
- Blocks of ten wrong rows were planted in good tables, three draws in each run. One run found 171 of 176, 176 of 177 and 174 of 179; the other 180 of 182, 178 of 178 and 174 of 177. Blocks that moved a row by less than twice the tolerance were not asked for.
- Galactic coordinates recomputed from each table's own positions raised no flag in any table.

## Limits
- The articles. For J/ApJS/103/433 we saw paper III but not the article behind the table. For J/AJ/153/252 the arXiv version prints no galactic columns; they are in the journal's machine-readable table, which has the same faulty block. For J/MNRAS/473/849 the arXiv version prints three sample rows, in degrees, none of the 42; the online table was not seen. The printed tables behind V/81 (row 14) and J/A+A/308/573 (rows 8, 16 and 44) show the same wrong values on the rows we looked at. So these three faults were not introduced by VizieR. For the other two tables we do not say where the fault arose.
- In the run of 232 tables the reader dropped some rows, among them rows with a negative galactic longitude. Its three tables were checked again on every row by the attached script.
- The tables tested were not a random draw of all tables. The files were read at one copy of the CDS archive (China-VO).
- One further row of J/AJ/153/252, outside the block, disagrees and is not counted. Another flagged table, J/AJ/128/1558, is set aside and is not part of this entry. Other flags, in tables whose two positions describe different things or whose faults we could not settle, are not counted either.
- In V/81 the velocity columns U, V, W may come from the same misaligned input. We did not check them. The file's galactic values also appear to have been computed with the 1900 positions read as 1950, which puts even the 23 rows that carry their own pair about 0.6 degree off. That is an equinox matter and those 23 rows are not counted here. The right values attached use the 1900 positions.

## Who is affected
Anyone who selects or matches rows of these tables by position, uses the V/81 distances, or takes the 42 cluster positions from SIMBAD. The five catalogues are still served. Crossref counts citations of the papers behind them: 28 (J/ApJS/103/433), 56 (V/81), 75 (J/AJ/153/252) and 83 (J/MNRAS/473/849).

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
