---
parent: toi-1036-b-mass
id: other-stars-hide-part-of-the-dips
title: "Other stars hide part of the dips of TOI-1036 b, so it is wider and less dense"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "TESS mixes in about 17% of light from two other stars. With that taken off, 46 dips give a radius of 6.35 Earths, not 6.0, and a density near 0.60 g/cm3, not 0.72. The length of the dips also favours the larger published star."
reproduce:
  command: cd findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/chart.csv
      label: The numbers in the chart
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/run.sh
      label: "Runs every test"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/clock.py
      label: "Sun correction for the star"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/lc.py
      label: "Own TESS light"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/lc.txt
      label: "Its output"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/stars.csv
      label: "Gaia DR4 stars in the field"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/share.py
      label: "Light of each star"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/share.txt
      label: "Its output"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/share.csv
      label: "Its table"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/fit.py
      label: "Joint fit of the dips"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/fit_free.txt
      label: "Output: dips alone"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/fit_star.txt
      label: "Output: star density used"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/fit_wide.txt
      label: "Output: wider aperture"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/robust.py
      label: "Other choices and planted dips"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/robust.txt
      label: "Its output"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/checks.py
      label: "Times, mid-orbit, which star"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/checks.txt
      label: "Its output"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/parity.py
      label: "Even and odd dips"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/parity.txt
      label: "Its output"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/clock_in.txt
      label: "Our dip time and period"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/rv.py
      label: "Tests of the speeds"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/rv.txt
      label: "Its output"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/mass.py
      label: "Radius, mass and density"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/mass.txt
      label: "Its output"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/fold.py
      label: "Plot data"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/p_fold.csv
      label: "Plot: folded light"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/p_ours.csv
      label: "Plot: our fit"
    - path: findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/p_entry.csv
      label: "Plot: size of the entry"
  data_inputs: "TESS full-frame cutouts (MAST), Gaia DR4, HARPS velocities of the entry, star values of the TESS Input Catalog and Gaia DR3"
evidence:
  - label: "Light from other stars"
    value: "16% to 18% in our small aperture"
  - label: "Planet radius"
    value: "6.35 +- 0.34 Earths"
  - label: "Density"
    value: "0.60 (0.50 to 0.73) g/cm3"
  - label: "Size ratio in three apertures"
    value: "0.0489, 0.0490, 0.0490 corrected; 0.0453, 0.0446, 0.0439 not corrected"
  - label: "Length of the dips"
    value: "3.39 +- 0.04 h; a star of 1.08 Suns allows at most 3.28 h"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/toi-1036-b-mass/code/other-stars-hide-part-of-the-dips/chart.csv", "x": "x", "y": ["s1"], "line": ["s2", "s3"]}
    mode: "scatter"
    x_label: "Hours from the middle of the dip"
    y_label: "Light of TOI-1036 alone (%)"
    series:
      - label: "TESS, six sectors, 15-minute averages"
        style: points
        points:
          [[-4.875, 99.9943], [-4.625, 100.0015], [-4.375, 99.9989], [-4.125, 99.9933], [-3.875, 99.9999], [-3.625, 100.019], [-3.375, 100.0045], [-3.125, 100.005],
           [-2.875, 100.0184], [-2.625, 99.9922], [-2.375, 99.9987], [-2.125, 99.9972], [-1.875, 99.9963], [-1.625, 99.9206], [-1.375, 99.7925], [-1.125, 99.7472],
           [-0.875, 99.7216], [-0.625, 99.7293], [-0.375, 99.7135], [-0.125, 99.7214], [0.125, 99.6979], [0.375, 99.6965], [0.625, 99.7341], [0.875, 99.7358],
           [1.125, 99.7448], [1.375, 99.8001], [1.625, 99.9331], [1.875, 99.9983], [2.125, 99.9995], [2.375, 100.0028], [2.625, 99.9994], [2.875, 99.9942],
           [3.125, 99.9956], [3.375, 99.9979], [3.625, 100.0075], [3.875, 99.9935], [4.125, 100.0011], [4.375, 100.0028], [4.625, 99.9966], [4.875, 99.9931]]
      - label: "Our fit"
        style: line
        points:
          [[-5, 100], [-1.812, 100], [-1.75, 99.999], [-1.688, 99.9802], [-1.625, 99.9311], [-1.562, 99.8643], [-1.5, 99.8151], [-1.438, 99.7915],
           [-1.375, 99.779], [-1.312, 99.7693], [-1.25, 99.7615], [-1.188, 99.7549], [-1.125, 99.7494], [-1.062, 99.7447], [-1, 99.7406], [-0.938, 99.737],
           [-0.875, 99.7339], [-0.812, 99.7312], [-0.75, 99.7288], [-0.688, 99.7267], [-0.625, 99.7249], [-0.5, 99.722], [-0.375, 99.7198], [-0.25, 99.7184],
           [-0.125, 99.7175], [0, 99.7172], [0.125, 99.7175], [0.25, 99.7184], [0.375, 99.7198], [0.5, 99.722], [0.625, 99.7249], [0.688, 99.7267],
           [0.75, 99.7288], [0.812, 99.7312], [0.875, 99.7339], [0.938, 99.737], [1, 99.7406], [1.062, 99.7447], [1.125, 99.7494], [1.188, 99.7549],
           [1.25, 99.7615], [1.312, 99.7693], [1.375, 99.779], [1.438, 99.7915], [1.5, 99.8151], [1.562, 99.8643], [1.625, 99.9311], [1.688, 99.9802],
           [1.75, 99.999], [1.812, 100], [5, 100]]
      - label: "Same path, size of the entry"
        style: line
        points:
          [[-5, 100], [-1.812, 100], [-1.75, 99.9996], [-1.688, 99.9834], [-1.625, 99.9389], [-1.562, 99.8786], [-1.5, 99.8346], [-1.438, 99.8144],
           [-1.375, 99.8032], [-1.312, 99.7947], [-1.25, 99.7877], [-1.188, 99.7819], [-1.125, 99.777], [-1.062, 99.7728], [-1, 99.7692], [-0.938, 99.766],
           [-0.875, 99.7632], [-0.812, 99.7608], [-0.75, 99.7587], [-0.688, 99.7568], [-0.625, 99.7552], [-0.5, 99.7526], [-0.375, 99.7507], [-0.25, 99.7494],
           [-0.125, 99.7486], [0, 99.7483], [0.125, 99.7486], [0.25, 99.7494], [0.375, 99.7507], [0.5, 99.7526], [0.625, 99.7552], [0.688, 99.7568],
           [0.75, 99.7587], [0.812, 99.7608], [0.875, 99.7632], [0.938, 99.766], [1, 99.7692], [1.062, 99.7728], [1.125, 99.777], [1.188, 99.7819],
           [1.25, 99.7877], [1.312, 99.7947], [1.375, 99.8032], [1.438, 99.8144], [1.5, 99.8346], [1.562, 99.8786], [1.625, 99.9389], [1.688, 99.9834],
           [1.75, 99.9996], [1.812, 100], [5, 100]]
---

## Findings

**TOI-1036 b is probably a little wider and lighter for its size than the entry says. The entry asked if the light of a neighbour star hides part of the dips. It does: TESS mixes in about 17% of light from other stars. With that light taken off, the planet is 6.35 ± 0.34 Earths wide (entry: 6.0 ± 0.3). The density falls from 0.72 to about 0.60 g/cm³.**

| | Our result | The entry |
|---|---|---|
| Planet width / star width | 0.0494 ± 0.0010 | about 0.0466 |
| Radius (star of 1.176 ± 0.059 Suns) | 6.35 ± 0.34 Earths | 6.0 ± 0.3 |
| Mass | 28 (25 to 31) Earths | 28.6 ± 2.7 |
| Density | 0.60 (0.50 to 0.73) g/cm³ | 0.72 (0.60 to 0.86) |
| Star's swing, K | 11.3 ± 0.9 m/s | 11.3 ± 1.0 |

Lafarga et al. (2026) already give a ratio of 0.0490 ± 0.0012 and 6.28 ± 0.40 Earths. Our result agrees with theirs. The entry's radius matches the TOI list instead (5.98).

### How much light is from other stars?

We drew every Gaia star in the TESS images, with a blur fitted for each sector. We used seven sectors (9, 36, 63, 90, 100, 110 and 111), with 46 dips.

| | Share of the light in our small aperture |
|---|---|
| TOI-1036 | 82% to 84% |
| Neighbour, 5.5″ away, 2.0 magnitudes fainter in TESS light | about 13% |
| Red star, 34″ away | 2% to 4% |

The red star has the same distance and motion as TOI-1036. It is a known companion (El-Badry et al. 2021), about 6,200 times as far from the star as the Earth is from the Sun. The entry does not mention it.

### Does the correction work?

- **Three apertures.** Without the correction, the ratio falls as the aperture grows: 0.0453, 0.0446, 0.0439. With it, all three agree: 0.0489, 0.0490, 0.0490.
- **Planted dips.** We added dips with a ratio of 0.0494 at 16 empty places. They came back at 0.0500 ± 0.0009.
- **Other choices.** Four other trends and windows, and leaving out any one sector, give 0.0486 to 0.0492.

### Which star has the planet?

TOI-1036, not the neighbour. The lost light sits 0.8″ ± 0.3″ from the middle of all the light, on the side away from the neighbour. We expect 0.7″ on that side if TOI-1036 dims, and 4.8″ on the other side if the neighbour dims. The speeds of TOI-1036 follow the dips too.

### How big is the star?

The entry says that published values run from 1.08 to 1.18 Suns. The dips can help, because they last longer in front of a wider star.

- The dips last 3.39 hours. Planted dips show that we can measure this to ± 0.04 hours.
- A star 1.08 Suns wide allows at most 3.18 to 3.28 hours, for a mass of 1.03 to 0.94 Suns and a round orbit.
- A star 1.18 Suns wide allows up to 3.46 to 3.59 hours, so it fits.

So the dips favour the larger star by 3 to 5 sigma. A slightly stretched orbit could still save the smaller one, because the speeds allow a stretch of up to 0.10.

## Tests that did not settle anything

- **Even and odd dips.** Even dips look deeper than odd ones by 199 ± 58 parts per million, out of about 2,480. But single dips scatter more than their errors (chi-square 91 for 45), so the difference is really about 2.4 sigma. Other trends and apertures give 122 to 207. A random split does this in 0.8% of cases. The speeds show nothing at twice the period (0.9 ± 0.9 m/s), so we think that it is noise.
- **Dip times.** They scatter a little more than their errors (chi-square 59 for 44). We do not see this as a real change.

## Other checks

- We fitted the same 23 velocities with our own dip time. They match the dips within 0.06 days, and none of 5,000 shuffled sets comes close (best gain 9.5, real 22.5).
- There is no steady drift: −2.1 ± 2.2 m/s per year.
- There is no second dip half an orbit later: −27 ± 30 parts per million.

## Limits

- We did not measure the brightness of the neighbour in TESS itself. We took it from its Gaia colour, because TESS cannot split the two stars. When we left it free, the answer jumped between sectors.
- Our error on the size ratio is 1.4 times the one from the fit, because single dips scatter more than they should.
- Most of the error on the radius comes from the star, not from the dips.
- We used the entry's velocities. We did not go back to the spectra.
- We dropped sectors 10 and 99, where the star falls off the imaging part of the chip.

## Next steps

- The public ground-based light curves on ExoFOP split the two stars. They would test our correction directly.
- The next dip after this report should be centred on 3 January 2027 at 15:20 UTC (± 1 minute, time as seen from the Sun).
