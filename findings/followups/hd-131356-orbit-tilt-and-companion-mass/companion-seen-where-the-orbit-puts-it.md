---
parent: hd-131356-orbit-tilt-and-companion-mass
id: companion-seen-where-the-orbit-puts-it
title: "EN TrA: the companion was seen where the orbit puts it, and the dust disc shares the orbit plane"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "An interferometer (VLTI, 2021) saw the companion of EN TrA at 203 degrees; the Gaia orbit, fitted without it, gives 205. The dust disc lies within about 8 to 14 degrees of the orbit plane. The tilt holds. The seen gap allows a companion of 2.3 to 4.1 Suns."
reproduce:
  command: cd findings/followups/hd-131356-orbit-tilt-and-companion-mass/code/companion-seen-where-the-orbit-puts-it && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-131356-orbit-tilt-and-companion-mass/code/companion-seen-where-the-orbit-puts-it/chart.csv
      label: The numbers in the chart
    - path: findings/followups/hd-131356-orbit-tilt-and-companion-mass/code/companion-seen-where-the-orbit-puts-it/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-131356-orbit-tilt-and-companion-mass/code/companion-seen-where-the-orbit-puts-it/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-131356-orbit-tilt-and-companion-mass/code/companion-seen-where-the-orbit-puts-it/orbit.py
      label: "Cleans the Gaia positions"
    - path: findings/followups/hd-131356-orbit-tilt-and-companion-mass/code/companion-seen-where-the-orbit-puts-it/orb.py
      label: "Orbit from positions, speeds and the published orbit"
    - path: findings/followups/hd-131356-orbit-tilt-and-companion-mass/code/companion-seen-where-the-orbit-puts-it/orb.txt
      label: "Output"
    - path: findings/followups/hd-131356-orbit-tilt-and-companion-mass/code/companion-seen-where-the-orbit-puts-it/test.py
      label: "Orbit against the interferometer; masses"
    - path: findings/followups/hd-131356-orbit-tilt-and-companion-mass/code/companion-seen-where-the-orbit-puts-it/test.txt
      label: "Output"
    - path: findings/followups/hd-131356-orbit-tilt-and-companion-mass/code/companion-seen-where-the-orbit-puts-it/ctrl.py
      label: "Controls"
    - path: findings/followups/hd-131356-orbit-tilt-and-companion-mass/code/companion-seen-where-the-orbit-puts-it/ctrl.txt
      label: "Output"
    - path: findings/followups/hd-131356-orbit-tilt-and-companion-mass/code/companion-seen-where-the-orbit-puts-it/nights.txt
      label: "Nights of the interferometer"
  data_inputs: "Gaia DR4 positions, speeds and brightness (ESA); published speed orbit (arXiv:1810.01842); VLTI/PIONIER results (arXiv:2605.13445, arXiv:1909.03692); observing log (ESO archive)"
evidence:
  - label: "Direction of the companion, early 2021"
    value: "seen at 203.1 +- 0.8 degrees; 204.7 +- 1.2 expected from the orbit"
  - label: "Tilt of the orbit"
    value: "135.3 +- 1.1 degrees"
  - label: "Angle between the dust disc and the orbit"
    value: "8 (4 to 12) or 14 (13 to 16) degrees, for two published disc fits"
  - label: "Companion mass with the star free"
    value: "2.7 (2.3 to 3.1) or 3.5 (3.1 to 4.1) Suns, with and without the parallax correction"
  - label: "Companion mass for a star of 0.6 Suns"
    value: "2.6 (2.4 to 2.8) Suns"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/hd-131356-orbit-tilt-and-companion-mass/code/companion-seen-where-the-orbit-puts-it/chart.csv", "x": "x", "y": ["s3", "s4"], "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "East of the centre of mass (mas)"
    y_label: "North of the centre of mass (mas)"
    series:
      - label: "Star, expected in early 2021"
        style: points
        points:
          [[0.5141, 1.1143]]
      - label: "Companion, as seen from that star"
        style: points
        points:
          [[-0.1859, -0.5357]]
      - label: "Star, orbit from Gaia"
        style: line
        points:
          [[-0.5835, -0.1463], [-0.5831, -0.0831], [-0.5794, -0.2085], [-0.5785, -0.0192], [-0.5708, -0.269], [-0.5699, 0.0447], [-0.5576, -0.3273], [-0.5575, 0.1084],
           [-0.5416, 0.1714], [-0.5399, -0.383], [-0.5224, 0.2334], [-0.5178, -0.4355], [-0.5002, 0.2941], [-0.4914, -0.4844], [-0.4753, 0.3532], [-0.4609, -0.5294],
           [-0.4481, 0.4105], [-0.4266, -0.57], [-0.4187, 0.4658], [-0.3889, -0.606], [-0.3874, 0.5191], [-0.3545, 0.5701], [-0.3482, -0.6373], [-0.3201, 0.6189],
           [-0.3049, -0.6638], [-0.2845, 0.6653], [-0.2594, -0.6855], [-0.248, 0.7093], [-0.212, -0.7024], [-0.2105, 0.751], [-0.1724, 0.7902], [-0.1632, -0.7146],
           [-0.1338, 0.827], [-0.1134, -0.7223], [-0.0948, 0.8614], [-0.0629, -0.7257], [-0.0555, 0.8935], [-0.016, 0.9232], [-0.012, -0.7249], [0.0234, 0.9506],
           [0.0389, -0.7203], [0.0629, 0.9757], [0.0896, -0.712], [0.1021, 0.9985], [0.1399, -0.7003], [0.1412, 1.0192], [0.1799, 1.0377], [0.1896, -0.6854],
           [0.2183, 1.0541], [0.2385, -0.6677], [0.2563, 1.0684], [0.2864, -0.6472], [0.2937, 1.0807], [0.3307, 1.091], [0.3333, -0.6243], [0.367, 1.0994],
           [0.3789, -0.5992], [0.4027, 1.1059], [0.4233, -0.572], [0.4378, 1.1105], [0.4663, -0.543], [0.4721, 1.1133], [0.5057, 1.1143], [0.5079, -0.5124],
           [0.5384, 1.1136], [0.548, -0.4802], [0.5704, 1.1113], [0.5866, -0.4468], [0.6016, 1.1073], [0.6237, -0.4121], [0.6318, 1.1017], [0.6592, -0.3764],
           [0.6612, 1.0945], [0.6896, 1.0858], [0.6931, -0.3399], [0.7171, 1.0756], [0.7254, -0.3025], [0.7437, 1.064], [0.7561, -0.2645], [0.7692, 1.0509],
           [0.7853, -0.2259], [0.7938, 1.0365], [0.8128, -0.1868], [0.8173, 1.0207], [0.8387, -0.1474], [0.8397, 1.0037], [0.8611, 0.9853], [0.8631, -0.1077],
           [0.8815, 0.9657], [0.8858, -0.0678], [0.9007, 0.9449], [0.907, -0.0278], [0.9188, 0.9229], [0.9266, 0.0123], [0.9357, 0.8998], [0.9447, 0.0523],
           [0.9515, 0.8756], [0.9612, 0.0923], [0.9662, 0.8503], [0.9762, 0.1321], [0.9796, 0.824], [0.9897, 0.1717], [0.9919, 0.7966], [1.0017, 0.211],
           [1.0029, 0.7683], [1.0122, 0.2501], [1.0127, 0.739], [1.0213, 0.2888], [1.0213, 0.7089], [1.0286, 0.6778], [1.0289, 0.327], [1.0346, 0.6459],
           [1.035, 0.3648], [1.0394, 0.6132], [1.0398, 0.4022], [1.0428, 0.5798], [1.0431, 0.4389], [1.0449, 0.5456], [1.0451, 0.4751], [1.0457, 0.5107]]
      - label: "Companion, same orbit scaled to the seen gap"
        style: line
        points:
          [[-0.4796, -0.2342], [-0.4793, -0.2179], [-0.4792, -0.2502], [-0.4784, -0.2013], [-0.4783, -0.2659], [-0.4769, -0.1844], [-0.4767, -0.2812], [-0.4747, -0.1673],
           [-0.4745, -0.2962], [-0.4719, -0.15], [-0.4717, -0.3109], [-0.4684, -0.1324], [-0.4684, -0.3251], [-0.4645, -0.3389], [-0.4642, -0.1147], [-0.46, -0.3524],
           [-0.4594, -0.0968], [-0.4549, -0.3653], [-0.4539, -0.0787], [-0.4493, -0.3779], [-0.4477, -0.0606], [-0.4431, -0.39], [-0.4408, -0.0423], [-0.4364, -0.4016],
           [-0.4332, -0.024], [-0.4291, -0.4127], [-0.425, -0.0056], [-0.4214, -0.4233], [-0.416, 0.0128], [-0.4131, -0.4334], [-0.4063, 0.0311], [-0.4043, -0.4429],
           [-0.3958, 0.0494], [-0.3949, -0.4519], [-0.3851, -0.4603], [-0.3847, 0.0676], [-0.3748, -0.4681], [-0.3728, 0.0857], [-0.364, -0.4754], [-0.3601, 0.1036],
           [-0.3528, -0.482], [-0.3468, 0.1213], [-0.3411, -0.488], [-0.3327, 0.1387], [-0.3289, -0.4933], [-0.3179, 0.1559], [-0.3163, -0.498], [-0.3032, -0.502],
           [-0.3023, 0.1726], [-0.2898, -0.5052], [-0.286, 0.189], [-0.2759, -0.5078], [-0.269, 0.2049], [-0.2616, -0.5097], [-0.2513, 0.2202], [-0.2469, -0.5107],
           [-0.2329, 0.235], [-0.2319, -0.5111], [-0.2165, -0.5106], [-0.2138, 0.249], [-0.2008, -0.5093], [-0.1941, 0.2623], [-0.1847, -0.5072], [-0.1738, 0.2748],
           [-0.1683, -0.5042], [-0.1528, 0.2863], [-0.1516, -0.5004], [-0.1347, -0.4956], [-0.1314, 0.2968], [-0.1175, -0.49], [-0.1094, 0.3062], [-0.1001, -0.4834],
           [-0.087, 0.3143], [-0.0825, -0.4759], [-0.0647, -0.4674], [-0.0642, 0.3212], [-0.0468, -0.458], [-0.0411, 0.3265], [-0.0288, -0.4475], [-0.0178, 0.3303],
           [-0.0107, -0.436], [0.0055, 0.3325], [0.0074, -0.4234], [0.0254, -0.4098], [0.0288, 0.3328], [0.0435, -0.3951], [0.052, 0.3313], [0.0614, -0.3793],
           [0.0748, 0.3277], [0.0791, -0.3624], [0.0965, -0.3444], [0.0972, 0.3221], [0.1137, -0.3253], [0.1189, 0.3144], [0.1305, -0.3051], [0.1398, 0.3045],
           [0.1468, -0.2838], [0.1597, 0.2923], [0.1626, -0.2615], [0.1777, -0.2381], [0.1784, 0.2779], [0.192, -0.2136], [0.1957, 0.2614], [0.2055, -0.1883],
           [0.2114, 0.2428], [0.218, -0.162], [0.2253, 0.2222], [0.2294, -0.1349], [0.2375, 0.1997], [0.2396, -0.1071], [0.2476, 0.1757], [0.2484, -0.0786],
           [0.2557, -0.0497], [0.2557, 0.1501], [0.2614, -0.0205], [0.2618, 0.1234], [0.2653, 0.0088], [0.2657, 0.0956], [0.2674, 0.0381], [0.2676, 0.0671]]
---

## Findings

**The tilt in the entry holds up against a measurement that owes nothing to Gaia. An interferometer in Chile (VLTI/PIONIER) saw a faint source next to EN TrA in early 2021. It lies in the direction where Gaia's orbit puts the companion, within 2 degrees. The ring of dust around the pair also lies close to the plane of the orbit.**

The interferometer papers (Kluska et al. 2019; arXiv:2605.13445, 2026) did not have a full orbit for this star. The entry does not mention them. We put the two together.

| | From the orbit | Seen by the interferometer |
|---|---|---|
| Direction of the companion, early 2021 | **204.7 ± 1.2 degrees** | **203.1 ± 0.8 degrees** |
| Direction of the star from the middle of the system, 2014 | 235 ± 3 degrees | 260 (239 to 274) degrees |
| Tilt from face-on | 44.7 ± 1.1 degrees | dust ring: 50 (46 to 53) or 59 ± 1 degrees |
| Direction of the long axis | 32 ± 2 degrees | dust ring: 37 (30 to 42) or 32.5 ± 2 degrees |
| Side further from us | north-west | dust ring: north-west (the brighter side) |

The two values for the ring come from two ways of fitting the same data in the 2026 paper. With them the ring is 8 (4 to 12) or 14 (13 to 16) degrees from the orbit plane. The paper says that its direct image reads the tilt about 7 degrees too low, so the second value may be nearer the truth. A ring with a random direction would come within 14 degrees in only about 1.6% of cases.

### Weighing the companion without assuming the star's mass

The entry had to assume 0.6 Suns for the dying star. The interferometer also gives the gap between the two stars, 1.79 ± 0.04 mas. Together with the star's own orbit, that fixes both masses in principle.

| Parallax used | Star | Companion | Light from the companion |
|---|---|---|---|
| Corrected by +0.053 mas | 0.65 (0.4 to 1.0) Suns | **2.7 (2.3 to 3.1) Suns** | 12% (7 to 18%) |
| As listed | 1.6 (1.0 to 2.2) Suns | 3.5 (3.1 to 4.1) Suns | 1% (below 7%) |

The first row fits a star of this kind, and it agrees with the entry's 2.5 Suns. The second row would need a star that is too heavy for its stage of life. So the companion is heavy in both cases: clearly above the published minimum of 1.33 Suns. For a star of 0.6 Suns our orbit gives 2.6 (2.4 to 2.8) Suns.

## Controls

- **Parts of the positions.** Odd visits, even visits, the first 60% and the last 60% put the companion at 205, 205, 206 and 202 degrees.
- **Positions alone.** Without any speeds the orbit gives a tilt of 136 degrees and puts the companion at 202 degrees.
- **Gaia's own speeds.** The entry used the published speed orbit. Gaia DR4 has 25 speeds of its own. With Gaia's positions they give 17.1 km/s for the swing. The published value is 16.3 ± 0.7.
- **Pulsation.** The star pulsates, and this adds several km/s to the speeds. Gaia's speeds and Gaia's brightness each give a period of 37.1 days. We fitted it together with the orbit.
- **Made-up orbits.** In 40 made-up data sets the planted tilt and direction came back with errors of 1.7 and 2.8 degrees and no shift.
- **Wrong side.** If the ring's north-west side were the near one, ring and orbit would be 76 to 85 degrees apart. The brighter side shows that it is the far one.

## Tests that did not settle anything

- **The gap is larger than expected.** For a star of 0.6 Suns and a dark companion it should be 1.51 (1.45 to 1.58) mas, not 1.79. Light from the companion would explain it, because Gaia then sees a smaller orbit than the real one. An error of the interferometer fit beyond its quoted error would too. With an error of 0.2 mas the masses would be very loose.
- **The 2014 snapshot.** The direction agrees, but the star was seen only 0.28 mas from the middle of the ring, and we expect 0.66. The ring need not be centred on the centre of mass.
- **The ring's centre in 2021** points the same way: the star is seen at 48 degrees from it, and we expect 25 degrees from the centre of mass.

## Limits

- The 2026 paper does not list its nights in the text. We took them from the ESO archive: 22 February to 22 March 2021 (MJD 59267 to 59295), which match the paper's stated length of 1.9% of an orbit. Nights in early 2020 have a similar length, but the paper puts its data about 7 years after May 2014. They would put the companion at 244 degrees.
- The 5% of light seen in the infrared is probably not the companion star itself but hot gas around it, as the paper says. We assume that both sit in the same place.
- The parallax is the weakest part. The correction of 0.053 mas comes from our earlier work on other stars.
- The quoted errors of the interferometer include only the scatter of its data.

## Next steps

- One more interferometer visit now, more than an orbit later, would show the companion on another side. That would fix the scale of the orbit and both masses.
- The archive already holds nights from 2019 and 2020. Fitting the companion in each year separately should show it moving.
