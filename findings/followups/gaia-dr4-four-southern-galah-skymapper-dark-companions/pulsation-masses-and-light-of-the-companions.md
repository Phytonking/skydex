---
parent: gaia-dr4-four-southern-galah-skymapper-dark-companions
id: pulsation-masses-and-light-of-the-companions
title: "Giant masses from TESS pulsations, and signs of light from the companion of TIC 38843858"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "TESS pulsations weigh three of the four giants. If dark, two companions have 1.61 and 1.67 Suns, too heavy for a white dwarf. The brightest system, TIC 38843858, is the weakest case: its companion seems to give 2.2 +- 0.7% of the light, as two K dwarfs would."
reproduce:
  command: cd findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/chart.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/zsample.sh
      label: "Gaia query for the 3101 giants"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/tap.py
      label: "Gaia archive query"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/mast.py
      label: "MAST query"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/qlp.py
      label: "TESS light curves"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/tic.py
      label: "TESS input catalogue"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/controls.csv
      label: "The 16 control giants"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/ps.py
      label: "Cleaning of the light curves"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/numax.py
      label: "Pulsation frequency"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/dnu.py
      label: "Spacing of the pulsations"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/seismic.csv
      label: "Pulsations of all 21 giants"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/high.py
      label: "Search at high frequency"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/high.txt
      label: "Output"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/mass.py
      label: "Giant masses"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/mass.txt
      label: "Output"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/dyn.py
      label: "Parallax offset from 482 giants"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/dyn.txt
      label: "Output"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/jf.py
      label: "Joint orbit"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/orbit.py
      label: "Gaia passes"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/orun.py
      label: "Orbit for many giant masses"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/orun.txt
      label: "Output"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/orbm.csv
      label: "Companion mass against giant mass"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/joint.py
      label: "Light of the companion, planted orbits"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/joint.txt
      label: "Output"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/light.csv
      label: "Light against parallax offset"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/final.py
      label: "Everything together"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/final.txt
      label: "Output"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/chart_ctl.csv
      label: "Plot: single giants"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/chart_med.csv
      label: "Plot: medians"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/c_a.csv
      label: "Plot: TIC 38843858"
    - path: findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/c_bd.csv
      label: "Plot: two others"
  data_inputs: "TESS light curves (QLP, MAST); Gaia DR4 passes, speeds and orbits (ESA); published pulsations (Mackereth et al. 2021); GALAH temperatures from the entry"
evidence:
  - label: "Giant masses from pulsations"
    value: "1.25 +- 0.07 (TIC 38843858), 1.49 +- 0.08 (TIC 167525114), 1.22 +- 0.11 (TIC 401623248) Suns"
  - label: "Companion masses if dark"
    value: "1.38 +- 0.04, 1.67 +- 0.06, 1.61 +- 0.07 Suns"
  - label: "Gaia parallax offset, measured"
    value: "+0.053 +- 0.002 mas (482 giants)"
  - label: "Companion light, TIC 38843858"
    value: "2.2 +- 0.7%; two equal K dwarfs would give 2.3%"
  - label: "TIC 150247346"
    value: "no pulsations found, mass not checked"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-four-southern-galah-skymapper-dark-companions/code/pulsation-masses-and-light-of-the-companions/chart.csv", "x": "x", "y": ["s1", "s3", "s4"], "line": ["s2"]}
    mode: "scatter"
    x_label: "Mass of the companion (Suns)"
    y_label: "Parallax from the orbit minus Gaia parallax (mas)"
    series:
      - label: "Giants with a Gaia orbit (a quarter of them)"
        style: points
        points:
          [[0.59, 0.017], [1.617, -0.23], [1.279, 0.043], [0.794, -0.215], [0.768, 0.07], [1.24, -0.067], [0.769, 0.001], [0.978, -0.217],
           [0.786, 0.037], [0.342, 0.035], [1.005, 0.048], [0.955, -0.007], [1.139, -0.088], [1.323, -0.007], [0.881, -1.937], [0.726, 0.037],
           [0.566, 0.083], [0.584, 0.057], [0.566, 0.091], [0.99, 0.036], [0.768, -0.006], [0.977, -0.006], [0.408, -0.049], [0.781, -0.019],
           [1.07, 0.038], [0.848, 0.05], [0.462, 0.033], [0.493, 0.072], [0.855, 0.059], [0.577, 0.053], [0.483, -0.056], [0.456, 0.073],
           [1.514, -0.25], [0.524, 0.026], [1.11, -0.043], [0.578, 0.058], [0.658, 0.091], [0.688, 0.005], [0.603, 0.089], [0.919, -0.253],
           [0.595, 0.084], [0.954, -0.117], [0.807, -1.345], [1.299, -0.061], [1.085, -0.014], [0.543, 0.009], [0.503, 0.063], [0.915, 0.004],
           [0.55, 0.045], [0.919, 0.055], [0.644, 0.009], [0.542, 0.004], [1.134, -0.081], [0.535, 0.077], [0.65, -0.067], [0.547, 0.072],
           [1.685, -0.017], [0.39, 0.052], [0.501, 0.02], [0.517, -0.029], [0.469, 0.038], [0.414, 0.062], [0.555, 0.149], [1.533, -0.067],
           [0.487, 0.053], [0.899, 0.008], [0.878, 0.162], [0.845, -0.329], [1.116, -0.083], [1.066, -0.105], [0.382, 0.065], [1.191, -0.093],
           [1.124, -0.073], [0.444, 0.053], [1.191, -0.148], [0.547, 0.084], [0.489, 0.052], [0.521, 0.018], [0.929, 0.05], [0.411, 0.029],
           [1.083, -0.013], [0.473, 0.099], [0.922, 0.061], [0.67, 0.028], [0.881, -0.415], [0.887, 0.006], [0.384, 0.026], [0.932, -0.261],
           [1.073, -0.139], [0.596, 0.03], [0.599, 0.108], [0.549, -0.012], [0.41, 0.083], [0.26, 0.018], [0.494, 0.037], [0.992, -0.088],
           [1.174, 0.033], [1.061, -0.131], [0.849, 0.018], [0.732, 0.066], [1.061, 0.072], [1.08, -0.026], [1.249, -0.041], [0.481, 0.088],
           [0.547, 0.026], [0.694, 0.053], [0.409, 0.073], [1.004, 0.061], [1.458, 0.052], [0.709, 0.042], [0.357, 0.006], [0.962, -0.064],
           [0.381, 0.094], [1.001, 0.062], [0.494, 0.07], [0.41, 0.053], [0.627, 0.036], [0.983, 0.012], [0.351, -0.068], [0.917, 0.022],
           [0.45, 0.072], [0.533, 0.022], [0.668, 0.116], [1.153, -0.432], [1.268, -0.005], [0.399, 0.041], [0.563, 0.052], [0.698, -1.498],
           [0.905, -0.199], [1.403, 0.047], [0.989, -0.017], [1.58, -0.256], [0.946, -0.01], [1.395, -0.273], [1.136, 0.016], [1.202, -0.228],
           [0.782, -0.053], [0.356, 0.074], [0.533, 0.069], [0.513, -0.035], [0.852, 0.061], [0.868, 0.063], [1.524, 0.048], [1.16, -0.371],
           [0.786, 0.044], [1.245, -0.025], [0.502, 0.007], [0.627, 0.081], [0.515, -0.035], [1.049, -0.056], [1.271, 0.036], [0.199, 0.086],
           [0.658, 0.044], [0.735, 0.022], [1.089, -0.085], [1.019, 0.026], [0.734, 0.024], [0.348, 0.018], [1.378, -0.465], [1.035, 0.075],
           [0.459, 0.078], [1.046, -0.152], [0.818, 0.117], [0.95, 0.109], [1.21, -0.014], [0.884, 0.066], [0.958, -0.003], [1.214, 0.022],
           [1.51, 0.02], [0.459, 0.057], [1.201, 0.043], [1.079, -0.005], [0.986, 0.01], [1.404, -0.035], [0.59, 0.001], [1.648, -0.153],
           [0.467, 0.031], [0.609, -0.025], [1.144, 0.061], [0.47, 0.073], [0.683, 0.048], [1.179, 0.007], [1.377, -0.595], [0.349, -0.016],
           [0.888, -0.095], [0.976, 0.071], [0.55, 0.126], [0.349, 0.025], [1.236, -0.113], [0.571, 0.036], [1.13, 0.099], [0.562, 0.035],
           [0.473, 0.121], [1.167, 0.027], [1.166, 0.036], [0.399, 0.017], [0.882, -0.134], [0.55, -0.009], [0.454, 0.059], [0.435, 0.103],
           [0.763, -0.475], [0.92, -0.316], [0.814, -0.02], [0.826, 0.136], [0.856, 0.081], [0.909, 0.041], [1.336, -0.251], [0.643, 0.024],
           [1.005, -0.361], [0.933, 0.021], [0.402, 0.098], [0.846, 0.032], [0.557, 0.023], [1.345, -0.077], [0.3, 0.067], [0.689, 0.051],
           [0.968, -0.026], [0.466, 0.014], [0.569, 0.057], [0.597, 0.024], [0.611, 0.052], [0.829, 0.009], [1.047, -0.042], [0.433, 0.054],
           [1.393, 0.035], [1.312, -0.003], [0.566, 0.044], [1.418, -0.075], [0.827, -0.639], [0.931, -0.162], [0.463, 0.032], [0.689, 0.007],
           [0.802, 0.063], [0.344, 0.084], [0.386, -0.009], [0.746, 0.041], [0.817, 0.06], [0.635, -0.011], [0.758, 0.043], [0.427, 0.071],
           [0.718, 0.007], [0.563, 0.05], [0.337, 0.019], [0.298, 0.044], [0.388, 0.05], [1.183, 0.079], [0.863, 0.029], [0.599, 0.047],
           [1.029, -0.568], [1.066, -0.138], [0.614, 0.155], [1.186, -0.011], [0.946, -0.133], [0.644, -0.121], [0.528, 0.095], [1.502, 0.056],
           [1.287, -0.047], [1.623, 0.032], [1.2, -0.074], [0.534, 0.086], [0.551, -0.077], [0.504, -0.14], [0.916, -0.018], [0.467, 0.062],
           [0.919, 0.006], [0.919, 0.027], [1.265, 0.013], [0.537, 0.119], [0.878, 0.001], [0.909, 0], [1.03, -0.005], [0.391, 0.07],
           [0.992, -0.165], [0.333, 0.189], [0.696, 0.044], [1.347, 0.046], [0.833, 0.064], [1.243, 0.026], [0.739, -0.032], [1.006, -0.398],
           [1.095, -0.076], [0.521, 0.024], [0.666, 0.116], [0.338, 0.079], [0.726, 0.027], [1.145, -0.039], [0.361, 0.046], [0.943, -0.027],
           [0.89, -0.009], [1.022, -0.002], [0.829, -0.044], [0.549, 0.077], [0.682, 0.029], [0.491, 0.043], [0.624, -0.022], [0.859, -0.097],
           [0.496, 0.027], [0.651, 0.054], [1.106, 0.049], [0.591, 0.081], [1.125, 0.044], [0.508, 0.071], [0.788, 0.04], [1.529, 0.111],
           [1.17, -0.364], [1.209, 0.036], [0.725, 0.048], [1.483, -0.012], [0.302, 0.053], [0.906, 0.013], [0.598, 0.051], [1.273, -0.013],
           [0.382, 0.083], [1.127, -0.088], [1.096, 0.065], [0.532, 0.069], [0.616, 0.025], [0.455, 0.006], [1.21, 0.009], [1.157, 0.03],
           [0.441, 0.018], [0.556, 0.001], [0.525, 0.036], [0.502, 0.096], [0.385, 0.056], [1.599, 0.031], [1.047, -0.825], [0.686, 0.054],
           [0.542, -0.001], [1.545, -0.027], [0.721, 0.049], [0.981, -1.716], [0.491, 0.044], [1.304, -0.068], [0.651, 0.043], [1.131, -0.026],
           [0.526, 0.025], [0.857, -0.062], [0.397, 0.061], [0.404, 0.102], [0.666, 0.058], [1.061, -0.058], [1.332, 0.039], [0.796, -0.019],
           [0.391, 0.028], [0.496, 0.114], [0.403, 0.048], [0.499, 0.043], [0.469, -0.008], [0.426, 0.021], [0.845, -0.364], [0.715, 0.008],
           [0.942, 0.001], [0.732, 0.055], [0.771, 0.023], [0.486, 0.059], [1.304, -0.158], [1.557, -0.809], [0.675, 0.062], [1.07, 0.034],
           [1.034, 0.061], [0.362, 0.084], [1.017, 0.068], [1.074, 0.043], [0.822, 0.026], [1.253, -0.12], [0.725, 0.043], [0.628, 0.023],
           [0.597, 0.079], [0.728, 0.063], [0.873, 0.011], [1.112, -0.138], [1.258, 0.088], [0.709, 0.067], [1.15, -0.184], [0.965, -0.888],
           [1.058, 0.032], [1.01, -0.744], [0.232, 0.073], [1.273, -0.261], [0.694, 0.085], [0.871, 0.009], [1.475, 0.048], [0.847, 0.028],
           [0.607, 0.027], [0.769, 0.065], [0.526, 0.127], [1.243, -0.139], [1.176, -0.144], [0.389, 0.055], [0.563, -0.015], [0.4, 0.049],
           [0.618, -0.018], [1.492, -0.129], [0.571, 0.1], [0.477, 0.001], [0.914, 0.013], [0.684, 0.092], [1.477, -0.112], [0.482, 0.063],
           [0.417, 0.05], [1.201, 0.036], [0.482, 0.087], [1.039, -0.033], [1.041, 0.036], [0.742, 0.06], [0.595, 0.077], [0.941, 0.019],
           [0.572, 0.019], [1.032, -0.152], [0.432, 0.035], [0.565, 0.042], [0.455, 0.086], [0.928, 0.032], [0.431, 0.034], [1.24, -0.095],
           [0.923, -0.138], [0.558, 0.077], [0.583, 0.058], [0.459, 0.057], [0.49, 0.065], [1.068, -0.075], [0.863, 0.067], [0.507, 0.103],
           [0.652, 0.081], [1.402, 0.006], [0.784, 0.05], [0.531, 0.057], [0.862, 0.055], [0.369, 0.058], [1.176, -0.056], [0.563, 0.066],
           [0.542, 0.082], [0.773, 0.058], [0.577, -0.022], [1.353, 0.05], [0.487, -0.07], [0.796, -1.978], [0.989, 0.038], [0.563, 0.008],
           [0.469, 0.005], [1.642, 0.016], [0.864, 0.004], [0.502, 0.08], [0.913, -0.054], [0.587, 0.102], [1.056, -0.04], [0.753, 0.102],
           [0.705, 0.005], [0.86, 0.05], [1.67, 0.027], [0.611, 0.078], [0.478, 0.023], [0.948, 0.047], [1.242, -0.075], [0.605, 0.047],
           [1.288, 0.046], [0.98, -0.878], [0.395, 0.017], [0.536, 0.04], [0.77, 0.073], [0.982, 0.058], [0.851, 0.029], [0.426, 0.069],
           [0.555, 0.061], [1.244, -0.028], [1.441, -0.049], [0.922, -0.142], [0.529, 0.095], [1.051, -1.574], [0.973, -0.178], [0.599, 0.061],
           [0.622, 0.07], [0.386, 0.193], [0.562, 0.036], [1.293, -0.072], [0.946, 0.091], [0.911, -0.047], [0.453, 0.075], [1.44, -0.001],
           [1.223, 0.026], [0.726, 0.061], [1.15, 0.004], [1.321, 0.067], [0.487, 0.145], [1.478, -0.022], [0.565, 0.024], [0.827, 0.003],
           [0.432, 0.043], [1.073, 0.079], [0.464, -0.076], [1.51, -0.092], [0.317, 0.036], [0.512, 0.062], [1.587, -1.54], [0.318, 0.133],
           [0.674, 0.067], [0.552, 0.065], [0.798, 0.049], [0.374, 0.111], [0.604, 0.072], [0.745, 0.017], [1.028, 0.004], [0.559, 0.014],
           [0.805, -0.042], [0.892, -0.071], [0.372, 0.036], [0.921, -0.233], [1.309, 0.021], [0.815, 0.044], [0.879, 0.02], [0.457, -0.166],
           [1.24, -0.051], [0.446, 0.113], [1.056, 0.01], [0.563, 0.094], [0.67, -0.014], [1.053, -0.018], [0.676, 0.082], [0.553, 0.049],
           [0.589, 0.071], [0.507, 0.06], [0.968, 0.004], [0.407, 0.017], [1.547, 0.006], [0.5, 0.078], [1.084, 0.029], [0.914, -0.097],
           [0.883, 0.022], [1.1, 0.058], [0.367, 0.035], [0.414, 0.024], [1.134, -0.035], [1.167, -0.011], [0.445, 0.056], [0.933, -0.034],
           [0.621, 0.025], [0.509, 0.066], [1.192, -0.121], [0.507, 0.056], [1.336, -0.102], [0.559, 0.065], [0.456, 0.013], [0.371, 0.056],
           [1.476, -0.091], [1.13, 0.064], [0.792, 0.012], [0.636, 0.02], [0.28, 0.049], [0.857, 0.063], [1, 0.037], [0.908, 0.057],
           [0.625, 0.107], [1.222, -0.418], [0.318, 0.059], [1.016, 0.027], [1.185, 0.022], [0.944, 0.009], [0.412, 0.033], [0.635, -0.007],
           [1.109, 0.015], [0.628, 0.035], [0.397, 0.084], [0.866, -0.317], [0.638, 0.055], [1.156, -0.026], [0.505, -0.023], [1.398, 0.046],
           [0.725, 0.035], [1.575, 0.048], [0.793, 0.052], [0.444, 0.043], [0.53, 0.041], [1.287, 0.026], [1.351, 0.014], [0.713, -0.052],
           [0.37, -0.001], [1.396, -0.194], [0.585, 0.083], [1.653, -0.086], [1.343, -0.149], [0.948, 0.118], [0.442, -0.001], [0.893, -0.016],
           [0.498, 0.115], [0.509, 0.02], [1.146, 0.056], [0.682, 0.051], [0.416, 0.036], [1.449, -0.875], [1.654, -0.05], [1.258, -0.151],
           [0.699, 0.04]]
      - label: "TIC 38843858"
        style: points
        points:
          [[1.44, -0.031]]
      - label: "TIC 150247346 and TIC 401623248"
        style: points
        points:
          [[1.35, 0.007], [1.61, 0.038]]
      - label: "Median"
        style: line
        points:
          [[0.281, 0.049], [0.371, 0.047], [0.453, 0.053], [0.549, 0.051], [0.649, 0.046], [0.753, 0.033], [0.85, 0.023], [0.945, 0.002],
           [1.047, -0.016], [1.146, -0.024], [1.246, -0.022], [1.351, -0.046], [1.458, -0.06], [1.552, -0.038], [1.653, -0.074]]
---

## Findings

**The case gets stronger for two of the four systems and weaker for the brightest one. The companion masses depend on the mass of each giant, which the entry took from Gaia's star models. We weighed three of the giants with their pulsations in TESS data. We also measured how much light the companions give, after correcting Gaia's parallax.**

| | TIC 38843858 | TIC 150247346 | TIC 167525114 | TIC 401623248 |
|---|---|---|---|---|
| Giant mass, Gaia (Suns) | 1.34 | 1.32 | 1.42 | 0.98 |
| **Giant mass, pulsations** | **1.25 ± 0.07** | not found | **1.49 ± 0.08** | **1.22 ± 0.11** |
| Companion, entry (Suns) | 1.50 | 1.41 | 1.55 | 1.51 |
| **Companion, if dark** | **1.38 ± 0.04** | 1.35 ± 0.05 (Gaia giant mass) | **1.67 ± 0.06** | **1.61 ± 0.07** |
| Light from the companion | **2.2 ± 0.7%** | 1.7 ± 1.1% | −2.4 ± 2.0% | 1.3 ± 1.2% |
| Light of two equal dwarfs | 2.3% | 4.0% | 1.7% | 2.6% |
| Light of one normal dwarf | 25% | 39% | 13% | 16% |

- **TIC 167525114 and TIC 401623248:** if the companions are dark, they are above 1.4 Suns, the limit for a white dwarf, by 3 to 4 sigma. They would be neutron stars or pairs of white dwarfs. Two K dwarfs remain possible: they miss the measured light by only 2.0 and 1.1 sigma.
- **TIC 38843858 (TYC 8880-00532-1):** the entry puts this one forward for follow-up. Here a dark companion fits 3.1 sigma worse than one that gives 2.2% of the light. That is just what two K dwarfs of 0.72 Suns would give. If it is dark after all, its mass of 1.38 Suns allows a heavy white dwarf.
- **TIC 150247346:** not settled. Two equal dwarfs miss the light by 2.0 sigma, a dark companion by 1.5.
- **One normal star** as the companion is excluded in all four, as the entry says.

### The pulsations

| Giant | TESS sectors | Main frequency (µHz) | Spacing (µHz) | Spacing in each half of the data |
|---|---|---|---|---|
| TIC 38843858 | 42 | 139.6 ± 2.8 | 11.81 | 11.80, 11.80 |
| TIC 167525114 | 42 | 45.2 ± 0.9 | 4.67 | 4.66, 4.66 |
| TIC 401623248 | 8 | 44.5 ± 1.1 | 4.95 | 4.95, 4.94 |

Two sums give the mass: frequency with spacing, and frequency with the radius from the parallax. They give 1.15 and 1.29 Suns for TIC 38843858, 1.41 and 1.55 for TIC 167525114, and 1.07 and 1.30 for TIC 401623248. We use the weighted mean.

### The parallax offset

Gaia's parallaxes are slightly too small. This matters here, because a wrong distance looks like light from the companion. We measured the offset with other Gaia giants. Their orbits have a size on the sky and a size in kilometres from the speeds, and together these give a distance. A companion below 0.5 Suns gives almost no light, so nothing disturbs it.

482 such giants give **+0.053 ± 0.002 mas**. Gaia's own suggested value is 0.06. The value is nearly the same for bright and faint giants (0.049 to 0.052).

With no offset, TIC 167525114 would need −9% light and TIC 401623248 −3%, which makes no sense. So the offset is needed. But it is also what brings out the light in TIC 38843858.

The chart shows the same thing without our own orbit fits. Dark companions lie near +0.053. Companions that shine pull the points down. TIC 38843858 lies 3.0 sigma below the dark level.

## Earlier work on TIC 38843858

The entry says that Beck et al. (2024) list it as a pulsating giant. They also list its Gaia DR3 orbit (847 days, stretched by 0.57), so the pair was known. Mackereth et al. (2021) give a pulsation mass of 1.53 (1.42 to 1.62) Suns, from one method and 11 sectors. They used a spacing of 11.34 µHz. With about four times the data, the peaks clearly repeat every 11.8.

## Controls

- **Pulsations.** We ran 16 giants from Mackereth et al. through the same steps. Our frequencies are 1.007 times theirs (scatter 2.7%) and our spacings 1.003 times (scatter 1.8%). Their masses set our scale for the first sum.
- **Shuffled spectra.** For the three giants, none of 100 shuffled spectra matched the spacing as well as the real one.
- **Planted orbits.** We planted 60 dark and 60 shining companions in the data of TIC 38843858. 0% came back as 0.0 ± 0.8%, and 2% as 2.0 ± 0.7%. None of the 60 dark ones looked as bad as the real star does at Gaia's own offset.
- **Real giants.** Of the 482 giants with light companions, 2 lie more than 3.1 sigma below the dark level. So chance at this level is rare, about 1 in 240, and we looked at four systems.

## Tests that did not settle anything

- **TIC 150247346.** Its pulsations should lie near 230 µHz. We found nothing between 100 and 800 µHz. The star is fainter and its pulsations should be weak.
- **Known dark companions.** Gaia BH2 gives 0.3 ± 3.3% light. Gaia BH1 and NS1 are even less exact. This agrees with dark, but tests nothing at the 2% level.
- **TIC 193159062**, the system of Pieck that the entry checks. Its pulsations are too weak in 7 sectors: 80 of 100 shuffled spectra matched as well. We give no mass.
- **Offset from the 16 control giants.** It comes out as 0.089 ± 0.014 mas. But an error of 2 to 3% in their radii would explain the difference from 0.053.

## Limits

- The light in TIC 38843858 is a 3 sigma sign, not proof. It depends on the offset. Giants at similar distances (parallax 1.5 to 3 mas) give +0.043 ± 0.004 instead of +0.053. With that value the light drops to about 1.9%, or 2.7 sigma.
- The second mass sum is 5% too high for the control giants. We did not correct for this. It would lower the companion masses by about 2%.
- The masses that set our scale come from star models and scatter by 10%.
- "Two equal dwarfs" is one example. A white dwarf with a K dwarf would also give a few percent of light.
- We chose the giants with light companions as the reference after we saw how much the offset matters.

## Next steps

- Look for lines of two K dwarfs in TIC 38843858 in the near infrared, where they give a larger share of the light.
- Put TIC 167525114 and TIC 401623248 first in the search for neutron stars.
- Add the 9th TESS sector and later ones for TIC 401623248, whose mass is the least exact.
