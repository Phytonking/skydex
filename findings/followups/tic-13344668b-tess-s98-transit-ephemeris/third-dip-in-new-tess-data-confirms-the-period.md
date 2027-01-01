---
parent: tic-13344668b-tess-s98-transit-ephemeris
id: third-dip-in-new-tess-data-confirms-the-period
title: "TIC 13344668 b: a third dip in new TESS data confirms the 141.457-day period"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "TESS sector 107, not used by the entry, shows the next dip 2.5 +- 4.8 minutes after the predicted time. The period is now 141.45687 +- 0.00010 days, and the next dip is on 10 January 2027 at 03:16:43 UTC, +- 2.0 minutes."
reproduce:
  command: cd findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/clock.py
      label: "Sun correction"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/lc.py
      label: "Own TESS light"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/lc.txt
      label: "Its output"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/stars.csv
      label: "Gaia DR4 stars in the field"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/share.py
      label: "Light of each star"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/share.txt
      label: "Its output"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/share.csv
      label: "Its table"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/blind.py
      label: "Search for the third dip, with the rule"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/blind.txt
      label: "Its output"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/fit3.py
      label: "Joint fit of the three dips"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/fit3.txt
      label: "Output: three apertures"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/long.py
      label: "Long chains, other trends, single dips"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/long.txt
      label: "Its output"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/plant.py
      label: "Planted dips"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/plant.txt
      label: "Its output"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/where.py
      label: "Which star dims"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/where.txt
      label: "Its output"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/clockfit.py
      label: "New clock, next dips, other periods"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/clockfit.txt
      label: "Its output"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/eso.csv
      label: "List of FEROS spectra"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/fer.py
      label: "Own speeds"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/fer.txt
      label: "Its output"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/fer.csv
      label: "The speeds"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/orb.py
      label: "Orbit from the speeds"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/orb.txt
      label: "Its output"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/joint.py
      label: "Speeds, Gaia orbit and dips together"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/joint.txt
      label: "Its output"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/plot.py
      label: "Plot data"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/plot.txt
      label: "Its output"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/p_s5.csv
      label: "Plot: sector 5"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/p_s98.csv
      label: "Plot: sector 98"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/p_s107.csv
      label: "Plot: sector 107"
    - path: findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/p_fit.csv
      label: "Plot: joint fit"
  data_inputs: "TESS full-frame cutouts of sectors 5, 32, 98 and 106 to 109 (MAST), Gaia DR4, FEROS spectra (ESO Science Archive)"
evidence:
  - label: "Third dip"
    value: "BJD 2461274.1837 +- 0.0014, predicted 2461274.1820 +- 0.0030"
  - label: "Period"
    value: "141.45687 +- 0.00010 days"
  - label: "Next dip"
    value: "10 January 2027, 03:16:43 UTC on Earth, +- 2.0 minutes"
  - label: "Strength in sector 107"
    value: "signal-to-noise 30 to 37; next strongest dip below 6"
  - label: "Mass, all data together"
    value: "73 (63 to 87) Jupiters"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-13344668b-tess-s98-transit-ephemeris/code/third-dip-in-new-tess-data-confirms-the-period/chart.csv", "x": "x", "y": ["s1", "s2", "s3"], "line": ["s4"]}
    mode: "scatter"
    x_label: "Hours from the middle of the dip"
    y_label: "Light of the star (%)"
    series:
      - label: "Sector 5 (2018)"
        style: points
        points:
          [[-3.761, 100.272], [-3.261, 100.065], [-2.761, 100.198], [-2.261, 99.939], [-1.761, 99.916], [-1.261, 98.656], [-0.761, 97.739], [-0.261, 97.87],
           [0.239, 97.778], [0.739, 97.767], [1.239, 98.556], [1.739, 100.035], [2.239, 100.04], [2.739, 99.948], [3.239, 99.966], [3.739, 99.815]]
      - label: "Sector 98 (2025)"
        style: points
        points:
          [[-4.054, 99.946], [-3.72, 99.569], [-3.22, 99.227], [-2.72, 100.538], [-2.22, 100.218], [-1.72, 99.794], [-1.22, 98.49], [-0.72, 97.155],
           [-0.22, 97.605], [0.28, 97.99], [0.78, 98.014], [1.28, 98.944], [1.78, 99.354], [2.28, 99.685], [2.78, 100.563], [3.28, 100.793],
           [3.78, 100.036]]
      - label: "Sector 107 (2026)"
        style: points
        points:
          [[-3.789, 100.147], [-3.289, 99.889], [-2.789, 99.903], [-2.289, 100.117], [-1.789, 99.923], [-1.289, 98.861], [-0.789, 97.869], [-0.289, 97.646],
           [0.211, 97.703], [0.711, 98.12], [1.211, 98.59], [1.711, 99.899], [2.211, 100.351], [2.711, 99.836], [3.211, 100.054], [3.711, 99.943],
           [4.045, 99.945]]
      - label: "Joint fit"
        style: line
        points:
          [[-4.08, 100], [-1.749, 100], [-1.68, 99.998], [-1.611, 99.948], [-1.543, 99.807], [-1.474, 99.573], [-1.406, 99.286], [-1.337, 98.972],
           [-1.269, 98.657], [-1.2, 98.379], [-1.131, 98.191], [-1.063, 98.085], [-0.994, 98.017], [-0.926, 97.962], [-0.857, 97.917], [-0.789, 97.879],
           [-0.72, 97.846], [-0.651, 97.819], [-0.583, 97.795], [-0.514, 97.775], [-0.446, 97.759], [-0.377, 97.745], [-0.309, 97.734], [-0.171, 97.718],
           [-0.103, 97.714], [0.034, 97.712], [0.171, 97.718], [0.309, 97.734], [0.377, 97.745], [0.514, 97.775], [0.583, 97.795], [0.651, 97.819],
           [0.72, 97.846], [0.789, 97.879], [0.857, 97.917], [0.926, 97.962], [0.994, 98.017], [1.063, 98.085], [1.131, 98.191], [1.2, 98.379],
           [1.269, 98.657], [1.337, 98.972], [1.406, 99.286], [1.474, 99.573], [1.543, 99.807], [1.611, 99.948], [1.68, 99.998], [1.749, 100],
           [4.08, 100]]
---

## Findings

**The period in this entry is right. TESS has since released sector 107, which the entry did not use. It covers the next dip that the entry's clock predicts, and the dip is there, 2.5 ± 4.8 minutes after the predicted time. Three dips now fix the period and make the forecast for 10 January 2027 about twice as sharp.**

| | Our result | The entry |
|---|---|---|
| Dip in sector 5 (BJD) | 2458445.0461 ± 0.0014 | 2458445.0456 ± 0.0013 |
| Dip in sector 98 (BJD) | 2460991.2660 ± 0.0042 | 2460991.2684 ± 0.0027 |
| Dip in sector 107 (BJD) | **2461274.1837 ± 0.0014** | predicted 2461274.1820 ± 0.0030 |
| Period | **141.45687 ± 0.00010 days** | 141.45682 ± 0.00017 |
| Depth in the middle | 2.29% | 2.37 ± 0.10% |
| Length, first to last touch | 3.27 (3.17 to 3.40) hours | 3.39 ± 0.10 |
| Width of the object | 0.97 ± 0.05 Jupiters | 0.98 ± 0.04 |

### Next dips

| Middle, as seen from Earth (UTC) | Error | Entry |
|---|---|---|
| **10 January 2027, 03:16:43** | ± 2.0 min | 03:14:51 ± 4.5 min |
| 31 May 2027, 14:23:46 | ± 2.1 min | 14:21:50 ± 4.8 min |
| 20 October 2027, 01:13:09 | ± 2.2 min | 01:11:09 ± 5.0 min |

### How we found the third dip

We made our own light curves from the TESS pictures. We wrote the rule for a match before looking at the light in sector 107. Then we searched the whole sector for its strongest dip.

- The strongest dip sits at the predicted place in all three apertures, with a signal-to-noise of 30 to 37. The next strongest in the sector is below 6.
- The sky was dark at that time. This matters, because the sector 98 dip lies in bright scattered light.
- The same search finds no similar dip in sectors 32, 106, 108 and 109.

### Dips and orbit together

The dips are very short for a 141-day orbit. On a round orbit, the star would have to be 14 (10 to 18) times denser than it is. A stretched orbit with the dip near the closest pass explains this. We joined the dip length with Gaia's orbit, Gaia's speeds and our own speeds from 23 public FEROS spectra. One orbit fits them all, with some tension (see Limits):

- stretch 0.68 (0.63 to 0.73); Gaia alone gives 0.61 ± 0.09
- mass 73 (63 to 87) Jupiters, for a star of 0.70 Suns. Gaia's orbit and the dips without any speeds give 72 (68 to 77).

This fits the entry's 76.5 to 78.3 and the 75.7 (+5.4, −5.0) it quotes. It does not decide between a brown dwarf and a very small star.

## Controls

- **Right star.** In all three sectors, the lost light is centred on TIC 13344668, and it fits this star far better than any other Gaia star. Other stars change the light in the aperture by about 1%.
- **Same dip.** Fitted with one shape, the three depths are 1.02, 1.04 and 0.98 of the joint depth. Planted dips scatter by 0.04.
- **Planted dips.** We planted the dip at about 260 places in each sector. Times came back with no offset and a typical error of 2.0 minutes. This is a little more than the fit says for sectors 5 and 107, so we use 2.0 minutes there.
- **Other trends and apertures** move the sector 107 time by less than 2 minutes.
- **Other periods.** The three dips alone would also allow 282.9 days divided by 3, 4, 5 and so on. TESS saw the right times for each of these up to 8 and found at least one of them flat. A period of 282.9 days itself has no TESS data against it, but Gaia's orbit (141.67 ± 0.20 days) rules it out.
- **Our speeds.** Planted speeds come back with an error below 0.1% in the good spectra.

## Tests that did not settle anything

- **The speeds alone do not give the mass.** No spectrum was taken near the closest pass, between 0.89 and 0.26 of the orbit. The speeds without Gaia's orbit give 43 (35 to 57) Jupiters. With the dip length added they give 82 (62 to 144).
- **Zero point of the speeds.** We planned to correct them with the oxygen lines of the Earth's air. This made the speeds worse (extra scatter 0.25 km/s, against 0.08 without), so our main result leaves it out. That choice was made after seeing the results. With the correction, the joint mass is 69 (58 to 84).
- **One odd spectrum.** The spectrum from 20 April 2025 is very faint and is off by about 16 km/s. No orbit here can explain it. We left it out, and do not know the cause. We also left out one other very faint spectrum (signal-to-noise 1.5).

## Limits

- Our rule also asked for a depth within 3 sigma of 2.37%. The quick search reads only 1.86%, because it treats the dip as flat. It reads sector 5 as 1.98% to 2.09% for the same reason. The real fit gives equal depths, but this part of the rule was badly chosen.
- The dips and Gaia's orbit pull in different directions by about 2 sigma: Gaia and the speeds alone expect a star that looks 5.5 (4.6 to 6.8) times denser, not 14.
- Sector 98 adds little to the clock. Its planted dips were mostly in darker sky, so we keep the larger error from the fit.
- The star's mass and width (0.70 each, in Suns) come from the TESS catalogue. We gave both an error of 0.03.

## Next steps

- Watch the dip on 10 January 2027. It should last from about 01:39 to 04:55 UTC.
- Take a few spectra within two weeks of that date. This is the part of the orbit without data, and it would fix the mass.
