---
parent: five-binaries-eclipses-changed-century
id: an-puppis-has-a-third-star-in-373-days
title: "AN Puppis: the missing third star, in a 373-day orbit that Gaia does not list"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "AN Puppis very likely has the third star the finding missed. Gaia positions show an unlisted orbit of 373 days, and that orbit foretells how early or late the TESS eclipses come: 4.0 minutes expected, 4.15 seen. CW Vel and ASAS J065416-0751.8 swing too, but that proves little."
reproduce:
  command: cd findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/chart.csv
      label: The numbers in the chart
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/run.sh
      label: "Runs every test"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/tap.py
      label: "Gaia archive query"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/nbget.py
      label: "Fetches neighbour stars"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/stars.py
      label: "AN Pup and nine neighbour binaries"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/sunclock.py
      label: "TESS clock"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/pick.py
      label: "Place on the detector"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/pick.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/lcs.py
      label: "Light curves and eclipse times"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/lcs.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/clean2.py
      label: "Same, slow flicker taken out"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/clean2.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/wav.py
      label: "Slow flicker"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/wav.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/ap.py
      label: "Reads Gaia passes"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/outer.py
      label: "Orbit from Gaia positions"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/both.py
      label: "Period search in times and positions"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/both.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/joint.py
      label: "Times alone, positions alone, both"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/joint.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/strict.py
      label: "Gaia orbit foretells the eclipse times"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/strict.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/others.py
      label: "Eclipse times of the other four"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/others.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/strict4.py
      label: "The same test for all five"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/strict4.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/odds.py
      label: "Random delays for the other four"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/odds.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/ctrl.py
      label: "Blank sets, random delays, halves"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/ctrl.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/nbo.py
      label: "Neighbour stars, any orbit size"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/nbo.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/fake.py
      label: "Neighbour stars, sensible orbits"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/fake.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/phys.py
      label: "One true orbit for both"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/phys.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/mass.py
      label: "Mass and tipping speed"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/mass.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/rvs.py
      label: "Gaia speeds"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/rvs.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/phot.py
      label: "Gaia eclipses"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/phot.txt
      label: "Output"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/lines.py
      label: "Chart"
    - path: findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/lines.txt
      label: "Output"
  data_inputs: "Gaia DR4 single-pass positions, speeds and brightness of AN Pup, positions of DN Cep, CW Vel, V1216 Sco, ASAS J065416-0751.8 and 63 neighbour stars (ESA); TESS full-frame cutouts of these five and nine neighbour binaries (MAST)"
evidence:
  - label: "Outer orbit"
    value: "372.6 +- 1.3 days, ovalness 0.25 +- 0.07"
  - label: "Eclipse swing expected from Gaia positions alone"
    value: "4.0 +- 0.5 minutes to each side"
  - label: "Eclipse swing in TESS"
    value: "4.15 +- 0.4 minutes; misfit of 14 mean times falls from 270 to 22"
  - label: "Third star"
    value: "1.7 to 2.5 suns for a pair of 5 to 9 suns"
  - label: "Can it cause the fading?"
    value: "up to 0.23 +- 0.11 degrees a year; about 0.27 needed; only if the orbits are well tilted to each other"
  - label: "Parallax"
    value: "0.512 +- 0.035 mas; Gaia lists 0.326"
  - label: "Neighbour stars"
    value: "none of 63 orbits foretells the eclipse times as well; one shows a strong one-year fake"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/five-binaries-eclipses-changed-century/code/an-puppis-has-a-third-star-in-373-days/chart.csv", "x": "x", "y": ["s2"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Place in the 373-day orbit"
    y_label: "Minutes late"
    series:
      - label: "TESS eclipses, mean of each sector"
        style: points
        points:
          [[0.6489, -4.43], [0.6245, -3.761], [0.5486, -3.844], [0.1592, 2.862], [0.2328, 2.31], [0.3063, 0.533], [0.364, -0.777], [0.6453, -4.486],
           [0.6281, -6.115], [0.5471, -3.603], [0.1594, 3.698], [0.2367, 1.964], [0.3043, 1.014], [0.3616, 0.581]]
      - label: "Expected from Gaia positions alone"
        style: line
        points:
          [[0, 1.687], [0.01, 1.948], [0.02, 2.188], [0.03, 2.407], [0.04, 2.603], [0.05, 2.775], [0.06, 2.921], [0.07, 3.042],
           [0.08, 3.137], [0.09, 3.207], [0.1, 3.252], [0.11, 3.274], [0.12, 3.274], [0.13, 3.253], [0.14, 3.213], [0.15, 3.153],
           [0.16, 3.077], [0.17, 2.985], [0.18, 2.879], [0.19, 2.76], [0.2, 2.628], [0.21, 2.486], [0.22, 2.334], [0.23, 2.174],
           [0.24, 2.006], [0.26, 1.65], [0.27, 1.464], [0.29, 1.079], [0.31, 0.683], [0.38, -0.734], [0.41, -1.326], [0.43, -1.708],
           [0.45, -2.076], [0.46, -2.254], [0.48, -2.596], [0.5, -2.918], [0.52, -3.217], [0.54, -3.492], [0.56, -3.739], [0.58, -3.956],
           [0.59, -4.053], [0.6, -4.141], [0.61, -4.221], [0.62, -4.291], [0.63, -4.352], [0.64, -4.404], [0.65, -4.445], [0.66, -4.477],
           [0.67, -4.497], [0.68, -4.507], [0.69, -4.505], [0.7, -4.492], [0.71, -4.467], [0.72, -4.429], [0.73, -4.378], [0.74, -4.315],
           [0.75, -4.238], [0.76, -4.147], [0.77, -4.042], [0.78, -3.923], [0.79, -3.79], [0.8, -3.641], [0.81, -3.478], [0.82, -3.3],
           [0.83, -3.106], [0.84, -2.898], [0.85, -2.675], [0.86, -2.438], [0.87, -2.186], [0.88, -1.921], [0.89, -1.644], [0.9, -1.356],
           [0.91, -1.058], [0.92, -0.752], [0.97, 0.817], [0.98, 1.119], [0.99, 1.41], [1, 1.687]]
---

## Findings

**The finding shows that the eclipses of AN Puppis have faded for a century. A third star could tip the pair out of line, but Gaia DR4 lists none, and the finding could not find a period. We find very likely that third star: it circles the pair every 373 days. Two kinds of data that share nothing agree on it.**

**1. Gaia's positions.** Gaia DR4 gives the position of AN Puppis in 118 single passes. A straight path leaves 0.072 mas of unexplained scatter; ordinary neighbours have about 0.015. With an orbit of 373 days 0.006 mas is left. The fit improves by 176 (in −2 ln likelihood). In a search over all periods the next best, near 53 days, is about 30 worse.

**2. Eclipse times.** We timed the eclipses in seven TESS sectors with our own program. As the finding noted, they run early and late. From sector 108 to 111 both kinds of eclipse slide earlier, by 3.8 and 3.3 minutes. This is what light travel does: when the pair is on the far side of its orbit, its light arrives later.

**3. The two agree.** We took the complete orbit from the positions alone and asked what the eclipses should do (chart).

| | Gaia positions alone | Eclipse times |
|---|---|---|
| Swing, to each side | 4.0 ± 0.5 minutes | 4.15 ± 0.4 minutes |
| Direction of the orbit | 35 ± 15 degrees | 31 ± 32 degrees |
| Misfit of 14 mean times | | 270 without an orbit, 22 with Gaia's |

**4. The orbit, from both together.**

| | |
|---|---|
| Period | 372.6 ± 1.3 days |
| Ovalness | 0.25 ± 0.07 |
| Tilt | 90 ± 6 degrees (seen almost edge-on) |
| Path of the pair, half axis | 0.488 ± 0.025 au |
| Third star, if the pair weighs 5, 7 or 9 suns | 1.7, 2.1 or 2.5 suns |
| Parallax | 0.512 ± 0.035 mas (Gaia DR4 lists 0.326) |

The orbit lasts almost one year, so Gaia's standard solution mixed it up with the parallax. AN Puppis would be about 2.0 and not 3.1 kiloparsecs away.

**5. It can do the fading.** The finding's simple model needs the tilt of the pair to change by about 0.27 degrees a year. For a pair of 7 suns this third star can change it by up to 0.23 ± 0.11 degrees a year. So it is strong enough, but only if the two orbits are well tilted to each other, roughly 40 to 60 degrees. The data allow that; they do not measure it.

**6. The other four binaries.** The finding asked for eclipse times over the outer orbits that Gaia lists. We did the same test with our own fit to Gaia's positions.

| Star | Swing expected from Gaia | Swing in TESS eclipses | Verdict |
|---|---|---|---|
| CW Vel | 6.1 ± 1.7 min | 5.7 ± 1.3 min | clear swing, size agrees; not a proof |
| ASAS J065416-0751.8 | 4.2 ± 0.5 min | 3.1 ± 0.6 min | clear swing, size agrees; not a proof |
| V1216 Sco | 7.0 ± 1.1 min | 9.7 ± 4.6 min | fits, weak |
| DN Cep | 3.4 ± 0.3 min | 4.1 ± 3.2 min | not settled |

For CW Vel and ASAS J065416-0751.8 both kinds of eclipse move together. Gaia's orbit explains most of their misfit, but not all (3,256 falls to 1,095 and 675 to 81). Small changes to the orbit fit the times fully, to 1.9 and 0.3. For CW Vel this pushes the ovalness to the edge of our search (0.90), so we do not quote a new orbit. **This does not prove the link.** Random delays with the same misfit to a steady clock fit Gaia's orbit as well in 37% of cases for CW Vel and in 24% for ASAS J065416-0751.8, because only four visits exist.

## Controls

- **Steady clocks.** Nine neighbour binaries went through the same program. The main eclipses of five stay within 0.2 minutes of a steady clock. The other four do not. One of them, Gaia DR4 5715134280094479488, slides by 1.7 minutes over sectors 108 to 111 and may have a third body of its own.
- **Neighbour stars in Gaia.** We searched 63 ordinary stars for orbits of 330 to 410 days. The median gain is 11, but one star gains 131 with an absurd orbit of 23 mas and a period of one year. With sensible orbit sizes the highest gains are still 111 and 89. **So the positions alone would not be safe proof.** None of these 63 orbits foretells the eclipse times of AN Puppis as well as its own; the closest has a misfit of 25, the median 115.
- **Exactly one year?** Held at 365.25 days, the positions fit worse by 35.
- **Blank and shuffled sets.** In 180 made-up sets without an orbit the gain was 27.5 at most.
- **Random delays.** If each sector had a random delay, the times would fit Gaia's orbit this well, with the right size, in 0.1% of cases. If sectors 108 to 111 slide on a straight line, as they do, it is 2%.
- **Slow flicker.** AN Puppis varies by about 0.4% with a period near 2.1 days. Taking this out does not change the times.

## Tests that did not settle anything

- **Period from the eclipse times alone.** Many periods fit, for example 361, 442 and 790 days. The period comes from Gaia.
- **Gaia's speeds.** 35 single speeds have errors near 17 km/s. The outer orbit shows with 0.5 ± 0.34 of its expected strength.
- **Gaia's own eclipses, 2014 to 2020.** They prefer 0.3 to 0.75 of the expected delay and allow both zero and the full size. They exclude delays of the opposite sign.
- **Sector 61.** The finding is right: the star lies on the edge of the detector.

## Limits

- The TESS visits cover only the part of the outer orbit between 0.16 and 0.65. The early half is untested.
- We assume that the third star adds no light. If it does, the parallax and sizes shift.
- Half of Gaia's passes alone give unsteady values (parallax 0.26 to 0.99 mas). Only the full set, or positions and times together, pin them down.
- Our first orbit search began at 500 days and missed the 373-day orbit. A search over all periods found it.
- For ASAS J065416-0751.8 and CW Vel only four visits exist, with one free size and clock. They test the size, not the period.
- One web search found no earlier report of a third star in AN Puppis.

## Next steps

- **Time the eclipses of AN Puppis.** Against a steady clock they should come 4.5 ± 0.6 minutes early in mid-April 2027 and 3.4 ± 1.0 minutes late in mid-September 2027.
- Spectra over a year: the pair as a whole should swing by about 30 km/s in total.

## Correction

- 2 January 2027: the first version said that CW Vel and ASAS J065416-0751.8 "now show their third star in two ways". We had not tested random delays for them. We now have, and the claim was too strong. The result for AN Puppis is unchanged.
