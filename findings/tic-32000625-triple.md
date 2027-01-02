---
id: tic-32000625-triple
name: WISE J034357.1-712844 (TIC 32000625)
short_description: A third star on a two-year orbit may explain the shifting eclipses of a known binary, with a fourth star nearby
claim: 'Provisional hierarchical triple candidate, probably a 3+1 quadruple (converged: false). Eclipse times and Gaia positions of a known 0.70-day eclipsing binary both fit one third star of about 1.1 solar masses on a 746-day orbit, and 29 Gaia velocities kept out of the fit agree with it. A star 0.33 arcsec away is probably a fourth member.'
claim_type: link
status: candidate
kind: hierarchical triple star, probable quadruple (eclipse timing and astrometry)
uat:
- Trinary stars
- Eclipsing binary stars
- Eclipsing binary minima timing method
- Astrometric binary stars
moving: false
discoverer: Saurabh Prakash (@lightninGod100)
discovered_date: '2027-01-02'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - dss2
  scale_label: null
  figure: findings/assets/tic-32000625-triple/clock.webp
  figure_caption: Eclipse timing offsets and the 2027-2029 primary eclipse forecast.
coords:
  ra_deg: 55.98801336
  dec_deg: -71.47894015
  epoch_mjd: 57936.375
identifiers:
- WISE J034357.1-712844
- TIC 32000625
- Gaia DR4 4642053159495176576
- Gaia DR3 4642053155197039104
- 2MASS J03435710-7128445
- TYC 9155-22-1
summary_rows:
- label: status
  value: Provisional triple candidate
  dim: Binary and a timing signal near 760 days were already public
- label: fourth star
  value: Probable 3+1 quadruple
  dim: Companion 0.33 arcsec away with 28% of the flux, treated as third light
- label: convergence
  value: 'converged: false'
  dim: Cross-ensemble R-hat below 1.05 for 31/36 (worst 1.071), split-walker for 36/36 twice (worst 1.015)
- label: outer orbit
  value: about 746 days
  dim: Tilt between the orbits is not measured
- label: timing
  value: 2,153 eclipses in 34 sectors
  dim: 18 s residual; a linear clock leaves 188 s
- label: velocity check
  value: 29 withheld Gaia visits
  dim: chi-square 45 as predicted, 595 if constant, 2,531 for the opposite sign
viewer_data:
  plot:
    made_from: {"file": "findings/code/tic-32000625-triple/chart.csv", "x": "btjd", "y": ["primary_oc_min", "secondary_oc_min"], "line": ["triple_min"], "err": "err_min"}
    mode: "scatter"
    x_label: "BTJD (days)"
    y_label: "Offset from linear clock (min)"
    series:
      - label: "Primary"
        style: points
        points:
          [[1332, 3.024, 0.048], [1345, 3.093, 0.065], [1360, 2.863, 0.046], [1375, 2.775, 0.047], [1390, 2.671, 0.058], [1402, 2.542, 0.056], [1473, 0.397, 0.06], [1484, -0.008, 0.053],
           [1498, -0.573, 0.051], [1510, -1.169, 0.074], [1550, -2.738, 0.05], [1563, -3.105, 0.052], [1577, -3.5, 0.054], [1590, -3.761, 0.071], [1663, -5.908, 0.052], [1676, -6.175, 0.056],
           [2039, 4.207, 0.113], [2051, 4.362, 0.069], [2067, 4.549, 0.117], [2080, 4.601, 0.116], [2094, 4.384, 0.081], [2108, 4.521, 0.079], [2122, 4.243, 0.086], [2136, 3.667, 0.082],
           [2208, 1.509, 0.07], [2221, 1.129, 0.071], [2287, -1.096, 0.079], [2301, -1.521, 0.082], [2314, -1.827, 0.08], [2327, -2.179, 0.079], [2368, -2.993, 0.074], [2381, -3.344, 0.081],
           [2969, 3.246, 0.067], [2983, 2.823, 0.054], [2995, 2.36, 0.053], [3009, 2.023, 0.055], [3022, 1.593, 0.054], [3035, 0.877, 0.054], [3048, 0.248, 0.048], [3061, -0.282, 0.049],
           [3075, -0.786, 0.062], [3089, -1.218, 0.077], [3102, -1.673, 0.056], [3117, -2.219, 0.057], [3131, -2.316, 0.054], [3145, -2.482, 0.052], [3188, -3.903, 0.056], [3201, -4.456, 0.054],
           [3672, 6.691, 0.061], [3685, 6.04, 0.079], [3699, 5.559, 0.057], [3713, 4.901, 0.055], [3724, 4.423, 0.056], [3738, 3.9, 0.064], [3753, 3.314, 0.05], [3767, 2.918, 0.05],
           [3836, 0.792, 0.053], [3849, 0.191, 0.055], [3863, -0.446, 0.056], [3875, -0.822, 0.053], [3889, -1.263, 0.052], [3902, -1.655, 0.053], [3915, -1.841, 0.051], [3928, -2.097, 0.053],
           [3941, -2.468, 0.051], [3968, -3.064, 0.031], [3999, -3.733, 0.067], [4026, -3.812, 0.044]]
      - label: "Secondary"
        style: points
        points:
          [[1332, 2.753], [1346, 2.644], [1361, 2.626], [1375, 2.257], [1390, 2.129], [1401, 1.816], [1472, 0.003], [1484, -0.584],
           [1497, -0.979], [1511, -1.511], [1550, -2.786], [1563, -3.219], [1577, -3.723], [1590, -4.342], [1662, -6.465], [1676, -6.917],
           [2042, 4.134], [2055, 4.223], [2067, 4.269], [2081, 4.002], [2095, 3.91], [2108, 3.667], [2121, 3.34], [2136, 3.054],
           [2208, 0.994], [2222, 0.605], [2288, -1.322], [2300, -1.689], [2314, -2.046], [2328, -2.509], [2368, -3.701], [2381, -3.799],
           [2970, 3.303], [2982, 2.933], [2996, 2.409], [3008, 2.037], [3022, 1.58], [3035, 1.028], [3048, 0.564], [3062, -0.002],
           [3075, -0.539], [3088, -1.045], [3102, -1.612], [3117, -2.076], [3131, -2.504], [3145, -2.773], [3188, -3.698], [3201, -4.045],
           [3671, 6.017], [3685, 5.527], [3699, 5.218], [3712, 4.556], [3728, 4.053], [3743, 3.595], [3754, 3.4], [3767, 3.137],
           [3836, 1.134], [3850, 0.537], [3863, -0.019], [3876, -0.347], [3889, -0.708], [3902, -0.985], [3915, -1.448], [3928, -1.837],
           [3950, -2.444], [3974, -3.029], [4010, -3.844], [4031, -4.155]]
      - label: "Triple, best draw"
        style: line
        points:
          [[1326, 2.957], [1333, 2.928], [1340, 2.881], [1347, 2.816], [1361, 2.641], [1375, 2.413], [1389, 2.141], [1403, 1.83],
           [1417, 1.487], [1431, 1.117], [1445, 0.724], [1459, 0.312], [1487, -0.559], [1522, -1.704], [1599, -4.283], [1635, -5.408],
           [1656, -6.049], [1670, -6.457], [1684, -6.846], [1698, -7.212], [1712, -7.553], [1726, -7.865], [1740, -8.142], [1754, -8.38],
           [1768, -8.572], [1775, -8.648], [1789, -8.757], [1796, -8.787], [1803, -8.799], [1810, -8.791], [1817, -8.761], [1824, -8.708],
           [1831, -8.629], [1838, -8.522], [1845, -8.384], [1852, -8.212], [1859, -8.002], [1866, -7.752], [1873, -7.457], [1880, -7.114],
           [1887, -6.717], [1894, -6.264], [1901, -5.751], [1908, -5.178], [1915, -4.546], [1922, -3.861], [1929, -3.13], [1950, -0.826],
           [1957, -0.083], [1964, 0.616], [1971, 1.259], [1978, 1.839], [1985, 2.352], [1992, 2.8], [2000, 3.186], [2007, 3.514],
           [2014, 3.79], [2021, 4.017], [2028, 4.202], [2035, 4.347], [2042, 4.457], [2049, 4.536], [2056, 4.586], [2063, 4.61],
           [2070, 4.61], [2077, 4.59], [2084, 4.549], [2091, 4.491], [2105, 4.328], [2119, 4.109], [2133, 3.845], [2147, 3.541],
           [2161, 3.204], [2175, 2.839], [2189, 2.451], [2203, 2.042], [2224, 1.398], [2259, 0.267], [2336, -2.313], [2364, -3.23],
           [2392, -4.108], [2407, -4.528], [2421, -4.93], [2435, -5.312], [2449, -5.671], [2463, -6.004], [2477, -6.305], [2491, -6.571],
           [2505, -6.796], [2519, -6.972], [2526, -7.04], [2540, -7.13], [2547, -7.149], [2554, -7.149], [2561, -7.128], [2568, -7.084],
           [2575, -7.016], [2582, -6.92], [2589, -6.794], [2596, -6.636], [2603, -6.442], [2610, -6.208], [2617, -5.931], [2624, -5.607],
           [2631, -5.232], [2638, -4.801], [2645, -4.312], [2652, -3.763], [2659, -3.154], [2666, -2.488], [2673, -1.774], [2680, -1.024],
           [2694, 0.521], [2701, 1.276], [2708, 1.995], [2715, 2.661], [2722, 3.266], [2729, 3.806], [2736, 4.279], [2743, 4.689],
           [2750, 5.039], [2757, 5.335], [2764, 5.581], [2771, 5.782], [2778, 5.942], [2785, 6.065], [2793, 6.156], [2800, 6.217],
           [2807, 6.251], [2814, 6.26], [2821, 6.248], [2828, 6.215], [2835, 6.163], [2842, 6.095], [2856, 5.914], [2870, 5.681],
           [2884, 5.404], [2898, 5.09], [2919, 4.56], [2933, 4.176], [2947, 3.771], [2961, 3.348], [2982, 2.688], [3010, 1.773],
           [3094, -1.038], [3115, -1.719], [3136, -2.377], [3157, -3.004], [3171, -3.401], [3192, -3.956], [3207, -4.294], [3221, -4.602],
           [3228, -4.743], [3242, -4.997], [3256, -5.208], [3270, -5.368], [3284, -5.47], [3291, -5.497], [3298, -5.504], [3305, -5.492],
           [3312, -5.457], [3319, -5.398], [3326, -5.314], [3333, -5.2], [3340, -5.055], [3347, -4.875], [3354, -4.658], [3361, -4.398],
           [3368, -4.093], [3375, -3.738], [3382, -3.33], [3389, -2.864], [3396, -2.338], [3403, -1.753], [3410, -1.109], [3417, -0.413],
           [3424, 0.325], [3445, 2.631], [3452, 3.365], [3459, 4.053], [3466, 4.683], [3473, 5.249], [3480, 5.748], [3487, 6.182],
           [3494, 6.556], [3501, 6.872], [3508, 7.137], [3515, 7.355], [3522, 7.531], [3529, 7.668], [3536, 7.772], [3543, 7.844],
           [3550, 7.888], [3557, 7.907], [3564, 7.902], [3571, 7.877], [3578, 7.833], [3593, 7.693], [3607, 7.496], [3621, 7.248],
           [3635, 6.959], [3649, 6.635], [3670, 6.093], [3684, 5.702], [3698, 5.291], [3726, 4.423], [3761, 3.279], [3838, 0.7],
           [3859, 0.016], [3880, -0.646], [3901, -1.277], [3915, -1.678], [3936, -2.239], [3950, -2.582], [3964, -2.897], [3978, -3.177],
           [3993, -3.418], [4007, -3.615], [4021, -3.759], [4028, -3.808], [4035, -3.841], [4042, -3.856], [4049, -3.852]]
  export_pill: TIC 32000625 · TESS and Gaia DR4
reproduce:
  command: python3 findings/code/tic-32000625-triple/verify_32000625.py
  files:
  - path: findings/code/tic-32000625-triple/agreement.csv
    label: agreement.csv
  - path: findings/code/tic-32000625-triple/audit.py
    label: audit.py
  - path: findings/code/tic-32000625-triple/chains.py
    label: chains.py
  - path: findings/code/tic-32000625-triple/chart.csv
    label: chart.csv
  - path: findings/code/tic-32000625-triple/checksums.json
    label: checksums.json
  - path: findings/code/tic-32000625-triple/controls.json
    label: controls.json
  - path: findings/code/tic-32000625-triple/controls.py
    label: controls.py
  - path: findings/code/tic-32000625-triple/curve.csv
    label: curve.csv
  - path: findings/code/tic-32000625-triple/diagnostics.json
    label: diagnostics.json
  - path: findings/code/tic-32000625-triple/draws0.csv
    label: draws0.csv
  - path: findings/code/tic-32000625-triple/draws1.csv
    label: draws1.csv
  - path: findings/code/tic-32000625-triple/eclipses.csv
    label: eclipses.csv
  - path: findings/code/tic-32000625-triple/events.csv
    label: events.csv
  - path: findings/code/tic-32000625-triple/figures.py
    label: figures.py
  - path: findings/code/tic-32000625-triple/fit_triple.py
    label: fit_triple.py
  - path: findings/code/tic-32000625-triple/forecast.csv
    label: forecast.csv
  - path: findings/code/tic-32000625-triple/gaia_transits.csv
    label: gaia_transits.csv
  - path: findings/code/tic-32000625-triple/literature_rv.csv
    label: literature_rv.csv
  - path: findings/code/tic-32000625-triple/notes.md
    label: notes.md
  - path: findings/code/tic-32000625-triple/period_scan.csv
    label: period_scan.csv
  - path: findings/code/tic-32000625-triple/posterior.json
    label: posterior.json
  - path: findings/code/tic-32000625-triple/results.json
    label: results.json
  - path: findings/code/tic-32000625-triple/rvs_check.csv
    label: rvs_check.csv
  - path: findings/code/tic-32000625-triple/sky.csv
    label: sky.csv
  - path: findings/code/tic-32000625-triple/velocities.csv
    label: velocities.csv
  - path: findings/code/tic-32000625-triple/velocity_curve.csv
    label: velocity_curve.csv
  - path: findings/code/tic-32000625-triple/verify_32000625.py
    label: verify_32000625.py
credit:
  observed_by: NASA TESS and ESA Gaia
  measured_by: Gaia DPAC and Saurabh Prakash (@lightninGod100)
  found_by: Binary known from AAVSO VSX, ASAS-SN and the TESS EB catalog (Prša et al. 2022). Long timing signal first listed by derek/transit-trials on GitHub. Joint triple model by Saurabh Prakash (@lightninGod100)
data:
  survey: TESS, Gaia
  release: 34 TESS sectors from 1 through 98 and Gaia DR4
  usage_rules: Public MAST and ESA Gaia Archive data
known_check:
  date: '2027-01-02'
  sources:
  - Skydex e06a28e, Zenodo, DataCite, arXiv, OpenAlex, Europe PMC and GitHub code search
  - ExoFOP page and observing notes, TOI and CTOI lists
  - Gaia DR3 and DR4 binary and multiplicity tables
  - SIMBAD (CfA mirror), VizieR (IDIA mirror), AAVSO VSX, VarAstro, ASAS-SN (through VizieR) and the TESS EB catalog
  result: Known eclipsing binary. The derek/transit-trials table on GitHub already listed timing periods of 758 and 767 days. Gaia publishes no orbit, though Gaia DR4 nss_multiplicity links the 0.33 arcsec companion. No earlier joint orbit found. The main SIMBAD and VizieR sites were down. Mirrors answered, only selected VizieR tables were searched, and NASA ADS was not searched.
reported_to: not yet
---

## Plain-language summary

Two stars eclipse each other every 17 hours. Over about two years the eclipses run minutes early and then minutes late. A brighter third star could explain this: as the pair circles it, the light has a shorter or longer way to us. Gaia sees the matching wobble on the sky, and velocities we kept aside show the third star moving as predicted. A fourth star probably circles all three.

**Provisional hierarchical triple, probably a 3+1 quadruple (`converged: false`).**

- 31 of 36 stored quantities (29 of 34 non-constant, excluding fixed `node` and `e_in`; 15 of 19 sampled) pass cross-ensemble R-hat < 1.05. The five that fail are `M_B` 1.071 (the maximum), `a_out_AU` 1.070, `M_A` 1.067, `photo_amp` 1.066 and `M_C` 1.060: the masses and the sizes tied to them. Split-walker R-hat exceeds 1.05 for 0 of 36 in ensemble 0 (maximum 1.015, `M_A`) and for 0 of 36 in ensemble 1 (maximum 1.014, `photo_amp`).
- Both are classic Gelman-Rubin R-hat values without rank normalization, after dropping the first third of each run. Cross-ensemble: average the 48 walkers at each saved step, cut each of the two series in half and compare the 4 pieces. Split-walker: cut each of the 48 walkers of one ensemble in half and compare the 96 pieces.
- Gaia lists another star 0.33″ away with 28% of the target's flux (Gaia DR4 4642053159495176448), and Gaia DR4 `nss_multiplicity` explicitly links both sources in both directions. Its parallax and motion suggest it is bound, which would make this a 3+1 quadruple. The fit covers only the inner three stars. The companion enters as third light: `f4_G`, its share of the measured Gaia position, is free between 0 (fully resolved) and 0.22 (fully blended). Its pull, its light delay and its light in the velocity spectra are not modeled. The fitted light share of the third star (87% [83%, 91%] of the triple's G-band light) sits right at the soft limit near 86% set by the eclipse depths, so treat the light shares and masses with caution.
- The tilt between the two orbits is **not measured**. The fit returns its own starting assumption: 68% of draws lie between 35 and 145 deg, against 32 to 148 deg before any data. A median near 90 deg is therefore no evidence for a polar orbit.
- The third star's light-travel-time effect is clear. Its direct pull on the pair (about 9 s peak to peak in the best draw) is not detected.
- The 29 Gaia DR4 velocities were kept out of the fit. With its size fixed in advance and only a constant offset free, the best draw gives χ² = 45.0 for 29 visits, against 594.6 for a constant velocity and 2,530.7 for the opposite sign. Left free, the size comes out at 0.90 ± 0.04 of the prediction. The test was not blind: these velocities were looked at when the star was chosen.
- The eclipsing binary was already known. The roughly 750-day timing signal was also public first: the GitHub project derek/transit-trials (search dated 2026-11-24) lists this star with sine periods of 758 and 767 days for the two eclipse types. Gaia DR4 publishes no orbit for it.
- SIMBAD's main CDS site was down, but its Harvard CfA mirror answered. VizieR was down at CDS and CfA, but its IDIA mirror answered. There we searched selected tables by name, not all of VizieR. The ASAS-SN website failed, so its variable-star list was read through VizieR. NASA ADS was not searched.
- Optional MCMC resampling with `fit_triple.py` requires `starts.npy` and `proposal.npz`, and the saved full chain is `chain.npz`. All three are only in the Zenodo archive (excluded from Skydex).

## Introduction

The star is the known eclipsing binary WISE J034357.1-712844. A public table in the [derek/transit-trials](https://github.com/derek/transit-trials/blob/HEAD/searches/TTS-0002/etv_ranked.csv) project already listed a timing signal near 760 days, and we found it only after our own fit. Gaia DR4 gives no orbit. We asked whether one third star explains the eclipse times and the Gaia positions together.

## Methods

We fitted a three-body model to 136 mean eclipse times, made from 2,153 eclipses in 34 TESS sectors, and to 48 Gaia DR4 positions. Two ensembles started from mirrored sky orbits. The 29 Gaia velocities were left out and compared afterwards.

## Results

The outer period is 746 days (68% range 745–748), the eccentricity 0.51 and the third star about 1.1 solar masses (0.99–1.24). The masses lean partly on assumed values.

![Eclipse offsets with the triple model, and the primary eclipse forecast for 2027 to 2029](assets/tic-32000625-triple/clock.webp)

|Clock model|ln L|ln P|Timing RMS (s)|χ², formal errors|χ², with noise terms|
|---|---:|---:|---:|---:|---:|
|Triple, best draw of ensemble 0|174.20|172.98|17.7|2,563|131|
|Triple, best draw of ensemble 1|174.39|172.71|17.9|2,591|138|
|Light travel time only, same orbit|173.53|172.30|17.8|2,659|132|
|Linear clock, same sky orbit|11.02|−2.27|188.1|332,601|157|

ln L is the likelihood and ln P adds the priors. These are not model odds.

![Predicted velocity of the third star with 29 Gaia visits and two archival velocities, and the misfit of each model](assets/tic-32000625-triple/velocities.webp)

|Velocity model|χ², fixed size|ln L|χ², free scale|ln L|Scale|
|---|---:|---:|---:|---:|---:|
|Third star, as predicted|45.0|−66.5|37.5|−62.8|0.90|
|Opposite sign|2,530.7|−1,309.4|37.5|−62.8|−0.90|
|Constant velocity|594.6|−341.4|–|–|–|

With a free scale the opposite sign fits equally, but only by turning its scale negative. A RAVE velocity from 2011 also agrees: 11.2 ± 1.8 km/s, with 10.1 predicted. One APOGEE velocity is about 2 km/s lower than predicted.

![Outer period found by each data set alone, and the mutual inclination beside its prior](assets/tic-32000625-triple/limits.webp)

## Discussion

Eclipse times, positions and velocities each point to about 750 days on their own. The tilt of the orbits stays open. Times below are BJD (TDB) minus 2457000, and offsets are minutes from the linear clock.

|Date (TDB)|Linear clock|Triple, best draw (MAP)|MAP offset (min)|68% of draws (min)|
|---|---:|---:|---:|---:|
|2027-01-01 01:29|4406.5565|4406.5621|8.0|7.9 to 8.1|
|2027-07-01 02:43|4587.6120|4587.6136|2.3|2.2 to 2.4|
|2028-01-01 16:11|4772.1763|4772.1749|−2.1|−2.4 to −2.0|
|2028-07-01 10:31|4953.9336|4953.9388|7.5|6.6 to 8.7|
|2029-01-01 07:16|5137.7962|5137.8031|10.0|9.9 to 10.2|
|2029-07-01 08:30|5318.8517|5318.8547|4.4|4.3 to 4.6|
|2029-12-31 12:17|5502.0125|5502.0122|−0.3|−0.6 to −0.2|

The MAP is one draw. The 68% column is the spread of 128 draws and leaves out starspots, the fourth star and model errors. Spectra that separate the stars, and sharp images of the 0.33″ companion, would be the best next tests. The [technical notes](code/tic-32000625-triple/notes.md) give the caveats, credits and full comparisons.
