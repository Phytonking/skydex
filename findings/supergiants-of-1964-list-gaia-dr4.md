---
id: supergiants-of-1964-list-gaia-dr4
name: "52 Stars Listed as Supergiants or Bright Giants Are Too Faint for It in Gaia DR4"
short_description: "Gaia distances against class I and II types of 1964 that the Tycho-2 Spectral Type Catalog still carries"
claim: "Of 448 stars of types A to M with luminosity class I or II from the 1964 MK compilation, as carried in the Tycho-2 Spectral Type Catalog, and with a usable Gaia DR4 parallax, 52 (12 per cent) are fainter than absolute magnitude G = 0 even with the parallax lowered by three errors and the most dust their colour allows. Class II stars average about -2.4 to -3 in V. Of the 52, 24 are class II stars of type F, out of 38 testable. Seven are described elsewhere as chemically peculiar or weak in metals, two are probably slips, and for 27 others most other published types already say giant or dwarf. For 21 of the 52, the 1964 compilation itself has a giant or dwarf class on a later line, which the 2003 catalogue does not carry. K and M stars of class I were not tested. No Cepheid of 333 and no Magellanic supergiant of 365 fails the same test. One control missed its line: the test finds 89.1 per cent of 855 listed dwarfs too faint, against 90 per cent set beforehand."
claim_type: audit
kind: catalogue-test
batch_count: 52
uat:
  - "Luminosity classification"
  - "Supergiant stars"
  - "F stars"
  - "Stellar parallax"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "HD 194012"
  - "HD 174160"
  - "HD 182101"
  - "HD 200406"
summary_rows:
  - label: "Too faint"
    value: "52 of 448"
    dim: "fainter than M_G = 0 after every allowance; 13 are fainter than +2"
  - label: "Class II, type F"
    value: "24 of 38"
    dim: "class I, type F: 12 of 89; types G, K and M together: 5 of 174"
  - label: "Supergiants as control"
    value: "0 of 698"
    dim: "333 Cepheids and 365 class I stars of the Large Magellanic Cloud"
  - label: "Dwarfs as control"
    value: "762 of 855"
    dim: "89.1 per cent, which misses the line of 90 per cent set beforehand; 110 of 122 (90.2) in the sample drawn for it"
reproduce:
  command: "python3 findings/code/supergiants-of-1964-list-gaia-dr4/check.py"
  files:
    - path: findings/code/supergiants-of-1964-list-gaia-dr4/stars.csv
      label: "All listed stars and all control stars: printed type, Gaia DR4 values, identity check"
    - path: findings/code/supergiants-of-1964-list-gaia-dr4/other_types.csv
      label: "Published types of the 448 testable stars, from Skiff's catalogue"
    - path: findings/code/supergiants-of-1964-list-gaia-dr4/list_1964.csv
      label: "All lines of the 1964 compilation (III/18B) for the 448 stars, in order"
    - path: findings/code/supergiants-of-1964-list-gaia-dr4/dwarfs_all.csv
      label: "Every listed dwarf of types F, G and K with a sure match, for the larger control"
    - path: findings/code/supergiants-of-1964-list-gaia-dr4/chart.csv
      label: The numbers in the chart
    - path: findings/code/supergiants-of-1964-list-gaia-dr4/simbad_types.csv
      label: "SIMBAD's main type for the 52 stars, read on 2 January 2027"
    - path: findings/code/supergiants-of-1964-list-gaia-dr4/check.py
      label: "Recomputes the test, the groups and the counts (Python, standard library, offline)"
  data_inputs: "Tycho-2 Spectral Type Catalog (VizieR III/231, source code j64); III/18B; Skiff's spectral types (B/mk); Cepheids J/AN/336/70; Magellanic stars J/AJ/138/1003; SIMBAD; Gaia DR4 source table (ESA Gaia archive)"
credit:
  observed_by: "ESA Gaia; the observers of each spectrum"
  measured_by: "ESA Gaia DPAC; the authors of each spectral type, compiled by Jaschek, Conde and de Sierra (1964), Wright and others (2003) and B. A. Skiff"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia DR4"
  release: "Gaia DR4"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex index and full text of the findings in a copy of the repository"
    - "DataCite (covers Zenodo), Crossref and web searches"
    - "Messineo and Brown (2019, arXiv:1905.03744) and de Burgos and others (2024, arXiv:2412.09454), by abstract and search result"
    - "All types of these stars in Skiff's catalogue (B/mk)"
    - "SIMBAD main types of the 52 (IDIA mirror), 2027-01-02"
  result: "We found no test of this list with Gaia. Popov and others (2005, Spectral parallaxes of the Tycho-2 stars) compared distances from the 2003 catalogue's classes with Hipparcos as a whole and named no stars. For single stars the better class is mostly in print already; the catalogue entry has not followed. Messineo and Brown (2019) found with Gaia DR2 that about 30 per cent of K and M stars once listed as class I are giants, so those were left out here. De Burgos and others (2024) moved some B supergiants to lower classes. Gaia DR3 gives the same verdict for the 51 stars it has parallaxes for. Not opened: NASA ADS and the 1964 and 2003 papers."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/supergiants-of-1964-list-gaia-dr4/chart.csv", "x": "colour", "y": ["M_faint"], "by": "series"}
    mode: "scatter"
    x_label: "Gaia colour BP-RP (mag)"
    y_label: "Absolute magnitude G, faint end"
    invert_y: true
    series:
      - label: "listed, not contradicted"
        style: points
        points:
          [[0.07, -6.08], [0.98, -7.85], [1.21, -3.6], [1.51, -4.79], [1.65, -5.91], [1.92, -9.23], [1.14, -5.14], [0.76, -3.77],
           [1.09, -5.58], [1.05, -9.04], [1.67, -6.75], [1.01, -8.09], [1.12, -4.1], [1.56, -4.33], [1.46, -7.64], [0.92, -2.22],
           [1.86, -8.92], [1.47, -6.27], [1, -1.27], [0.69, -3.66], [0.86, -5.44], [0.96, -2.14], [1.24, -4.59], [1.19, -3.32],
           [0.64, -8.07], [0.47, -6.44], [1.46, -5.38], [1.19, -4.31], [0.51, -6.05], [1.15, -8.92], [0.81, -3.31], [1.39, -5.6],
           [1.38, -6.6], [1.06, -8.55], [0.62, -7.71], [0.79, -3.22], [1.29, -5.41], [1.68, -8.92], [1.24, -0.65], [1.39, -8.28],
           [1.23, -5.97], [1.12, -5.31], [0.81, -4.55], [1.22, -4.11], [0.94, -3.95], [0.26, -1.2], [0.05, -5.98], [0.14, -2.63],
           [0.4, -5.67], [1.13, -6.76], [1.57, -6.54], [0.74, -1.7], [1.87, -10.34], [1.73, -9.07], [1.13, -4.18], [1.44, -6.02],
           [1.09, -6.05], [0.92, -3.1], [1.26, -4.56], [0.48, -2.84], [0.57, -4.44], [1.45, -5.01], [0.71, -5.23], [0.47, -11.08],
           [1.41, -6.54], [1.36, -7.18], [0.71, -4.19], [1.06, -4.41], [1.13, -3.3], [0.85, -6.4], [0.61, -2.91], [0.85, -2.88],
           [1.05, -4.12], [1.61, -6.56], [0.75, -2.04], [1.91, -7.15], [1.36, -8.14], [1.55, -5.02], [1.62, -6.07], [2.42, -7.37],
           [1.99, -5.63], [1.2, -4.44], [0.93, -3.47], [0.66, -6.92], [1.62, -4.64], [0.59, -5.34], [2.05, -6.45], [0.89, -8.4],
           [1.77, -6.02], [1.18, -2.07], [0.97, -1.8], [1.63, -6.13], [1.18, -4.19], [1.25, -4.11], [1.22, -4.99], [1.25, -4.14],
           [0.78, -4.93], [0.93, -7.66], [0.95, -7.22], [1.29, -5.14], [1.27, -6.91], [1.08, -6.3], [1.24, -4.76], [0.88, -4.41],
           [1.08, -8.14], [1.19, -6.05], [0.69, -7.58], [1, -11.34], [0.59, -7.75], [1.1, -5.95], [1.32, -5.17], [1.29, -5.41],
           [0.86, -8.74], [1.06, -8.16], [0.09, -0.5], [1.17, -8.61], [1.16, -5.49], [0.95, -10.25], [1.26, -6.86], [0.9, -8.88],
           [1.14, -8.41], [1.03, -6.82], [1.92, -6.95], [1.29, -9.95], [2.27, -10.73], [1.06, -7.93], [1.37, -8.98], [1.47, -5.5],
           [1.27, -6.08], [1.43, -6.2], [0.77, -6.42], [0.72, -7.17], [0.67, -7.93], [1.25, -8.63], [2.34, -12.07], [1.15, -5.34],
           [1.5, -5.51], [0.87, -9.34], [1.21, -4.62], [1.25, -4.77], [1.4, -6.46], [1.2, -10.86], [0.88, -4.9], [1.26, -4.47],
           [1.36, -8.16], [1.42, -11.26], [1.15, -8.11], [1.37, -4.01], [0.55, -4.61], [1.01, -7.56], [0.95, -6.98], [1.31, -6.9],
           [0.48, -5.61], [0.63, -3.34], [1, -6.91], [1, -7.25], [1.58, -8], [0.95, -7.73], [1.09, -7.83], [0.87, -7.23],
           [1.04, -7.25], [0.89, -7.75], [1.27, -7.48], [0.81, -7.61], [1.05, -8.9], [1.43, -8.93], [1.92, -9.18], [1.27, -7.16],
           [1.24, -7.26], [1.37, -6.4], [1.54, -8.5], [1.2, -8.63], [1.05, -7.92], [1.35, -0.94], [1.28, -8.77], [1.65, -9.53],
           [2, -11.44], [1.42, -7.18], [1.49, -7.61], [1.54, -7.95], [1.5, -7.44], [2.02, -7.19], [1.27, -9.77], [0.95, -7.06],
           [1.92, -10.68], [0.83, -5.12], [1.55, -8.64], [1.06, -6.16], [1.36, -10.32], [1.06, -4.58], [1.67, -6.55], [1.43, -7.77],
           [1.47, -5.98], [0.66, -6.29], [1.24, -8.79], [1.14, -7.65], [1.65, -9.7], [1.05, -7.56], [1.09, -9.43], [1.43, -9.78],
           [0.97, -6.61], [0.99, -8.49], [0.79, -5.8], [1.34, -5.51], [1.35, -7.94], [0.85, -1.12], [1.39, -2.04], [1.38, -0.91],
           [1.31, -2.2], [1.17, -0.77], [1.56, -2.84], [1.65, -4.96], [0.79, -0.25], [1.16, -0.66], [1.06, -1.32], [0.51, -3.71],
           [1.22, -2.74], [0.67, -0.92], [1.43, -4.35], [1.11, -1.21], [1.77, -3.19], [1.34, -4.45], [1.1, -1.44], [1.62, -1.65],
           [1.49, -3.66], [2.24, -5.63], [0.85, -2.73], [1.14, -2.45], [1.49, -3.01], [1.14, -0.89], [1.25, -2.32], [3.81, -5.84],
           [1.68, -2.66], [1.73, -3.32], [1.26, -0.54], [1.23, -0.68], [1.3, -4.39], [1.2, -2.3], [1.25, -3.44], [1.5, -5.17],
           [1.08, -3.39], [1.16, -1.96], [0.98, -2.22], [1.07, -0.5], [1.21, -0.59], [1.22, -0.48], [1.21, -2.04], [1.04, -0.89],
           [1.52, -2.23], [1.17, -0.59], [1.26, -0.58], [2.48, -3.77], [1.2, -0.36], [1.22, -0.88], [1.01, -1.44], [1.47, -2.08],
           [1.2, -0.93], [1.23, -0.4], [1.38, -3], [1.23, -0.37], [0.95, -3.92], [0.68, -2.17], [1.51, -1.63], [1.4, -7.2],
           [0.47, -3.33], [1.22, -3.19], [1.66, -2.4], [0.18, -1.79], [1.32, -7.99], [1.19, -0.6], [3.74, -5.55], [1.53, -1.95],
           [0.54, -4.17], [0.75, -0.6], [1.41, -1.54], [1.9, -3.45], [1.34, -1.93], [1.2, -1.84], [1.79, -2.92], [3.74, -5.99],
           [1.56, -5.06], [0.5, -6.99], [1.64, -2.59], [1.37, -2.99], [2.1, -2.08], [0.95, -2.8], [1.45, -4.99], [1.54, -4.72],
           [1.32, -0.46], [0.7, -4.91], [1.22, -0.29], [1.48, -3.93], [1.08, -0.67], [1.73, -4.75], [1.13, -1.42], [1.3, -1.76],
           [0.35, -3.32], [2.1, -3.74], [1.34, -1.15], [0.22, -3.89], [1.62, -1.77], [0.36, -4.98], [1.35, -1.85], [1.19, -0.5],
           [1.67, -3.65], [1.59, -3.92], [1.79, -0.85], [1.4, -4.13], [0.64, -3.3], [1.1, -2.24], [1.35, -4.29], [1.69, -4.15],
           [1.17, -0.48], [1.69, -6.86], [1.55, -7.08], [1.6, -2.5], [1.64, -1.88], [1.79, -5.79], [1.13, -0.76], [1.77, -5.3],
           [1.99, -5.41], [0.57, -0.08], [0.6, -4.36], [1.17, -2.04], [1.35, -1.59], [0.63, -5.72], [1.32, -3.84], [1.47, -0.77],
           [2.29, -4], [3.83, -6.38], [1.18, -1.71], [1.03, -1.21], [1.52, -2.27], [1.31, -2.79], [1.5, -2.02], [1.35, -0.47],
           [1.31, -2.87], [0.57, -0.09], [0.28, -6.34], [0.66, -3.88], [1.48, -5.11], [0.23, -3.57], [0.17, -2.61], [1.24, -2.62],
           [1.31, -0.75], [0.71, -2.69], [0.93, -3.28], [0.73, -2.7], [2.03, -4], [0.42, -0.15], [1.27, -3.2], [0.73, -6.03],
           [0.48, -7.37], [0.7, -0.36], [1.5, -3.51], [4.69, -7.11], [1.78, -5.67], [0.53, -5.47], [1.23, -5.77], [0.61, -5.58],
           [1.27, -6.64], [1.36, -1.59], [0.67, -6.28], [1.1, -0.12], [2.4, -5.96], [1.31, -7.79], [1.15, -6.48], [1.09, -6.77],
           [1.12, -6.5], [1.28, -6.44], [1.28, -6.5], [1.58, -2.43], [1.23, -4.28], [1.67, -5.7], [1.19, -1.05], [1.68, -1.79],
           [2.32, -6.59], [1.35, -2.37], [1.82, -5.52], [0.54, -4.81], [1.21, -0.53], [1.29, -6.94], [0.55, -0.41], [1.12, -2.96],
           [1.08, -1.5], [1.61, -5]]
      - label: "Cepheids"
        style: points
        points:
          [[0.91, -6.15], [0.93, -5.38], [1.84, -7.19], [1.77, -6.83], [1.65, -5.39], [1.55, -5.93], [1.17, -6.05], [2.56, -10.4],
           [1.15, -5.34], [1.35, -4.72], [0.96, -4.3], [1.36, -6.16], [1.83, -8.24], [1.63, -7.25], [1.36, -6.3], [1.51, -5.43],
           [1.36, -5.65], [0.94, -3.68], [2.03, -7.49], [1.53, -9.81], [1.5, -8.09], [1.38, -7.68], [1.29, -8.14], [1.61, -6.03],
           [1.96, -7.87], [1.52, -5.75], [1.66, -6.94], [2.03, -5.51], [2.1, -7.54], [2.07, -6.07], [1.63, -5.94], [1.62, -6.88],
           [1.58, -5.34], [1.27, -5.71], [1.36, -4.74], [0.85, -12.42], [1.15, -5.61], [1.18, -8.28], [1.78, -6.04], [1.56, -7.36],
           [1.12, -15.2], [1.63, -6.28], [1.56, -8.41], [1.56, -3.99], [1.3, -7.16], [1.4, -7.95], [1.08, -5.01], [0.86, -4.24],
           [1.07, -5.15], [1.1, -5.11], [1.47, -7.02], [1.45, -7.74], [1.42, -7.18], [1.53, -6.57], [1.52, -6.89], [1.13, -6],
           [1.62, -5.92], [1.47, -5.42], [2.35, -6.89], [1.73, -7.59], [2.29, -6.76], [1.74, -11.23], [1.19, -4.81], [1.35, -5.88],
           [1.01, -5.25], [1.23, -4.56], [2.57, -8.28], [2.01, -7.87], [2.04, -7.73], [1.4, -6.42], [1.71, -6.26], [1.25, -5.98],
           [2.01, -12.3], [1.39, -4.91], [1.38, -6.97], [1.94, -6.11], [2.92, -15.32], [1.71, -6.42], [1.6, -8.69], [1.53, -7.64],
           [1.92, -5.66], [1.49, -6.95], [1.74, -6.85], [1.44, -5.22], [1.3, -4.92], [1.92, -6.95], [1.45, -5.39], [1.56, -5.91],
           [1.41, -5], [1.79, -6.23], [1.85, -5.11], [1.99, -5.75], [1.68, -4.56], [1.79, -5.41], [1.73, -5.14], [1.95, -6.09],
           [2.09, -6.64], [1.91, -6.26], [1.57, -5.34], [1.65, -5.36], [2.17, -7.7], [2.19, -7.27], [1.49, -6.23], [1.49, -4.93],
           [1.84, -5.54], [1.28, -5.16], [1.71, -6.01], [2.39, -6.42], [2.14, -5.62], [1.27, -5.51], [0.9, -4.96], [2.05, -6.45],
           [1.7, -7.41], [2.36, -7.04], [2.02, -5.9], [2.97, -6.25], [1.76, -6.16], [1.16, -4.7], [2.08, -7.83], [1.03, -4.2],
           [1.63, -7.24], [1.26, -5.03], [0.91, -4.69], [1.3, -5.74], [1.21, -4.51], [2.37, -6.59], [1.71, -9.03], [2.03, -8.35],
           [2.02, -5.73], [2.33, -5.57], [1.93, -7.32], [2.19, -7.72], [2.59, -8.12], [1.77, -6.52], [1.98, -7.59], [1.83, -5.37],
           [1.19, -4.06], [1.89, -6.55], [2.45, -6.73], [0.88, -4.63], [1, -4.46], [1.25, -5.24], [1.88, -6.81], [1.92, -6.36],
           [1.94, -6.5], [1.78, -5.21], [2.11, -10], [1.76, -6.2], [1.01, -4.33], [1.41, -6.45], [1.8, -6.84], [2.42, -7.1],
           [2.06, -7.62], [1.62, -5.79], [2.05, -6.36], [1.62, -7.04], [0.71, -3.91], [1.61, -6.25], [2.12, -6.47], [1.77, -7.02],
           [1.64, -6.2], [1.86, -6.03], [1.57, -6.91], [2.44, -10.14], [2.97, -8.47], [2.54, -6.97], [2.11, -5.91], [1.15, -4.87],
           [2.45, -8.02], [3.05, -13.52], [1.17, -5.34], [1.06, -5.49], [1.35, -5.69], [1.38, -6.49], [0.93, -4.69], [1.22, -4.33],
           [1.44, -4.73], [1, -5.59], [1.32, -6.15], [1.19, -5], [1.21, -5.53], [1.01, -4.72], [1.4, -6.28], [1.2, -5.41],
           [1.53, -5.71], [1.42, -6.71], [1.77, -6.89], [1.51, -5.36], [1.55, -6.34], [0.79, -4.45], [1.52, -4.28], [2.16, -7.2],
           [1.53, -6.4], [1.58, -6.08], [1.82, -5.64], [1.54, -5.85], [1.52, -4.48], [1.48, -4.85], [1.51, -6.01], [1.9, -7.23],
           [1.84, -5.44], [1.62, -5.62], [1.6, -5.33], [1.66, -7.42], [1.54, -6.33], [1.45, -5.95], [1.15, -4.12], [1.74, -5.81],
           [1.46, -6.74], [1.25, -5.73], [2.06, -7.03], [1.65, -5.52], [2.53, -7.35], [1.72, -5.97], [1.32, -5.54], [1.61, -6.33],
           [1.27, -5.27], [1.53, -5.55], [2.34, -5.82], [1.89, -6.16], [1.25, -5.97], [1.51, -5.58], [1.35, -6.16], [2, -5.96],
           [1.75, -5.48], [2.36, -8.11], [1.15, -7.38], [1.54, -5.2], [1.5, -6.43], [1.62, -6.9], [2.74, -8.04], [1.36, -5.08],
           [2.86, -9.98], [1.53, -7.64], [1.46, -5.32], [1.5, -8.41], [1.22, -5.96], [1.25, -6.14], [1.07, -5.7], [1.04, -5.13],
           [1.34, -6.97], [1.7, -8.97], [1.03, -5.15], [1.76, -8.01], [1.65, -7.66], [1.59, -6.25], [1.08, -4.3], [1.89, -12.08],
           [1.17, -5.2], [1.33, -4.79], [1.56, -5.32], [1.68, -5.78], [1.56, -7.42], [1.79, -10.83], [1.7, -7.61], [2.47, -6.42],
           [2.49, -7.98], [2.59, -7.62], [1.76, -7.39], [2.74, -7.72], [1.88, -5.79], [2.38, -8.34], [1.58, -4.88], [2.01, -6.47],
           [1.71, -6.97], [2.25, -7.67], [2.24, -7.4], [2.29, -7.37], [2.65, -6.53], [2.02, -6.24], [1.8, -5.08], [2.82, -7.74],
           [1.61, -5.18], [2.76, -8.25], [1.9, -5.15], [2.96, -13.81], [1.21, -4.43], [1.13, -4.46], [1.87, -5.67], [0.92, -3.89],
           [0.93, -3.87], [0.92, -4.82], [0.85, -3.56], [1.2, -4.55], [1.02, -4.3], [1.81, -8.15], [1.61, -7.47], [1.54, -6.83],
           [1.47, -7.3], [1.15, -6.01], [1.54, -6.14], [2.27, -7.05], [1.68, -6.07], [1.44, -4.47], [1.46, -5.29], [2.15, -6.73],
           [2.12, -7.89], [1.79, -6.04], [1.91, -6.04], [1.16, -5.18], [1.85, -5.9], [1.87, -6.56], [1.96, -8.33], [2, -6.22],
           [2.22, -10.27], [0.81, -4.28], [1.68, -8.83], [2.3, -7.58], [1.86, -5.67], [2.43, -7.63], [2.96, -8.7]]
      - label: "listed, too faint"
        style: points
        points:
          [[0.65, 0.99], [0.81, 1.02], [0.6, 1.34], [0.65, 3.6], [0.72, 2.01], [0.64, 3.3], [0.68, 0.91], [0.79, 1.31],
           [0.34, 1.42], [0.52, 2.46], [0.43, 0.78], [0.65, 0.64], [0.62, 0.7], [0.38, 0.45], [0.48, 1], [0.03, 0.23],
           [0.61, 1.94], [0.62, 1.09], [0.62, 2.63], [0.77, 0.18], [0.37, 0.9], [0.48, 1.56], [0.53, 0.98], [0.45, 0.24],
           [0.77, 0.19], [0.78, 0.71], [0.7, 0.11], [1.34, 0.03], [0.69, 0.23], [1.09, 0.05], [0.59, 2.4], [0.57, 0.26],
           [0.62, 2.56], [0.54, 1.14], [0.18, 0.72], [0.54, 0.77], [0.57, 2.7], [0.51, 2.46], [1.2, 0.2], [0.6, 0.89],
           [1.36, 0.14], [0.66, 2.91], [1.16, 0.09], [0.7, 2.46], [0.57, 0.61], [0.18, 1.09], [0.54, 2.36], [0.42, 2.12],
           [0.69, 1.06], [0.74, 0.29], [0.68, 0.46], [0.24, 1.94]]
---

## Plain-language summary
A star's spectrum gives a luminosity class, from I (supergiant) to V (ordinary dwarf). People use it to guess a star's distance, mass and age. We checked an early list of supergiants and bright giants against distances from Gaia. About one in nine of those we could test is too faint. Most of these are F-type stars, and most already had a published giant or dwarf class.

## Introduction
The Tycho-2 Spectral Type Catalog (2003) gives a published type for each star, and for many it comes from a compilation of 1964. Popov and others (2005) derived distances for about 165 thousand stars from its types and classes.

## Methods
We used the 668 stars that the catalogue takes from the 1964 compilation with types A, F or G and class I or II, or types K or M and class II. The Tycho number and the printed name had to lead to the same Gaia star, position and brightness had to agree, and the parallax had to be good enough to decide. That leaves 448.

A star counts as too faint only after three allowances. Its parallax is lowered by 3 errors and 0.03 mas. Its dust is taken as the most the colour allows, with 0.2 mag to spare. The limit, absolute magnitude G = 0, lies near the faintest class IIb stars in Keenan's 1973 calibration, where class II averages about -2.4 to -3 in V. The rule was written before any of these parallaxes was read.

## Results

| Listed class and type | Testable | Too faint |
|---|---|---|
| I, type A | 103 | 5 |
| I, type F | 89 | 12 |
| I, type G | 41 | 0 |
| II, type A | 44 | 6 |
| II, type F | 38 | 24 |
| II, types G, K, M | 133 | 5 |

The 1964 compilation often has several lines for a star. For 447 of the 448, the 2003 catalogue has the first line. For 21 of the 52, a later line already says class III, IV or V. 26 of the 52 classes come from two finding lists of luminous stars (1952 and 1960).

No Cepheid or Magellanic supergiant fails the test. Listed dwarfs of types F, G and K should nearly all fail it, and we set a line of 90 per cent beforehand. The sample drawn for this gave 110 of 122 (90.2 per cent). All 855 usable dwarfs gave 762 (89.1 per cent), so the control misses its line. The 93 that pass are luminous themselves, all brighter than +0.5 by best estimate. The test is weaker for giants: only 35 of 221 listed giants of types G and K fail.

The 52 stars fall into these groups:

| Group | Stars |
|---|---|
| Probable slip: the type belongs to a neighbour (HD 44414), or other types are far from it (BD+60 2554) | 2 |
| A published type says chemically peculiar or weak in metals (HD 3777, HD 25305) | 7 |
| Most other published types say class III, IV or V | 27 |
| The rest: no other class, or the others are divided or agree | 16 |

In all, 36 of the 52 have mostly class III to V in other publications, against 96 of the 396 stars that were not contradicted.

Skiff's catalogue has no publication with the listed class for HD 194012, HD 227966 and HD 228335; these may be slips in the compilation.

| Star | Listed | Distance | M_G, all allowances | Another type |
|---|---|---|---|---|
| HD 194012 | F8 Ib | 26 pc | 3.6 | F7 V |
| HD 174160 | F7 Iab | 29 pc | 3.3 | F7 V |
| HD 200406 | F5 II | 71 pc | 2.9 | G0 V |
| HD 182101 | F2 II | 36 pc | 2.6 | F6 V |

## Limits
- A star that passes is not confirmed in its class.
- The share among F-type class II stars was noticed after the run. So was the order of the lines in the 1964 list.
- The testable share, 67 per cent, was known before its line of 60 per cent was set, since it depends on parallax errors and not on parallaxes.
- An earlier run by us on another catalogue, the Michigan survey, missed its own line for the testable share. It is not used here.
- Keenan's figures cover types G and K; we could open no calibration of class II for F stars. At a limit of +1, 11 of the 38 class II F stars still fail.
- Some evolved metallic-line stars, such as Rho Puppis near absolute magnitude +1.4, are given class II for their spectra. Some F stars here may be of that kind.
- The count depends on the limit: 93 at absolute magnitude -1, 25 at +1, 13 at +2. By best estimate, without the allowances, all 52 are fainter than +0.5.
- Types in Skiff's catalogue are not all independent. On 2 January 2027 SIMBAD gave class I or II for 22 of the 52.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
