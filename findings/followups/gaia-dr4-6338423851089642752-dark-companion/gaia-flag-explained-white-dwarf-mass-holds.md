---
parent: gaia-dr4-6338423851089642752-dark-companion
id: gaia-flag-explained-white-dwarf-mass-holds
title: "TIC 189805773: the open Gaia flag is explained, and the mass holds"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry was held back by an unread Gaia flag. The flag says that Gaia tried to add its velocities and gave up. 76% of strong orbits carry it. A blind refit confirms the orbit and a companion of 1.05 to 1.15 suns."
reproduce:
  command: cd findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds && bash fetch.sh; python3 run.py; python3 ctl.py; python3 sig.py; python3 final.py; python3 mass.py; python3 vetast.py; python3 flags.py; python3 next.py
  files:
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/fetch.sh
      label: "Fetches all Gaia data"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/orb.py
      label: "Archive query"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/ctlq.py
      label: "Orbits of the targets and controls"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/mk.py
      label: "Star list"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/targ.csv
      label: "Gaia orbits of the targets"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/pool.csv
      label: "Gaia orbits of the control pool"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/all.csv
      label: "Stars used"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/pull.py
      label: "Gaia visit spectra"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/rv.py
      label: "Gaia visit times"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/ep.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/quad.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/pat.txt
      label: "Line patterns from bright dwarfs"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/joint.py
      label: "Fit of all visit spectra at once"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/orbfit.py
      label: "The same fit along a known sky orbit"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/run.py
      label: "Runs it on every star"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/res.csv
      label: "Its output"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/ctl.py
      label: "Summary of the controls"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/ctl.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/sig.py
      label: "Shuffled visits"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/sig.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/final.py
      label: "All line patterns"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/final.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/orbit.py
      label: "Orbit fit to raw star tracking"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/mass.py
      label: "Masses, leave-out and scan-angle tests"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/mass.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/vetast.py
      label: "Blind fit with a new period search in each redraw"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/vetast.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/flags.py
      label: "Counts the solution flags"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/flags.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/next.py
      label: "Dates for new velocities"
    - path: findings/followups/gaia-dr4-6338423851089642752-dark-companion/code/gaia-flag-explained-white-dwarf-mass-holds/next.txt
      label: "Its output"
  data_inputs: "Gaia DR4 epoch astrometry, visit spectra, nss_two_body_orbit, nss_masses and gaia_source"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Predicted speed of the star (km/s)"
  series:
    - label: "Predicted speed, sign may be flipped"
      color: "#3aa0ff"
      style: line
      points:
        - [2026.98, -2.2]
        - [2027.05, 0.7]
        - [2027.12, 2.6]
        - [2027.19, 3.8]
        - [2027.26, 4.7]
        - [2027.32, 5.2]
        - [2027.39, 5.6]
        - [2027.46, 5.9]
        - [2027.53, 6.0]
        - [2027.6, 6.1]
        - [2027.67, 6.2]
        - [2027.73, 6.2]
        - [2027.8, 6.2]
        - [2027.87, 6.1]
        - [2027.94, 6.1]
        - [2028.01, 6.0]
        - [2028.08, 5.9]
        - [2028.15, 5.8]
        - [2028.21, 5.7]
        - [2028.28, 5.5]
        - [2028.35, 5.4]
        - [2028.42, 5.2]
        - [2028.49, 5.1]
        - [2028.56, 4.9]
        - [2028.62, 4.7]
        - [2028.69, 4.6]
        - [2028.76, 4.4]
        - [2028.83, 4.2]
        - [2028.9, 4.0]
        - [2028.97, 3.7]
        - [2029.03, 3.5]
        - [2029.1, 3.3]
        - [2029.17, 3.0]
        - [2029.24, 2.8]
        - [2029.31, 2.5]
        - [2029.38, 2.2]
        - [2029.45, 1.9]
        - [2029.51, 1.6]
        - [2029.58, 1.3]
        - [2029.65, 0.9]
        - [2029.72, 0.5]
        - [2029.79, 0.1]
        - [2029.86, -0.3]
        - [2029.92, -0.7]
        - [2029.99, -1.2]
        - [2030.06, -1.8]
        - [2030.13, -2.4]
        - [2030.2, -3.0]
        - [2030.27, -3.8]
        - [2030.34, -4.6]
        - [2030.4, -5.5]
        - [2030.47, -6.5]
        - [2030.54, -7.8]
        - [2030.61, -9.2]
        - [2030.68, -10.8]
        - [2030.75, -12.8]
        - [2030.81, -15.1]
        - [2030.88, -17.6]
        - [2030.95, -19.6]
        - [2031.02, -19.3]
        - [2031.09, -15.0]
        - [2031.16, -8.9]
        - [2031.23, -3.8]
        - [2031.29, -0.3]
        - [2031.36, 1.9]
        - [2031.43, 3.4]
evidence:
  - label: "Meaning of the flag"
    value: "Combination with velocities tried and rejected"
  - label: "Strong Gaia orbits with the same flag"
    value: "76%"
  - label: "Period, blind refit"
    value: "1558.5 days (entry: 1559.8)"
  - label: "Companion mass"
    value: "1.08 suns (1.12 with the listed parallax)"
  - label: "Chance above 1.38 suns"
    value: "below 1 in 400"
  - label: "Speed swing in Gaia spectra"
    value: "-7 +- 11 km/s; predicted +13 or -13, undecided"
---

The entry kept this star one grade lower because Gaia's solution flag is not zero. We looked the flag up and tested the orbit again.

## Findings

**The flag is not a warning about the orbit.** The value 54606145481867264 is three bits. The Gaia DR4 documentation gives their names:

| Bit | Name | Meaning |
|---|---|---|
| 49 | COMBINATION_REJECTED_BAD_F2 | A combination was rejected for its poor fit |
| 54 | ASTRO_SPECTRO_TRIED | Gaia tried to combine wobble and velocities |
| 55 | COMBINATION_FAILED | That attempt failed |

So Gaia kept the plain sky orbit. This is common: of 66,190 sky orbits with a significance above 100, 76% have exactly this value.

**The velocities look like the reason.** Gaia lists speeds for 22 visits of this star. Several are impossible, such as -804 and +978 km/s. They are misreadings of weak lines. No orbit can fit them.

**The orbit is real.** The blind fit gives 1558.5 days, an eccentricity of 0.64 and a wobble of 6.01 mas. The entry has 1559.8, 0.64 and 5.99.

**The mass holds.**

| Parallax used | Companion mass in suns (68% range) |
|---|---|
| With Gaia's tentative correction | 1.08 (1.05 to 1.10) |
| As listed in the entry | 1.12 (1.09 to 1.15) |

The entry gives 1.07 (1.05 to 1.09). It uses the corrected parallax for the mass, but lists the uncorrected one. A neutron star is not needed: none of 400 redrawn data sets goes above 1.38 suns. A heavy white dwarf fits well.

**The spectra do not decide.** We fitted the 23 visit spectra along the predicted speed curve. The swing is -7 ± 11 km/s. A dark companion predicts +13 or -13. The value -13 fits as well as a star at rest.

## How we did it

- **Orbit.** We fitted the raw Gaia star tracking again, with a blind period search that does not know the published orbit.
- **Mass.** We drew the visits at random 400 times, refitted, and turned each orbit into a companion mass. We used Gaia's mass for the visible star.
- **Speeds.** For a dark companion the sky orbit predicts the speed curve of the star, apart from its sign. We fitted all visit spectra at once along that curve.

## Controls

- **Speeds.** 34 other stars of G 15 to 16.1 with a Gaia sky orbit have enough line signal. 30 of them agree with the predicted speed within 2 errors. The mean ratio of measured to predicted speed is 0.94 ± 0.07. For 21 the orbit clearly beats a star at rest.
- **Scan direction.** A false wobble from a half-resolved pair of stars would follow the scan angle. The orbit beats that model by 13,000 in BIC, even if the star may also accelerate.
- **Leaving visits out.** Each half of the data, and the data without any one year, give nearly the same mass. Even without the five visits that push the mass up most, it is 1.03.

## Limits

- 23 visits are few, and the data cover 1.2 orbits.
- We did not test the entry's brightness and colour checks again. A close pair of two faint objects as companion is not excluded by our tests.

## Next steps

- **Drop the flag caveat** in the entry.
- **Velocities.** The speed changes slowly until 2030. It rises by about 8 km/s from now until September 2027. Two spectra with errors of 1 km/s, now and then, would test the orbit.
- The other four stars of this set are in the [report on TIC 189644408](https://skydex.org/gaia-dr4-5657994653655153408-dark-companion).
