---
parent: 210p-christensen-jwst-spherex-gaseous-water
id: water-and-carbon-dioxide-in-numbers
title: "210P in numbers: about 3 kilograms of water a second, and no carbon dioxide seen"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-02"
summary: "Two amounts this page leaves open, from the same Webb pictures: roughly 3 kilograms of water a second and no carbon dioxide, less than 1 molecule for 200 of water (with a reservation). That is as little as in the asteroid belt's comets, but proves no origin there."
evidence:
  - label: "Water, 17 February 2026"
    value: "2.4 to 3.7 kilograms a second, depending on circle and method. At three comets with printed amounts we read 0.5 to 1.6 times those"
  - label: "Carbon dioxide for 100 molecules of water"
    value: "-0.01 ± 0.04, at most 0.12 (circle of 1.0 arcseconds). -0.02 ± 0.16, at most 0.47 (0.3)"
  - label: "Measured again without names"
    value: "210P: 0.00 ± 0.05. Planted 0, 1, 2, 5 and 20 came back as 0.0, 1.1, 2.2, 5.6 and 22.4"
  - label: "Not a sign of birthplace by itself"
    value: "C/2025 K1 (ATLAS), from the Oort cloud: 0.03 ± 0.05"
  - label: "Weakest point"
    value: "Two of five comets with known answers missed our marks (3I/ATLAS, 133P). By one strict sentence of our plan the limit then doesn't count"
reproduce:
  command: python3 findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/check.py
  data_inputs: "The attached tables are enough (plain Python 3). They come from public James Webb Space Telescope cubes (programs 12499, 1252, 4250, 5551, 5094, 12488) in the MAST archive, and from SPHEREx images at IRSA"
  files:
    - path: findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/chart.csv
      label: The numbers in the chart
    - path: findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/README.md
      label: "Method, all tests, missed marks, changes, columns, sources"
    - path: findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/check.py
      label: "Counts the numbers of this text again (plain Python)"
    - path: findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/carbon-dioxide.csv
      label: "Water and carbon dioxide of all comets, both circles"
    - path: findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/spectra.csv
      label: "Webb's light of ten visits to eight comets, color by color"
    - path: findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/water.csv
      label: "Light of the water in six circles, 210P and 238P"
    - path: findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/nameless.csv
      label: "The nine spectra without names"
    - path: findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/second-count.csv
      label: "Second count: 18 ways to draw the background, and planted gas"
    - path: findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/spherex.csv
      label: "SPHEREx, four colors, 12 February 2026"
    - path: findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/from_cubes.py
      label: "Webb's cubes to spectra.csv"
    - path: findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/water_210p.py
      label: "Water by adding up the light, and the comparison with SPHEREx"
    - path: findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/second_count.py
      label: "The second count, from the cubes"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/210p-christensen-jwst-spherex-gaseous-water/code/water-and-carbon-dioxide-in-numbers/chart.csv", "x": "color_micrometers", "line": ["light"], "by": "comet"}
    mode: "scatter"
    x_label: "Color (micrometers)"
    y_label: "Light, top of each comet's water = 1"
    highlight_x: [4.2, 4.32]
    series:
      - label: "22P, ordinary"
        style: line
        points:
          [[2.428, 0.06], [2.442, 0.061], [2.458, 0.045], [2.507, 0.049], [2.527, 0.027], [2.538, 0.032], [2.553, 0.023], [2.592, 0.025],
           [2.598, 0.035], [2.603, 0.064], [2.607, 0.13], [2.612, 0.233], [2.623, 0.513], [2.627, 0.627], [2.632, 0.686], [2.638, 0.678],
           [2.643, 0.623], [2.647, 0.551], [2.652, 0.501], [2.658, 0.509], [2.663, 0.594], [2.667, 0.734], [2.672, 0.89], [2.678, 1.025],
           [2.683, 1.12], [2.697, 1.307], [2.703, 1.352], [2.708, 1.34], [2.712, 1.213], [2.717, 0.992], [2.723, 0.73], [2.728, 0.508],
           [2.732, 0.339], [2.737, 0.23], [2.743, 0.173], [2.748, 0.147], [2.752, 0.137], [2.768, 0.135], [2.783, 0.102], [2.788, 0.101],
           [2.803, 0.12], [2.808, 0.114], [2.817, 0.086], [2.828, 0.086], [2.833, 0.08], [2.857, -0.011], [2.868, -0.023], [2.873, -0.035],
           [2.897, -0.04], [2.913, -0.063], [2.922, -0.066], [3.962, -0.187], [3.967, -0.165], [3.973, -0.166], [3.978, -0.155], [3.982, -0.126],
           [3.993, -0.115], [3.998, -0.094], [4.013, -0.047], [4.018, -0.022], [4.022, -0.007], [4.032, -0.005], [4.043, 0.014], [4.048, 0.031],
           [4.058, 0.051], [4.072, 0.105], [4.077, 0.115], [4.088, 0.108], [4.103, 0.122], [4.112, 0.158], [4.138, 0.22], [4.143, 0.215],
           [4.147, 0.196], [4.152, 0.201], [4.157, 0.23], [4.168, 0.229], [4.173, 0.247], [4.183, 0.234], [4.188, 0.247], [4.192, 0.25],
           [4.197, 0.263], [4.207, 0.277], [4.213, 0.32], [4.218, 0.41], [4.223, 0.593], [4.228, 1.021], [4.232, 1.951], [4.237, 3.473],
           [4.242, 5.226], [4.247, 6.611], [4.253, 7.41], [4.258, 7.666], [4.263, 7.18], [4.268, 5.662], [4.272, 3.681], [4.277, 2.185],
           [4.282, 1.344], [4.287, 0.968], [4.293, 0.778], [4.298, 0.691], [4.303, 0.632], [4.308, 0.538], [4.312, 0.416], [4.317, 0.349],
           [4.332, 0.247], [4.338, 0.232], [4.343, 0.241], [4.353, 0.223], [4.362, 0.271], [4.367, 0.265], [4.372, 0.273], [4.378, 0.272],
           [4.393, 0.203], [4.402, 0.181], [4.412, 0.14], [4.423, 0.118], [4.428, 0.142], [4.433, 0.149], [4.442, 0.113], [4.447, 0.076],
           [4.452, 0.062], [4.457, 0.07], [4.473, 0.05], [4.478, 0.034], [4.487, 0.027], [4.492, 0.014], [4.497, 0.01], [4.503, 0.016],
           [4.513, 0.004], [4.518, -0.019], [4.527, -0.048], [4.532, -0.04], [4.537, -0.057], [4.543, -0.094], [4.548, -0.106], [4.553, -0.102],
           [4.558, -0.116]]
      - label: "238P, asteroid belt"
        style: line
        points:
          [[2.428, 0.086], [2.433, 0.071], [2.438, 0.097], [2.442, 0.06], [2.447, 0.057], [2.453, 0.049], [2.458, 0.035], [2.467, -0.028],
           [2.473, -0.031], [2.482, 0.014], [2.487, 0.008], [2.493, 0.024], [2.498, 0.042], [2.502, 0.03], [2.507, 0.011], [2.522, 0.09],
           [2.527, 0.076], [2.533, 0.023], [2.538, -0.006], [2.542, 0.016], [2.547, 0.023], [2.553, 0.038], [2.562, 0.033], [2.567, 0.072],
           [2.572, 0.073], [2.578, 0.094], [2.583, 0.102], [2.587, 0.091], [2.592, 0.076], [2.598, 0.068], [2.603, 0.062], [2.607, 0.096],
           [2.612, 0.151], [2.618, 0.284], [2.623, 0.434], [2.627, 0.606], [2.632, 0.71], [2.638, 0.792], [2.643, 0.767], [2.647, 0.702],
           [2.652, 0.596], [2.658, 0.544], [2.663, 0.555], [2.667, 0.652], [2.672, 0.81], [2.678, 0.953], [2.683, 1.086], [2.688, 1.163],
           [2.692, 1.192], [2.697, 1.25], [2.703, 1.306], [2.708, 1.309], [2.712, 1.217], [2.717, 1.082], [2.723, 0.83], [2.728, 0.62],
           [2.732, 0.384], [2.737, 0.213], [2.743, 0.129], [2.748, 0.088], [2.752, 0.069], [2.757, 0.073], [2.763, 0.08], [2.768, 0.081],
           [2.772, 0.079], [2.777, 0.105], [2.783, 0.107], [2.788, 0.125], [2.792, 0.109], [2.797, 0.127], [2.803, 0.124], [2.808, 0.131],
           [2.812, 0.124], [2.817, 0.125], [2.822, 0.118], [2.828, 0.1], [2.833, 0.107], [2.837, 0.093], [2.842, 0.097], [2.848, 0.083],
           [2.853, 0.06], [2.857, 0.046], [2.862, -0.029], [2.868, -0.068], [2.873, -0.077], [2.877, -0.057], [2.882, -0.079], [2.888, -0.065],
           [2.893, -0.07], [2.897, -0.07], [2.902, -0.077], [2.908, -0.074], [2.913, -0.053], [2.917, -0.073], [2.922, -0.06], [3.962, -0.022],
           [3.967, -0.008], [3.973, -0.011], [3.978, -0.032], [3.982, -0.022], [3.987, 0.028], [3.993, -0.013], [3.998, -0.063], [4.003, -0.04],
           [4.008, -0.024], [4.013, -0.073], [4.018, -0.03], [4.022, 0.031], [4.027, 0.029], [4.032, 0.078], [4.037, -0.019], [4.043, -0.083],
           [4.048, -0.012], [4.053, -0.022], [4.058, -0.01], [4.062, -0.043], [4.067, -0.06], [4.072, 0.004], [4.077, 0.055], [4.082, 0.113],
           [4.088, 0.027], [4.093, 0.013], [4.098, -0.011], [4.103, 0.086], [4.107, 0.129], [4.112, 0.003], [4.117, -0.024], [4.122, 0.045],
           [4.128, 0.015], [4.133, 0.024], [4.138, 0.08], [4.143, 0.075], [4.152, 0.028], [4.157, 0.076], [4.162, 0.076], [4.168, 0.016],
           [4.173, -0.072], [4.178, -0.086], [4.183, -0.03], [4.188, -0.033], [4.192, -0.093], [4.197, -0.035], [4.202, 0.005], [4.207, -0.031],
           [4.213, -0.049], [4.218, -0.027], [4.223, 0.034], [4.228, 0.109], [4.232, 0.044], [4.237, 0.014], [4.242, 0.063], [4.247, -0.012],
           [4.253, -0.043], [4.258, -0.055], [4.263, 0.01], [4.268, 0.03], [4.272, -0.096], [4.277, -0.084], [4.282, -0.07], [4.287, -0.047],
           [4.293, -0.061], [4.298, -0.042], [4.303, 0.05], [4.308, 0.062], [4.312, -0.007], [4.317, -0.038], [4.322, 0.025], [4.327, 0.023],
           [4.332, -0.014], [4.338, -0.021], [4.343, 0.045], [4.348, -0.002], [4.353, -0.014], [4.357, 0.076], [4.362, -0.016], [4.367, -0.117],
           [4.372, -0.015], [4.378, -0.02], [4.383, -0.017], [4.388, -0.001], [4.393, -0.097], [4.397, -0.048], [4.402, -0.033], [4.407, -0.095],
           [4.412, -0.007], [4.418, 0.007], [4.423, -0.005], [4.428, 0.06], [4.433, -0.071], [4.438, -0.019], [4.442, 0.121], [4.447, 0.039],
           [4.452, 0.014], [4.457, 0.07], [4.463, 0.11], [4.468, 0.043], [4.473, -0.11], [4.478, -0.13], [4.482, -0.083], [4.487, -0.051],
           [4.492, -0.01], [4.497, -0.015], [4.503, -0.069], [4.508, -0.127], [4.513, -0.107], [4.518, -0.012], [4.522, 0.057], [4.527, 0.074],
           [4.532, 0.116], [4.537, 0.105], [4.543, 0.01], [4.548, -0.001], [4.553, 0.12], [4.558, 0.043]]
      - label: "C/2025 K1, Oort cloud"
        style: line
        points:
          [[2.428, 0.072], [2.442, 0.061], [2.453, 0.06], [2.467, 0.052], [2.473, 0.052], [2.493, 0.045], [2.498, 0.046], [2.502, 0.045],
           [2.507, 0.049], [2.513, 0.047], [2.522, 0.04], [2.533, 0.037], [2.542, 0.032], [2.547, 0.028], [2.558, 0.024], [2.562, 0.028],
           [2.572, 0.03], [2.578, 0.025], [2.592, 0.023], [2.598, 0.024], [2.603, 0.03], [2.607, 0.057], [2.612, 0.116], [2.618, 0.213],
           [2.623, 0.371], [2.627, 0.532], [2.632, 0.652], [2.638, 0.732], [2.643, 0.739], [2.647, 0.686], [2.652, 0.579], [2.658, 0.498],
           [2.663, 0.477], [2.667, 0.569], [2.672, 0.716], [2.678, 0.885], [2.683, 1.063], [2.688, 1.181], [2.692, 1.24], [2.697, 1.294],
           [2.703, 1.34], [2.708, 1.381], [2.712, 1.344], [2.717, 1.232], [2.723, 1.021], [2.728, 0.741], [2.732, 0.49], [2.737, 0.309],
           [2.743, 0.194], [2.748, 0.151], [2.752, 0.134], [2.757, 0.123], [2.763, 0.122], [2.768, 0.123], [2.772, 0.121], [2.777, 0.114],
           [2.783, 0.1], [2.788, 0.088], [2.792, 0.088], [2.803, 0.115], [2.808, 0.12], [2.812, 0.112], [2.817, 0.097], [2.822, 0.078],
           [2.828, 0.062], [2.837, 0.044], [2.842, 0.033], [2.848, 0.018], [2.853, -0.002], [2.857, -0.02], [2.868, -0.046], [2.877, -0.056],
           [2.888, -0.062], [2.893, -0.057], [2.902, -0.055], [2.908, -0.057], [2.922, -0.07], [3.962, -0.009], [3.973, -0.007], [3.978, -0.01],
           [3.982, -0.015], [3.987, -0.016], [3.993, -0.01], [3.998, -0.011], [4.008, -0.008], [4.013, -0.003], [4.018, 0.004], [4.022, -0.003],
           [4.037, -0.004], [4.048, 0], [4.053, 0.008], [4.058, 0.011], [4.062, 0.007], [4.067, 0.005], [4.077, 0.008], [4.082, -0.001],
           [4.088, 0.003], [4.093, 0.014], [4.098, 0.012], [4.103, 0.012], [4.117, 0.016], [4.122, 0.014], [4.128, 0.009], [4.138, 0.014],
           [4.143, 0.006], [4.147, 0.002], [4.152, 0.009], [4.157, 0.014], [4.178, 0.003], [4.188, 0.009], [4.192, -0.003], [4.197, -0.003],
           [4.202, 0.006], [4.207, 0], [4.213, -0.011], [4.228, -0.006], [4.242, 0.011], [4.247, 0.014], [4.253, 0.01], [4.263, 0.01],
           [4.268, 0.012], [4.272, 0.012], [4.277, 0.008], [4.282, -0.001], [4.287, -0.004], [4.298, -0.005], [4.303, -0.008], [4.308, -0.008],
           [4.312, -0.01], [4.317, -0.019], [4.322, -0.025], [4.327, -0.008], [4.332, 0.006], [4.338, 0.001], [4.343, -0.002], [4.348, 0.006],
           [4.353, 0.001], [4.357, -0.009], [4.362, -0.011], [4.367, -0.011], [4.372, -0.005], [4.378, -0.003], [4.383, -0.006], [4.388, -0.007],
           [4.393, -0.017], [4.397, -0.023], [4.402, -0.016], [4.407, -0.007], [4.412, -0.006], [4.418, -0.003], [4.423, 0.002], [4.428, -0.007],
           [4.433, -0.002], [4.438, 0.005], [4.442, 0.005], [4.447, 0.008], [4.452, 0.006], [4.457, 0.007], [4.468, -0.001], [4.473, 0.001],
           [4.478, -0.005], [4.482, -0.001], [4.487, -0.001], [4.492, 0.014], [4.497, 0.022], [4.503, 0], [4.508, -0.008], [4.513, -0.007],
           [4.518, -0.002], [4.527, 0.013], [4.532, 0.025], [4.537, 0.026], [4.543, 0.013], [4.548, -0.003], [4.553, -0.011], [4.558, -0.01]]
      - label: "210P"
        style: line
        points:
          [[2.428, 0.066], [2.442, 0.064], [2.447, 0.061], [2.462, 0.059], [2.473, 0.052], [2.487, 0.048], [2.502, 0.047], [2.513, 0.043],
           [2.527, 0.041], [2.533, 0.039], [2.547, 0.029], [2.558, 0.027], [2.567, 0.028], [2.583, 0.025], [2.592, 0.025], [2.598, 0.03],
           [2.603, 0.041], [2.607, 0.068], [2.612, 0.124], [2.618, 0.232], [2.623, 0.372], [2.627, 0.52], [2.632, 0.648], [2.638, 0.721],
           [2.643, 0.727], [2.647, 0.666], [2.652, 0.574], [2.658, 0.501], [2.663, 0.493], [2.667, 0.573], [2.672, 0.72], [2.678, 0.897],
           [2.683, 1.057], [2.688, 1.172], [2.692, 1.246], [2.697, 1.302], [2.703, 1.349], [2.708, 1.377], [2.712, 1.345], [2.717, 1.223],
           [2.723, 1.007], [2.728, 0.755], [2.732, 0.506], [2.737, 0.309], [2.743, 0.197], [2.748, 0.141], [2.752, 0.119], [2.757, 0.112],
           [2.772, 0.104], [2.777, 0.098], [2.788, 0.081], [2.792, 0.081], [2.803, 0.104], [2.808, 0.109], [2.812, 0.106], [2.817, 0.093],
           [2.822, 0.076], [2.828, 0.062], [2.833, 0.055], [2.837, 0.051], [2.842, 0.042], [2.848, 0.026], [2.857, -0.013], [2.862, -0.031],
           [2.868, -0.042], [2.873, -0.048], [2.877, -0.051], [2.882, -0.052], [2.888, -0.048], [2.893, -0.048], [2.897, -0.05], [2.902, -0.054],
           [2.913, -0.058], [2.917, -0.064], [2.922, -0.066], [3.967, 0.009], [3.978, -0.006], [3.982, -0.002], [3.987, 0.005], [3.993, 0],
           [3.998, 0], [4.003, -0.007], [4.008, -0.011], [4.013, -0.006], [4.018, 0.001], [4.022, -0.002], [4.027, -0.011], [4.032, -0.01],
           [4.037, -0.003], [4.043, 0.002], [4.048, 0.005], [4.058, 0.001], [4.072, -0.002], [4.077, -0.001], [4.082, -0.004], [4.088, 0.001],
           [4.098, 0.003], [4.103, 0.008], [4.107, 0], [4.112, -0.011], [4.117, -0.009], [4.122, -0.001], [4.128, 0.01], [4.133, 0.014],
           [4.138, 0.008], [4.143, 0.005], [4.147, -0.002], [4.152, -0.005], [4.157, -0.001], [4.162, -0.003], [4.168, 0], [4.173, -0.004],
           [4.178, -0.001], [4.188, 0.01], [4.202, 0.017], [4.207, 0.018], [4.218, -0.003], [4.228, -0.017], [4.232, -0.008], [4.242, 0.003],
           [4.253, 0.001], [4.258, 0.006], [4.263, 0.007], [4.268, -0.003], [4.282, -0.003], [4.287, -0.015], [4.293, -0.019], [4.298, -0.014],
           [4.303, -0.006], [4.308, -0.002], [4.312, 0], [4.317, 0.012], [4.322, 0.01], [4.327, 0], [4.332, 0.008], [4.338, 0.01],
           [4.343, -0.003], [4.348, -0.009], [4.353, -0.01], [4.357, -0.006], [4.362, -0.005], [4.367, -0.012], [4.372, -0.006], [4.378, -0.005],
           [4.383, -0.011], [4.388, -0.013], [4.393, -0.011], [4.397, -0.005], [4.402, -0.007], [4.407, -0.002], [4.412, -0.012], [4.418, -0.012],
           [4.423, 0.008], [4.428, 0.003], [4.433, 0.001], [4.438, 0.006], [4.442, 0.005], [4.447, 0.007], [4.452, 0.007], [4.457, 0.014],
           [4.463, 0.013], [4.468, 0.007], [4.473, -0.003], [4.478, -0.007], [4.482, 0], [4.487, 0.005], [4.492, 0.002], [4.497, 0.01],
           [4.503, 0.001], [4.508, -0.013], [4.513, -0.009], [4.518, -0.007], [4.522, -0.008], [4.527, 0.012], [4.532, 0.024], [4.537, 0.029],
           [4.543, 0.025], [4.553, -0.018], [4.558, -0.041]]
---

**This page shows water at 210P and leaves two amounts open. We add them from the same Webb pictures. On 17 February 2026 the comet gave off roughly 3 kilograms of water a second, good to about a factor of two. We see no carbon dioxide, the gas of dry ice: less than 1 molecule for 200 of water.** Ordinary comets give off [2 to 30 for 100](https://arxiv.org/abs/2209.09985).

**By one strict sentence of our own plan this limit doesn't count,** because two test comets missed their marks. We say below why we still give it.

## Is it a runaway from the asteroid belt?

The belt's icy bodies lack this gas, too. That is why Qicheng Zhang, Matthew Knight and Quanzhi Ye [pointed Webb at 210P](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/12499/). It fits, but proves nothing: C/2025 K1 (ATLAS), a newcomer from the far Oort cloud, shows as little.

| Comet | Comes from | Carbon dioxide for 100 of water | At most | Printed by others |
|---|---|--:|--:|--:|
| **210P** | Jupiter family | -0.01 ± 0.04 | **0.12** | none found |
| 238P | asteroid belt | -0.10 ± 0.18 | 0.53 | [below 0.7](https://www.nature.com/articles/s41586-023-06152-y) |
| 358P | asteroid belt | 0.21 ± 0.24 | 0.92 | [below 0.2](https://arxiv.org/abs/2411.07435) |
| C/2025 K1, main piece | Oort cloud | 0.03 ± 0.05 | 0.18 | none found |
| 22P | Jupiter family | 22 ± 8 | | 18 in 2009 |

*One program for all. "At most" is the value (at least 0) plus three errors, in the better of two circles. In the chart, carbon dioxide's color is shaded.*

K1 is an odd comet. It was [short of other carbon gases](https://arxiv.org/abs/2511.19707) before it came near the Sun, passed it at a third of the Earth's distance, and broke apart two months before these pictures.

## What "1 for 200" rests on

- **The larger circle,** 1.0 arcseconds or 900 kilometers. The smaller one (0.3) allows 0.47, just inside.
- **The background:** another agent went back to Webb's pictures with a program of its own and drew the light under the band in 18 ways. At most 0.29 came out in the larger circle, 0.55 in the smaller.
- **Planted gas:** half a molecule for 100, added to 210P's own light, came back as 0.45 ± 0.07.
- **The water:** if ours were 1.6 times too high, the limits would be 0.19 and 0.75. Then only the larger circle holds.
- The gas is so thin that it doesn't shade itself.

## The water

The light agrees with this page. With nearly its recipe (sky from a ring around the comet) we get 0.99 × 10⁻¹⁸ W/m² from 2.60 to 2.76 micrometers; the page has 1.02. With the sky from Webb's empty pointing it is 1.2 to 1.4, because the comet's cloud fills the picture and a ring takes part of it away. For an amount we need the second way.

In circles of 0.2 to 1.0 arcseconds that makes 2.4 to 3.1 kilograms a second when we add up the light, and 3.3 to 3.7 with a bell curve. At comets with printed amounts the bell curve reads 1.4 to 1.6 times too high (238P) or only 0.5 to 0.6 of it (358P). Hence the factor of two.

SPHEREx, six days earlier, needs 1.6 to 1.75 times as much water. The smaller distance from the Sun explains a tenth. The rest may be a real change, the comet's turning, or water from icy grains farther out.

## Tests

| Test, mark set beforehand | Result |
|---|---|
| 22P: 12 to 36 | 19.8 and 22.4 |
| 238P and 358P: at most 1.5 | 0.53 and 0.92 |
| 133P: at most 1.5 | **missed:** 3.4 and 2.8 |
| 3I/ATLAS: 530 to 1,040 | **missed:** 244 and 302 |
| Without names: planted 0, 1, 2, 5, 20 | 0.0, 1.1, 2.2, 5.6, 22.4 |
| 210P without names: below 1.5 | 0.00 ± 0.05 |

We had seen Webb's light of 210P, 238P and 22P before we set these marks, so they were no blind test.

At 133P the bright nucleus drowns the gas. At 3I the water lies on a deep ice band that our straight line doesn't follow. Neither is so at 210P. Even if our ratio were as much too low as 3I's (up to 3.3 times), 210P would stay at 0.4. Whoever prefers the strict sentence should read 210P as "not shown by us".

## Still open

- It is one day and one telescope. Our check with SPHEREx failed its own test, so it says nothing about carbon dioxide.
- 210P, too, had been close to the Sun, in November. Whether heat used up its dry ice, we can't tell.
- At K1 a trace near 0.1 isn't ruled out.

On 2 January 2027 we found neither amount printed for 210P in any of the places asked (see README).

Webb's pictures: Qicheng Zhang (program 12499), Michael Kelley (1252), Henry Hsieh (4250, 5551), Bryce Bolin (12488), Martin Cordiner (5094).

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
