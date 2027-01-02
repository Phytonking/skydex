---
parent: two-red-dwarfs-with-a-hidden-partner
id: steady-beat-is-no-proof-but-the-color-helps
title: "Two red dwarfs with a hidden partner: the steady beat proves little, the color helps"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "Both stars remain good candidates. Spotted red dwarfs can keep as steady a beat, so that argument is weak. But the green wave is only 0.70 and 0.40 of the red one, as in a proven white dwarf pair; four spotted stars have 0.97 to 1.28. DESI holds no second speed."
reproduce:
  command: cd findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/chart.csv
      label: The numbers in the chart
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/fetchc.sh
      label: "Fetches the comparison stars"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/rvtab.sh
      label: "Fetches DESI single-exposure speeds"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/run.sh
      label: "Runs every test"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/seven.csv
      label: "The seven stars, from the finding"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/pool.csv
      label: "Fast red dwarfs in Gaia DR3"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/pick.py
      label: "Picks the comparison stars"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/pick.txt
      label: "Output"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/control.csv
      label: "The 95 comparison stars"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/ten.txt
      label: "The ten with a clear wave"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/class.csv
      label: "Their Gaia DR4 scores"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/sunclock.py
      label: "Barycentric clock"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/light.py
      label: "Periods and dips"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/light.txt
      label: "Output"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/years.py
      label: "Both parts of the wave year by year"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/years.txt
      label: "Output"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/steady.py
      label: "Wander of the beat"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/steady.txt
      label: "Output"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/colour.py
      label: "Size of the wave by color"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/colour.txt
      label: "Output"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/exposures.py
      label: "DESI single exposures"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/exposures.txt
      label: "Output"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/chart.py
      label: "Chart data"
    - path: findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/chart.txt
      label: "Output"
  data_inputs: "ZTF g, r and i light curves (IRSA); Gaia DR4 epoch photometry and classifier scores, Gaia DR3 short-timescale list (ESA); DESI DR1 stellar catalogue, single-exposure speeds"
evidence:
  - label: "Green wave against red wave, J1150+5218"
    value: "0.70 +- 0.14"
  - label: "Green wave against red wave, J1734+1347"
    value: "0.40 +- 0.18"
  - label: "The same, known red and white dwarf J1248+5408"
    value: "0.61 +- 0.05"
  - label: "The same, four clearly spotted red dwarfs"
    value: "0.97 to 1.28"
  - label: "Spotted stars with a steadier beat than both"
    value: "2 of 4"
  - label: "DESI DR1 exposures per star"
    value: "one for each of the seven"
  - label: "J1150+5218, dip that should be deeper"
    value: "4.1 +- 0.4% shallower"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/two-red-dwarfs-with-a-hidden-partner/code/steady-beat-is-no-proof-but-the-color-helps/chart.csv", "x": "x", "y": ["s1", "s2", "s3"]}
    mode: "scatter"
    x_label: "Wander of the beat from 2014 to 2025 (share of a cycle)"
    y_label: "Green wave divided by red wave"
    series:
      - label: "Spotted red dwarfs"
        style: points
        points:
          [[0.018, 1.03], [0.036, 0.97], [0.02, 1.16], [0.047, 1.28]]
      - label: "Pairs known before"
        style: points
        points:
          [[0.014, 0.83], [0.012, 0.94], [0.012, 0.61], [0.01, 1.07]]
      - label: "The two candidates"
        style: points
        points:
          [[0.027, 0.7], [0.034, 0.4]]
---

## Findings

**Both stars remain good candidates. One argument of the finding is weaker than it says, and a better one takes its place. Spotted single stars can keep a beat as steady as these two. But their light waves have another color. In that test both candidates look like a proven pair and not like spotted stars. The missing proof, a second speed, is not in DESI's public data.**

**1. A steady beat does not rule out spots.** The finding says that spots wander, while both lights kept their beat from 2014 to 2025. We followed 95 nearby red dwarfs with light cycles of 1.2 to 4 hours through the same Gaia and ZTF years. Ten have a wave of at least 2.5%. Gaia DR4 calls four of these spotted with a score above 0.6, and gives them low scores for pairs.

| Star | Wander of the beat, share of a cycle |
|---|---|
| J1150+5218 | 0.027 |
| J1734+1347 | 0.034 |
| Four spotted stars | 0.018, 0.020, 0.036, 0.047 |
| Four pairs known before | 0.010, 0.012, 0.012, 0.014 |

Two of the four spotted stars are steadier than both candidates.

**2. The color of the wave speaks for pairs.** Dark spots are cooler than the star. They dim green light at least as much as red light. An egg-shaped star beside a white dwarf can do the opposite, because the white dwarf adds steady blue light. We compared the size of the wave in ZTF's green and red light (chart).

| Star | Green wave divided by red wave |
|---|---|
| **J1150+5218** | **0.70 ± 0.14** |
| **J1734+1347** | **0.40 ± 0.18** |
| J1248+5408, known red and white dwarf | 0.61 ± 0.05 |
| Four spotted stars | 0.97, 1.03, 1.16, 1.28 (± 0.04 to 0.18) |
| Three other known pairs | 0.83, 0.94, 1.07 |

J1734+1347 lies 3 errors below the lowest spotted star, and J1150+5218 2 errors. The finding had already seen the weak green wave of J1734+1347. New are J1150+5218 and the comparison with spotted stars. A ratio near 1 does not rule out a pair, as the last row shows.

**3. DESI has only one exposure of each star.** We looked through DESI's catalog of single exposures in Data Release 1. All seven stars of the finding have exactly one. So the swing back cannot be found there. The catalog speeds agree with the finding: 238.8 ± 3.5 km/s for J1150+5218 and 210.3 ± 2.3 for J1734+1347. The second one carries a warning flag.

## An oddity in J1150+5218

The speed says which dip should be deeper. The star was racing away when DESI looked. A quarter of an orbit later its pointed end faces us. That end is cooler, so this next dip should be the deeper one.

| Star | Next dip against the other dip, red light |
|---|---|
| J0308-0054, known pair | 5.4 ± 0.4% deeper |
| J1041+5004, known pair | 3.4 ± 0.4% deeper |
| J1618+5604, known pair | 1.6 ± 0.4% deeper |
| J1021+0753 | no difference (0.1 ± 0.9%) |
| J1248+5408, known pair | **1.7 ± 0.3% shallower** |
| J1734+1347 | 1.7 ± 0.6% shallower |
| **J1150+5218** | **4.1 ± 0.4% shallower** |

Its two bright moments also differ, by 5 to 7% in red light. The egg shape alone cannot do this. The uneven part kept its place from 2014 to 2025.

This does not rule out a pair, since the proven pair J1248+5408 does the same. But part of the light of J1150+5218 is not explained by its shape. Steady spots on a star in a pair would be one way. So its light should not be used alone to fix the tilt of the orbit or the weight of the partner.

## Controls

- **The known pairs.** The same programs ran on all seven stars of the finding. Our orbits agree with its cycles.
- **Comparison stars without bias by name.** They come from Gaia's list of fast variable stars, chosen by distance, color, cycle and brightness.

## Limits

- Only four comparison stars are clearly spotted. We set the limits of 2.5% and 0.6 after seeing the data.
- Of the other six stars with a clear wave, two have a low ratio like the candidates (0.66 and 0.67). Gaia scores one as eclipsing (0.80) and the other as stretched (0.40). Nobody has shown what they are. One more has a green wave that runs opposite to the red one, so its cycle may be wrong.
- Of the 95 stars, 18 had too little light data, and 59 showed no wave that could be followed.
- The green light of J1150+5218 is faint in ZTF. Two errors are not proof.
- One web search for both names found no speed or orbit.

## Next steps

- The finding's plan stands: six to eight short spectra in one night.
- Better green light curves of J1150+5218 from a 1 to 2 meter telescope would settle the color test in two nights. A ratio above 0.95 would speak for spots.
