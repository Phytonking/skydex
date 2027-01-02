---
id: gaia-dr4-orbit-columns
name: "Gaia DR4 Orbit Tables: What mass_function Holds for Double-Lined Stars, and Correlations Above 1"
short_description: "Two columns of the DR4 binary tables: what they hold and how to get the right value"
claim: "In Gaia DR4 the data model describes mass_function as the spectroscopic mass function of the SB1 solution. On rows of the double-lined SB2 types it holds M1 sin^3 i of the primary, from both velocity amplitudes, in 7,023 of 7,100 rows of nss_two_body_orbit and nss_multiple_orbits. The stored number is at least 2.08 times the SB1 mass function that the row's own K1, period and eccentricity give, with a median of 4.5. Separately, 1,463 of 150,830 rows of the OrbitalAlternative types have at least one coefficient outside -1 to 1 in the correlations array, 95 of them without flag bit 40."
claim_type: audit
kind: literature-correction
batch_count: 8486
uat:
  - "Astronomy databases"
  - "Spectroscopic binary stars"
  - "Astrometric binary stars"
  - "Stellar masses"
  - "Catalogs"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-02"
identifiers:
  - "Gaia DR4 nss_two_body_orbit"
  - "Gaia DR4 nss_multiple_orbits"
summary_rows:
  - label: "SB2 rows holding M1 sin^3 i"
    value: "7,023 of 7,100"
    dim: "within 0.5%; 77 differ by more"
  - label: "Stored value / SB1 mass function"
    value: "median 4.5"
    dim: "smallest 2.08"
  - label: "Alternative orbits with |r| > 1"
    value: "1,463 of 150,830"
    dim: "95 without flag bit 40"
  - label: "Checks run on the tables"
    value: "14"
    dim: "outcomes listed in the text"
reproduce:
  command: "python3 findings/code/gaia-dr4-orbit-columns/check.py"
  files:
    - path: findings/code/gaia-dr4-orbit-columns/rows_sb2_a.csv
      label: "SB2 rows, part A"
    - path: findings/code/gaia-dr4-orbit-columns/rows_sb2_b.csv
      label: "SB2 rows, part B"
    - path: findings/code/gaia-dr4-orbit-columns/rows_sb1_control.csv
      label: "Random SB1 rows, control for the first part"
    - path: findings/code/gaia-dr4-orbit-columns/corr_rows.csv
      label: "All 1,463 rows of the second part: source, table, flag, eccentricity, count and largest coefficient"
    - path: findings/code/gaia-dr4-orbit-columns/corr_unflagged_full.csv
      label: "The 95 rows without flag bit 40, with full correlation arrays"
    - path: findings/code/gaia-dr4-orbit-columns/corr_control_full.csv
      label: "Random passing rows, control for the second part"
    - path: findings/code/gaia-dr4-orbit-columns/check.py
      label: "Recomputes the counts (Python standard library)"
    - path: findings/code/gaia-dr4-orbit-columns/chart.csv
      label: "700 SB2 rows: amplitude ratio and stored value over SB1 mass function"
  data_inputs: "Gaia DR4 nss_two_body_orbit and nss_multiple_orbits, main and supplementary tables, bulk files read 2027-01-02"
credit:
  observed_by: "ESA Gaia mission"
  measured_by: "Gaia Data Processing and Analysis Consortium"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia non-single-star tables"
  release: "DR4"
  usage_rules: "Gaia data, credit ESA/Gaia/DPAC."
known_check:
  date: "2027-01-02"
  sources:
    - "Gaia DR4 data model (both tables and their supplements) and documentation chapter 11"
    - "Gaia DR3 data model of nss_two_body_orbit, which lists no mass_function column"
    - "Gaia DR4 known-issues page (updated 2026-12-21)"
    - "Gaia DR4 papers on single-lined binaries (arXiv:2612.07386) and on the alternative orbits (arXiv:2612.02820)"
    - "Skydex findings; arXiv, Zenodo and Crossref searches"
  result: "We found no statement that the column holds M1 sin^3 i on SB2 rows, and none that correlation coefficients can leave the range -1 to 1."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-orbit-columns/chart.csv", "x": "k2_over_k1", "y": ["ratio"], "log": "y"}
    mode: "scatter"
    x_label: "Amplitude ratio K2/K1"
    y_label: "Stored value over SB1 mass function"
    y_log: true
    series:
      - label: "Stored value over SB1 mass function"
        style: points
        points:
          [[1.055, 4.452], [1.274, 6.585], [1.751, 11.1], [1.126, 5.085], [1.102, 4.865], [1.01, 4.082], [1.011, 4.088], [1.047, 4.389],
           [1.322, 7.128], [1.057, 4.469], [1.164, 5.446], [1.006, 4.049], [1.039, 4.319], [1.002, 4.015], [1.041, 4.339], [1, 4.003],
           [1.055, 4.45], [1.103, 4.88], [1.175, 5.559], [1.025, 4.201], [1.135, 5.176], [1.067, 4.56], [1.008, 4.066], [1.977, 17.52],
           [1.02, 4.156], [1.355, 7.507], [1.078, 4.651], [1.602, 10.84], [1.056, 4.466], [1.338, 7.315], [1.019, 4.149], [1.028, 4.23],
           [1.261, 6.445], [1.043, 4.352], [1.017, 4.134], [1.273, 6.573], [1.134, 5.164], [1.185, 5.654], [1.095, 4.801], [1.015, 4.121],
           [1.262, 6.459], [1.278, 6.629], [1.023, 4.183], [1.078, 4.654], [1.051, 4.418], [1.066, 4.549], [1.015, 4.12], [1.118, 5.016],
           [1.318, 7.076], [1.023, 4.184], [1.395, 7.999], [1.074, 4.617], [1.084, 4.708], [1.162, 5.426], [1.018, 4.147], [1.097, 4.82],
           [1.022, 4.179], [1.109, 4.932], [1.107, 4.912], [1.092, 4.78], [1.028, 4.226], [1.402, 8.088], [1.152, 5.336], [1.01, 4.081],
           [1.006, 4.046], [1.103, 4.873], [1.035, 4.281], [1.183, 5.637], [1.04, 4.329], [1.21, 5.904], [1.153, 5.348], [1.012, 4.1],
           [1.162, 5.428], [1.221, 5.443], [1.042, 4.343], [1.02, 4.159], [1.079, 4.667], [1.222, 6.029], [2.071, 19.53], [1.044, 4.36],
           [1.141, 5.23], [1.295, 6.824], [1.005, 4.042], [1.013, 4.106], [1.078, 4.655], [1.03, 4.247], [1.079, 4.664], [1.008, 4.064],
           [1.011, 4.091], [1.071, 4.588], [1.048, 4.391], [1.021, 4.167], [1.009, 4.073], [1.016, 4.125], [1.016, 4.124], [1.13, 5.123],
           [1.076, 4.634], [1.054, 4.441], [1.014, 4.111], [1.193, 5.732], [1.063, 4.524], [1.005, 4.037], [1.035, 4.282], [1.188, 5.687],
           [1.17, 5.506], [1.035, 4.284], [1.056, 4.466], [1.086, 4.724], [1.251, 6.338], [1.493, 9.277], [1.327, 6.381], [1.186, 5.668],
           [1.021, 4.172], [1.045, 4.368], [1.111, 4.948], [1.186, 5.664], [1.04, 4.325], [1.188, 5.688], [1.037, 4.299], [1.088, 4.739],
           [2.365, 26.77], [1.002, 4.015], [1.043, 4.352], [1.096, 4.812], [1.144, 5.254], [0.99, 3.916], [1.201, 5.812], [1.038, 4.307],
           [1.048, 4.393], [1.024, 4.192], [1.042, 4.34], [1.079, 4.66], [1.024, 4.191], [1.089, 4.747], [1.053, 4.438], [1.089, 4.753],
           [1.682, 12.09], [1.159, 5.405], [1.023, 4.188], [1.181, 5.611], [1.045, 4.372], [1.062, 4.513], [1.001, 4.004], [1.07, 4.586],
           [1.162, 5.426], [1.052, 4.426], [1.005, 4.038], [1.537, 9.895], [1.015, 4.117], [1.354, 7.499], [1.021, 4.173], [1.03, 4.242],
           [1.098, 4.829], [1.026, 4.209], [1.065, 4.544], [1.285, 6.704], [1.079, 4.666], [1.048, 4.396], [1.012, 4.094], [1.003, 4.025],
           [1.172, 5.525], [1.004, 4.031], [1.017, 4.137], [1.044, 4.365], [1.093, 4.787], [1.018, 4.143], [1.075, 4.627], [1.006, 4.049],
           [1.002, 4.012], [1.014, 4.111], [1.043, 4.35], [1.018, 4.142], [1.039, 4.322], [1.025, 4.205], [1.008, 4.066], [1.105, 4.893],
           [1.007, 4.056], [3.446, 68.09], [1.246, 6.288], [1.056, 4.464], [1.13, 5.122], [1.239, 6.213], [1.425, 8.38], [1.015, 4.119],
           [1.061, 4.507], [1.069, 23.03], [1.035, 4.284], [1.05, 4.408], [1.228, 6.092], [1.011, 4.09], [1.014, 4.108], [1.002, 4.018],
           [1.097, 4.819], [1.022, 4.174], [1.336, 7.286], [2.938, 45.55], [1.108, 4.925], [1.106, 4.901], [1.137, 5.195], [1.008, 4.063],
           [1.125, 5.075], [1.073, 4.61], [1.119, 5.021], [1.035, 4.285], [1.029, 4.234], [1.11, 4.94], [1.703, 12.44], [1.075, 4.625],
           [1.87, 15.39], [1.008, 4.062], [1.202, 5.822], [1.383, 7.853], [1.115, 5.487], [1.077, 4.64], [1.123, 5.065], [1.006, 4.048],
           [1.273, 6.576], [1.04, 4.327], [1.1, 4.849], [1.062, 4.51], [1.037, 4.3], [1.075, 4.628], [1.116, 4.998], [1.036, 4.295],
           [1.157, 5.381], [1.106, 4.905], [1.003, 4.023], [1.015, 4.118], [1.001, 4.003], [1.164, 5.451], [1.014, 4.109], [1.035, 4.287],
           [1.036, 4.296], [1.121, 5.041], [1.04, 4.331], [1.024, 4.197], [1.04, 4.329], [1.308, 6.969], [1.138, 5.198], [2.522, 31.27],
           [1.033, 4.264], [1.048, 4.391], [1, 4], [1.022, 4.174], [1.005, 4.041], [1.014, 4.11], [1.085, 4.711], [1.079, 4.666],
           [1.112, 4.955], [1.222, 6.032], [1.079, 4.666], [1.034, 4.278], [1.022, 4.173], [1.165, 5.463], [1.932, 16.6], [1.004, 4.03],
           [1.074, 4.619], [1.18, 5.604], [1.355, 7.515], [1.161, 5.423], [1.04, 4.324], [1.028, 4.225], [1.022, 4.18], [1.002, 4.017],
           [1.004, 4.03], [1.103, 4.88], [1.014, 4.114], [1.014, 4.113], [1.017, 4.133], [1.058, 4.478], [1.058, 4.475], [1.01, 4.077],
           [1.081, 4.683], [1.18, 5.604], [1.033, 4.268], [1.052, 4.431], [1.002, 4.015], [1.118, 5.013], [1.029, 4.238], [1.315, 7.043],
           [1.084, 4.709], [1.024, 4.194], [1.023, 4.189], [1.117, 5.001], [1.003, 4.024], [1.423, 8.349], [1.09, 4.758], [1.044, 4.361],
           [1.236, 6.173], [1.056, 4.464], [1.025, 4.199], [1.065, 4.539], [1.048, 4.394], [1.046, 4.377], [1.118, 5.017], [1.005, 4.036],
           [1.004, 4.033], [1.004, 4.027], [1.023, 4.186], [1.131, 5.131], [1.211, 5.915], [1.101, 4.859], [1.023, 4.188], [1.73, 12.88],
           [1.026, 4.206], [1.069, 4.579], [1.048, 4.394], [1.044, 4.363], [1.095, 4.808], [1.022, 4.179], [1.335, 7.275], [1.167, 5.482],
           [1.057, 4.473], [1.122, 5.054], [1.094, 4.792], [1.296, 6.833], [1.434, 8.491], [1.162, 5.433], [1.119, 5.019], [1.025, 4.202],
           [1.466, 8.916], [1.012, 4.099], [1.013, 4.107], [1.016, 4.13], [1.173, 5.537], [1.013, 4.102], [1.041, 4.337], [1.104, 4.884],
           [1.009, 4.069], [1.026, 4.213], [1.95, 16.96], [1.008, 4.065], [1.044, 4.361], [1.055, 4.451], [1.166, 5.465], [1.651, 11.6],
           [1.123, 5.064], [1.31, 6.983], [1.016, 4.127], [1.014, 4.116], [1.201, 5.817], [1.01, 4.078], [1.011, 4.086], [1.003, 4.025],
           [1.081, 4.684], [1.028, 4.227], [1.852, 15.07], [1.005, 4.04], [3.101, 52.14], [1.003, 4.025], [1.012, 4.095], [1.064, 4.53],
           [1.088, 4.739], [1.001, 4.009], [1.011, 4.088], [1.063, 4.525], [1.002, 4.018], [1.003, 4.021], [1.009, 4.071], [1.075, 4.627],
           [1.044, 4.358], [1.019, 4.15], [1.014, 4.11], [1.04, 4.325], [1.385, 7.878], [1.116, 4.998], [1.032, 4.263], [1.021, 4.169],
           [1.007, 4.056], [1.009, 4.073], [1.198, 5.787], [1.054, 4.446], [1.129, 5.112], [1.8, 14.11], [1.198, 5.784], [1.272, 6.569],
           [1.052, 4.43], [1.028, 4.228], [1.366, 7.647], [1.186, 5.662], [1.017, 4.137], [1.036, 4.296], [1.04, 4.323], [1.01, 4.08],
           [1.075, 4.623], [1.021, 4.166], [1.042, 4.341], [1.043, 4.354], [1.088, 4.742], [1.187, 5.679], [1.015, 4.119], [1.019, 4.154],
           [1.008, 4.065], [1.024, 4.19], [1.002, 4.011], [1.148, 5.298], [1.157, 5.385], [1.402, 8.087], [1.079, 4.665], [1.326, 7.169],
           [1.107, 4.915], [1.241, 6.232], [1.064, 4.531], [1.342, 7.355], [1.291, 6.773], [1.019, 4.154], [1.103, 4.874], [1.007, 4.057],
           [1.024, 4.196], [1.073, 4.605], [1.047, 4.385], [1.149, 5.301], [0.711, 2.08], [1.102, 4.871], [1.532, 9.465], [1.05, 4.411],
           [1.08, 4.669], [0.979, 3.832], [1.091, 4.77], [1.087, 4.738], [1.014, 4.111], [1.02, 4.162], [1.009, 4.069], [1.162, 5.433],
           [1.105, 4.893], [1.074, 4.617], [1.041, 4.338], [1.017, 4.137], [1.105, 4.891], [1.08, 4.671], [1.08, 4.67], [1.064, 4.53],
           [1.059, 4.489], [0.962, 3.702], [2.582, 33.12], [1.093, 4.788], [1.042, 4.344], [1.04, 4.327], [1.034, 4.276], [1.056, 4.459],
           [1.019, 4.152], [1.205, 5.858], [1.2, 5.802], [1.075, 4.631], [1.046, 4.38], [1.068, 4.565], [1.044, 4.359], [1.013, 4.107],
           [1.038, 4.309], [1.042, 4.348], [1.029, 4.239], [1.111, 4.945], [1.093, 4.79], [1.005, 4.037], [1.016, 4.127], [1.016, 4.13],
           [1.141, 5.228], [1.025, 4.205], [1.517, 9.603], [1.137, 5.194], [1.296, 6.826], [1.008, 4.06], [1.039, 4.315], [1.017, 4.139],
           [1.014, 4.109], [1.059, 4.491], [1.017, 4.135], [1.071, 4.593], [1.018, 4.146], [1.028, 4.223], [1.211, 5.922], [1.066, 4.551],
           [1.018, 4.147], [1.188, 5.69], [1.069, 4.576], [1.156, 5.376], [1.244, 6.266], [1.296, 6.831], [1.284, 6.698], [1.009, 4.073],
           [1.05, 4.408], [1.295, 6.824], [2.473, 29.81], [1.046, 4.38], [1.265, 6.487], [1.039, 4.316], [1.414, 7.523], [1.066, 4.547],
           [1.008, 4.063], [1.076, 4.638], [1.044, 4.363], [1.01, 4.082], [1.012, 4.093], [1.24, 6.22], [1.058, 4.477], [1.153, 5.343],
           [1.079, 4.662], [1.094, 4.799], [1.227, 6.083], [1.15, 5.317], [1.072, 4.598], [1.197, 5.777], [1.028, 4.222], [1.085, 4.715],
           [1.116, 4.994], [1, 3.999], [1.036, 4.29], [1.058, 4.478], [1.057, 4.473], [1.02, 4.163], [1.031, 4.252], [1.219, 5.999],
           [1.029, 4.233], [1.137, 5.186], [1.059, 4.485], [1.059, 4.492], [1.103, 4.877], [1.061, 4.509], [1.014, 4.114], [1.018, 4.145],
           [1.083, 4.699], [1.065, 4.544], [1.083, 4.699], [1.05, 4.411], [1.193, 5.731], [1.093, 4.782], [1.039, 4.321], [1.214, 5.946],
           [1.029, 4.235], [1.004, 4.028], [1.063, 4.522], [1.195, 5.754], [1.08, 4.668], [1.011, 4.086], [1.066, 4.546], [1.166, 5.471],
           [1.017, 4.139], [1.054, 4.446], [1.099, 4.839], [1.103, 4.881], [1.252, 6.348], [1.135, 5.175], [1.045, 4.367], [1.237, 6.193],
           [1.763, 13.46], [1.138, 5.202], [1.07, 4.583], [1.301, 6.89], [1.014, 4.116], [1.01, 4.077], [1.078, 4.652], [1.408, 8.157],
           [1.01, 4.076], [1.156, 5.357], [1.224, 6.052], [1.195, 5.76], [1.232, 6.133], [1.014, 4.11], [1.032, 4.262], [1.073, 4.61],
           [1.113, 4.969], [2.227, 23.19], [1.028, 4.226], [1.013, 4.106], [1.14, 5.22], [1.009, 4.071], [1.114, 4.976], [1.028, 4.228],
           [1.057, 4.474], [1.02, 4.161], [1.059, 4.487], [1.004, 4.032], [1.057, 4.469], [1.394, 3.892], [1.283, 6.689], [1.029, 4.238],
           [1.274, 6.589], [1.036, 4.298], [1, 4], [1.049, 4.405], [2.618, 34.27], [1.157, 5.377], [1.029, 4.235], [1.006, 4.045],
           [1.11, 4.94], [1.091, 4.765], [1.106, 4.907], [1.052, 4.431], [1.327, 7.183], [1.023, 4.183], [1.012, 4.098], [1.051, 4.417],
           [1.12, 5.034], [1.189, 5.694], [1.118, 5.017], [1.157, 5.386], [1.505, 9.437], [1.019, 4.151], [1.16, 5.413], [1.002, 4.018],
           [1.155, 5.359], [1.101, 4.861], [1.04, 4.325], [1.01, 4.082], [1.009, 4.071], [1.073, 4.613], [1.089, 4.75], [1.105, 4.898],
           [1.01, 4.077], [1.045, 4.367], [1.506, 9.456], [1.095, 4.809], [1.022, 4.178], [1.056, 4.463], [1.006, 4.049], [1.017, 4.14],
           [1.003, 4.021], [1.057, 4.469], [1.281, 6.661], [1.022, 4.173], [1.004, 4.031], [1.032, 4.26], [1.006, 4.044], [1.028, 4.225],
           [1.1, 4.849], [1.003, 4.021], [1.008, 4.065], [1.007, 4.057], [1.274, 6.588], [1.107, 4.911], [1.003, 4.021], [1.024, 4.192],
           [1.225, 6.058], [1.033, 4.265], [1.053, 4.439], [1.016, 4.124], [1.002, 4.015], [2.509, 30.87], [1.008, 4.065], [1.018, 4.147],
           [1.004, 4.027], [1.168, 5.486], [1.107, 4.916], [1.295, 6.817], [1.115, 4.989], [0.964, 3.716], [1.073, 4.606], [1.112, 4.956],
           [1.037, 4.301], [1.058, 4.482], [1.194, 5.745], [1.008, 4.06], [1.046, 4.373], [1.136, 5.18], [1.238, 6.194], [1.12, 4.937],
           [1.257, 6.404], [1.095, 4.802], [1.005, 4.04], [1.002, 4.012], [1.769, 13.56], [1.23, 6.113], [1.042, 4.342], [1.066, 4.55],
           [1.075, 4.624], [1.371, 7.702], [1.165, 5.461], [1.022, 4.179], [1.248, 6.301], [1.002, 4.012], [1.087, 4.731], [1.038, 4.308],
           [1.299, 6.861], [1.04, 4.323], [1.274, 6.582], [1.045, 4.372], [1.467, 8.927], [1.048, 4.397], [1.012, 4.096], [1.083, 4.694],
           [1.06, 4.496], [1.017, 4.134], [1.292, 6.787], [1.07, 4.581], [1.008, 4.061], [1.045, 4.368], [1.131, 5.134], [1.052, 4.427],
           [0.986, 3.888], [1.159, 5.402], [1.055, 4.452], [1.026, 4.211], [1.061, 4.507], [1.04, 4.326], [1.011, 4.088], [1.003, 4.025],
           [1.039, 4.321], [1.103, 4.876], [2.64, 34.98], [1.047, 4.384]]
---

## Plain-language summary
Gaia DR4 publishes millions of orbits for double stars and unseen companions. This entry is about two columns of those tables. One, mass_function, means something different on "double-lined" stars, where both stars are seen in the spectrum, from what its description says. The other, a list of error correlations, has impossible values on a small share of one kind of orbit. Both have a simple way round.

## 1. mass_function on double-lined rows
**Description.** The data model calls it "the spectroscopic mass function of the SB1 solution" and the minimum mass of the hidden companion. The single-lined paper calls it the lower mass limit of the hidden companion. We found no wording for SB2 rows in either, in chapter 11 or in the supplements.

**What the rows hold.** With K1 and K2 in km/s, P in days and the result in solar masses, on SB2 rows it equals

M1 sin^3 i = 1.03584e-7 (1 - e^2)^1.5 (K1 + K2)^2 K2 P

where M1 belongs to the star with amplitude K1. The constant is the one that reproduces the stored numbers: with it 356,545 of 356,545 SB1 rows follow the SB1 formula K1^3 in place of (K1 + K2)^2 K2, to better than one part in a million.

| Type | Rows | Agree within 0.5% |
|---|---|---|
| SB2 | 6,699 | 6,622 |
| SB2SB1 | 240 | 240 |
| SB2ScanAngleK1 | 98 | 98 |
| SB2ScanAngleK12 | 5 | 5 |
| SB2TrendSB1 | 58 | 58 |

None of the 7,100 equals the SB1 formula. The column is empty on the AstroSpectroSB2 and EclipsingSpectroSB2 rows. Its second element is filled only on the SB2TrendSB1 rows.

**How to get the right values.** Compute them from the row: M1 sin^3 i as above, M2 sin^3 i with (K1 + K2)^2 K1, and the SB1 mass function with K1^3. This also covers the 77 rows.

**Example** (source 1102883177746176, P = 3.028 d, e = 0.010, K1 = 92.72, K2 = 96.93 km/s). Stored: 1.093. M1 sin^3 i = 1.093, M2 sin^3 i = 1.046, SB1 mass function 0.250. Read as a mass function, the stored number would ask for a companion of at least 2.35 solar masses around a 1.1 solar mass star; K1 gives 1.05.

## 2. Correlation coefficients above 1
A correlation coefficient lies between -1 and 1. In 1,463 of 150,830 rows of the OrbitalAlternative types at least one element of correlations does not, up to 575,400. The other solution types of the two tables show none.

- 1,368 carry flag bit 40. The data model says that an infinite variance was then replaced by a large fixed value, and a table note in the pipeline paper (Sahlmann and others 2026) says the replacement was made in the correlation matrix. Neither says that coefficients can leave the range.
- 95 carry no bit 40. Of these, 79 store eccentricity 0. All 76 two-body rows among the 95 still have a coefficient out of range after every pair with eccentricity is left out.

**What to do.** Do not use the correlations array of a row whose values leave -1 to 1. Filtering on bit 40 removes most of these rows and misses 95; testing the array removes all. We cannot give corrected values.

## Method, controls and all outcomes
A rule with 14 checks was written and saved before the run. It tested mass_function against the SB1 formula of the documentation with a 0.5% limit, and required every correlation to be within 1.000001. The double-lined rows failed the first test as a block. The formula they do follow was found afterwards, by trying it on those rows; it has no free parameter. The same code found no false hit on simulated rows and found the planted faults. A second pass with separate code reproduced the counts of both parts.

| Checks | Outcome |
|---|---|
| mass_function; correlations | written up here |
| Goodness-of-fit mass flag G; mass flag A | 100 and 56 rows meet the pass line on the letter; not written up, as the shares are small and the inputs of the flags are not fully stated |
| Thiele-Innes elements, circular-orbit angle, LARGE_GOF flag, SB2 mass ratio | no violation |
| significance, value ranges, LARGE_ANGLE flag, astrometric mass equation, SB1 lower mass, combined-solution inputs | differences seen but not counted under the rule: no repair, explained by the documentation, or a definition not stated |

## Limits
- The 77 SB2 rows that differ by more than 0.5% have ratios to M1 sin^3 i from 0.49 to 5.04 (53 within 10%). We do not know why.
- Some SB1 rows of the ScanAngle types also differ from their own K1. No conclusion is drawn from them.
- 248 further alternative-orbit rows have coefficients in range but a matrix that is not positive semidefinite. They are not counted.
- The stored numbers may be what the processing intended; the entry is about what a user reads from the description.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
