---
parent: hd-319866-eclipses-on-and-off
id: probable-third-star-in-86-days
title: "HD 319866: a probable third star in an oval 86-day orbit, and one star of the pair pulsates"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The eclipses wander by about 2 minutes within a month: a sudden step, then a slow slide. A third star on an oval 86-day orbit fits this and a faint wobble in Gaia positions. The period is probable, not proven; June 2027 can test it. One of the two stars also pulsates."
reproduce:
  command: cd findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/chart.csv
      label: The numbers in the chart
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/tap.py
      label: "Gaia archive query"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/nbget.py
      label: "Positions of 60 nearby stars"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/sunclock.py
      label: "TESS clock"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/lc.py
      label: "Light curves from the TESS images"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/times.py
      label: "Eclipse times, block by block"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/times.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/puls.py
      label: "What else varies"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/puls.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/waves.py
      label: "Waves and eclipses fitted together"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/waves.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/inecl.py
      label: "Waves during the eclipses"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/inecl.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/clean.py
      label: "Eclipse times without the waves"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/clean.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/ltt.py
      label: "List of times, first period search"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/ltt.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/kep.py
      label: "Oval orbit, grid"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/kep.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/fine.py
      label: "Oval orbit, refined"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/fine.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/ap.py
      label: "Reads the Gaia positions"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/pos.py
      label: "Period search in the positions"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/pos.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/ctrl.py
      label: "Other eclipsing stars, same sectors"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/ctrl.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/step.py
      label: "Clock control"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/step.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/escan.py
      label: "Rival periods, times and positions"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/escan.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/odds.py
      label: "Shuffles, sectors left out"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/odds.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/nb.py
      label: "60 ordinary stars"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/nb.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/rnd.py
      label: "Sectors at random dates"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/rnd.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/mass.py
      label: "Masses from real physics"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/mass.txt
      label: "Output"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/lines.py
      label: "Chart data, second aperture, dates"
    - path: findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/lines.txt
      label: "Output"
  data_inputs: "TESS full-frame cutouts, sectors 12, 39, 66, 91, 92 and 93 (MAST); Gaia DR4 positions of the star and of 60 nearby stars, list of eclipsing binaries nearby (ESA); clock of the finding"
evidence:
  - label: "Eclipses wander within one month"
    value: "by 1.9 to 2.3 minutes in sectors 12, 66 and 91"
  - label: "Same wander in other eclipsing stars"
    value: "3 to 15% of it on average"
  - label: "Best period from eclipse times"
    value: "85.84 days; misfit 72 against 86 to 117 for three rivals"
  - label: "Gaia positions at that period"
    value: "gain 19.0; 7 of 5,000 shuffles and none of 60 nearby stars do as well"
  - label: "Times alone, sectors at random dates"
    value: "15 of 200 fit as well, so times alone do not prove the period"
  - label: "Third star, pair of 5 to 11 suns"
    value: "about 0.5 to 2 suns; full turn of the pair in about 80 to 160 years"
  - label: "Pulsating star"
    value: "the one hidden in the main eclipse; 71 +- 6% of its waves vanish then"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/hd-319866-eclipses-on-and-off/code/probable-third-star-in-86-days/chart.csv", "x": "x", "y": ["s1", "s2"], "line": ["s3"]}
    mode: "scatter"
    x_label: "Place in the 86-day orbit (0 = third star closest)"
    y_label: "Eclipses late (minutes)"
    series:
      - label: "Second eclipses"
        style: points
        points:
          [[-0.4951, -0.675], [-0.4876, -1.058], [-0.4782, -0.944], [-0.4708, -0.756], [-0.4614, -0.67], [-0.4539, -0.656], [-0.4371, -0.883], [-0.4203, -0.869],
           [-0.411, -0.948], [-0.3941, -0.922], [-0.3773, -1.119], [-0.3605, -0.857], [-0.3437, -0.894], [-0.3268, -1.037], [-0.31, -0.836], [-0.2932, -1.141],
           [-0.2185, -0.775], [-0.2017, -1.055], [-0.1857, -0.891], [-0.1849, -1.2], [-0.1689, -1.188], [-0.168, -0.919], [-0.1512, -0.938], [-0.1353, -0.842],
           [-0.1091, -0.745], [-0.0923, -0.803], [-0.0755, -1.219], [-0.0586, -1.228], [-0.0503, -0.852], [-0.0418, -0.87], [-0.0334, -0.835], [-0.025, -0.507],
           [-0.0175, -0.279], [-0.0166, -0.372], [0.0002, 0.769], [0.017, 1.057], [0.033, 0.996], [0.0338, 1.051], [0.0423, 0.616], [0.0498, 0.877],
           [0.0507, 0.794], [0.0591, 0.691], [0.0675, 0.598], [0.076, 0.192], [0.0928, 0.366], [0.1096, 0.442], [0.118, 0.314], [0.1264, 0.252],
           [0.1348, 0.301], [0.1433, 0.079], [0.1516, 0.11], [0.1601, 0.167], [0.1684, 0.051], [0.1853, -0.2], [0.2021, 0.153], [0.2694, -0.407],
           [0.2862, -0.202], [0.303, -0.442], [0.3199, -0.381], [0.3442, -0.345], [0.3535, -0.487], [0.361, -0.388], [0.3703, -0.691], [0.3778, -0.72],
           [0.3872, -0.651], [0.3946, -0.627], [0.4115, -0.718], [0.4208, -0.696], [0.4283, -0.772], [0.4376, -0.572], [0.4451, -0.794], [0.4545, -0.582],
           [0.4619, -0.695], [0.4713, -0.695], [0.4788, -0.606], [0.4881, -1.062], [0.4956, -0.827]]
      - label: "Main eclipses"
        style: points
        points:
          [[-0.496, -1.016], [-0.4867, -0.323], [-0.4792, -1.707], [-0.4698, -0.364], [-0.4624, -2.216], [-0.4455, -0.84], [-0.4287, -0.05], [-0.4194, -0.838],
           [-0.4119, 0.218], [-0.4025, -1.448], [-0.3857, -1.329], [-0.3689, -2.075], [-0.3352, -0.374], [-0.3184, -0.635], [-0.3016, -1.991], [-0.211, -0.406],
           [-0.2101, -0.436], [-0.1933, -1.292], [-0.1765, -0.511], [-0.1605, -1.218], [-0.1596, -1.345], [-0.1437, -1.384], [-0.1428, -1.744], [-0.1007, -0.143],
           [-0.0839, -0.04], [-0.067, -1.192], [-0.0502, -1.495], [-0.0419, -1.278], [-0.0334, -0.701], [-0.025, -1.416], [-0.0166, -0.034], [-0.0082, 0.934],
           [0.0077, 1.088], [0.0086, 1.781], [0.0254, 2.164], [0.0339, 0.665], [0.0423, 0.6], [0.0591, 0.551], [0.0676, -0.625], [0.0759, 0.058],
           [0.0844, 0.213], [0.1012, 0.724], [0.1096, -0.236], [0.118, 1.084], [0.1264, 0.367], [0.1432, 0.646], [0.1517, -0.923], [0.16, 0.378],
           [0.1937, -0.595], [0.2778, -0.847], [0.2946, -0.136], [0.3114, 0.144], [0.3283, 0.622], [0.3451, -0.255], [0.3526, 0.571], [0.3619, -0.735],
           [0.3694, -0.269], [0.3787, -0.9], [0.3862, -0.967], [0.3956, -1.447], [0.4031, -0.92], [0.4199, -0.517], [0.4292, -0.364], [0.4367, -0.716],
           [0.446, -0.094], [0.4535, -1.087], [0.4629, 0.029], [0.4797, -1.255], [0.4872, -0.677], [0.4965, -0.845]]
      - label: "Third star of 1 sun, 85.84 days"
        style: line
        points:
          [[-0.5, -0.795], [-0.4875, -0.815], [-0.4625, -0.85], [-0.44, -0.878], [-0.42, -0.9], [-0.4025, -0.917], [-0.3725, -0.941], [-0.345, -0.958],
           [-0.3125, -0.971], [-0.2975, -0.975], [-0.275, -0.978], [-0.2375, -0.977], [-0.1775, -0.967], [-0.1525, -0.967], [-0.1425, -0.969], [-0.125, -0.977],
           [-0.1125, -0.988], [-0.1, -1.003], [-0.0775, -1.039], [-0.0675, -1.05], [-0.0625, -1.05], [-0.0575, -1.045], [-0.055, -1.039], [-0.0525, -1.03],
           [-0.05, -1.018], [-0.0475, -1.002], [-0.045, -0.982], [-0.0425, -0.956], [-0.04, -0.924], [-0.0375, -0.885], [-0.035, -0.838], [-0.0325, -0.782],
           [-0.03, -0.717], [-0.0275, -0.642], [-0.025, -0.556], [-0.0225, -0.459], [-0.02, -0.351], [-0.0175, -0.234], [-0.015, -0.109], [-0.0125, 0.024],
           [-0.005, 0.435], [-0.0025, 0.566], [0, 0.689], [0.0025, 0.801], [0.005, 0.899], [0.0075, 0.982], [0.01, 1.048], [0.0125, 1.098],
           [0.015, 1.132], [0.0175, 1.151], [0.02, 1.156], [0.0225, 1.15], [0.025, 1.134], [0.0275, 1.11], [0.03, 1.08], [0.0325, 1.046],
           [0.035, 1.008], [0.045, 0.848], [0.05, 0.771], [0.055, 0.7], [0.06, 0.636], [0.065, 0.579], [0.0725, 0.504], [0.075, 0.482],
           [0.0825, 0.423], [0.0875, 0.388], [0.095, 0.342], [0.105, 0.289], [0.11, 0.265], [0.115, 0.242], [0.125, 0.2], [0.1425, 0.133],
           [0.1575, 0.08], [0.18, 0.004], [0.22, -0.124], [0.2475, -0.208], [0.2675, -0.267], [0.3025, -0.366], [0.32, -0.413], [0.34, -0.465],
           [0.355, -0.502], [0.3825, -0.568], [0.41, -0.629], [0.445, -0.7], [0.46, -0.728], [0.4775, -0.759], [0.5, -0.795]]
---

## Findings

**The finding left open whether a third star turns this pair's orbit. We see probable signs of one: a light star on an oval orbit of about 86 days.** The eclipses wander in time in a way that a steady clock cannot explain. The period is probable, not proven.

**1. The eclipses wander within a single month.** In TESS sectors 12, 66 and 91 both kinds of eclipse drift together by 1.9 to 2.3 minutes. In sector 91 most of it happens within a few days, around 27 April 2025. Afterwards the eclipses slide back slowly, over the next two sectors. The finding notes that the times stay within about two minutes. The step can already be seen in its own table.

**2. A third star on an oval orbit gives this shape.** It rushes past the pair once per orbit, and the eclipse times step. We tested all periods from 18 to 260 days. Four fitted best:

| Period | Misfit of 147 eclipse times | Misfit of 53 Gaia positions |
|---|---|---|
| no third star | 554 | 48.0 |
| 76.5 days | 97 | 46.5 |
| **85.84 days** | **72** | **29.0** |
| 97.5 days | 86 | 41.8 |
| 112 days | 117 | 45.4 |

Lower is better. The eclipse times favoured 86 days before we looked at the positions. The positions then gave 86.1 days as their best period, from a search of 20 to 1,500 days that used no eclipse times.

**3. The size makes sense.** With real masses and gravity, a third star of about 0.5 to 2 suns fits as well as a free curve. This assumes a pair of 5 to 11 suns. Such a star would move the pair by about 0.08 thousandths of an arcsecond; Gaia gives 0.065. The two orbits would be tilted against each other by roughly 40 degrees. The ovalness is about 0.6 to 0.7. The third star then never comes closer than about 6 times the width of the pair.

**4. It could switch the eclipses on and off.** This third star would turn the pair's orbit once in roughly 80 to 160 years. The finding saw its two eclipse seasons begin 75 to 90 years apart.

**5. One of the two stars pulsates.** This is a separate result. Outside the eclipses the light rises and falls in several slow waves. Three are there in every sector from 2019 to 2025: about 0.80, 0.74 and 1.035 per day, each 0.2 to 0.7% strong. In the middle of the main eclipse 71 ± 6% of these waves vanish, in the second 25 ± 6% (sectors 91 to 93). So the waves come from the star that is hidden in the main eclipse, the one with the brighter surface.

## Can this be checked?

Yes, with a small telescope that times eclipses to about half a minute.

| Date (good to about 2 days) | What should happen |
|---|---|
| 16 March 2027 | eclipses step later by about 2 minutes within about a week |
| until early June | they slide back slowly |
| **10 June 2027** | the same step again |
| 4 September 2027 | and again |

March alone cannot decide, because periods of 76.5 and 97.5 days also give a step in mid-March (112 days gives one around 1 March). June can: 76.5 days puts the step around 30 May, 97.5 days around 17 June and 112 days around 21 June. The second eclipses are the better clock.

## Controls

- **Clock of TESS.** We timed other eclipsing stars nearby in the same sectors with the same code. On average they show 14%, 3% and 15% of this wander (5, 8 and 8 stars). No single one shows more than 45%.
- **The pulsation.** We took the waves out and timed every eclipse again. The wander stays. So the pulsation does not cause it.
- **Nearby stars.** We fitted the same 86-day orbit to Gaia positions of 60 ordinary stars nearby. Their median gain is 3.3 and the highest 15.3. HD 319866 has 19.0.
- **Shuffled positions.** At the period given by the eclipses, 7 of 5,000 shuffles gain as much.
- **Sectors left out.** Without sector 12, 39, 92 or 93, 85.84 days stays the best of the four periods. Without 66 or 91 it ties with 76.5 days.
- **Each kind of eclipse alone.** Second eclipses alone clearly prefer 85.84 days (27 against 41 and more). Main eclipses alone hardly choose (41 against 43 to 44).
- **A larger aperture.** It gives the same order, with a smaller lead: 122 against 132, 148 and 185.

## Tests that weaken the case

- **Random dates.** We kept the wander inside the sectors but moved sectors 12, 39 and 66 to random dates. Of 200 such sets, 15 fit some period as well as the real data do. The eclipse times alone therefore show a wander, but do not prove 86 days.
- **Positions alone.** In 133 of 300 shuffles some period between 20 and 1,500 days does as well as the real best one. The positions count only because they agree with the eclipses.

## Limits

- Each sector and each kind of eclipse has its own constant in our fit, because the spacing between the two kinds changes by a few minutes over the years, as the finding says. If we force one common clock, every fit is poor (misfit near 800 or more) and about 114 days comes out best. We have not explained the slow change of the spacing.
- Main eclipses scatter by 0.6 minutes around the orbit, second eclipses by 0.13. The uneven face of the pulsating star may be the cause. We did not test this.
- Our errors of 0.22 and 0.75 minutes were chosen by looking at the scatter.
- The mass of the pair is assumed. Ovalness and mass of the third star can be traded against each other.
- In the separate fits of single sectors, the list for sector 12 contains a doubled wave at 1.258 per day with an absurd strength. It is a fault of that fit and was not used.
- Fifteen Gaia speeds exist, but their errors of 20 km/s and more are too large for this test.
- One web search of our own found no earlier report. Otherwise we relied on the search log of the finding.

## Next steps

- Time second eclipses from late May to late June 2027.
- Take spectra for three months. The pair as a whole should swing by up to roughly 10 to 20 km/s either way, fastest in mid-March and around 10 June.
