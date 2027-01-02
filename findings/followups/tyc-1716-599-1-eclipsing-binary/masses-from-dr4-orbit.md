---
parent: tyc-1716-599-1-eclipsing-binary
id: masses-from-dr4-orbit
title: "Both masses from the Gaia DR4 orbit and the TESS eclipses"
kind: follow-up
author: "Tim Swanson (@collectrix)"
date: 2027-01-02
summary: "The Gaia DR4 double-lined orbit with an eclipse fit to TESS sectors 56 and 83 gives masses of 1.20 and 1.08 solar masses (about 3%, from Gaia's quoted errors). The eclipse times show no difference between the two sectors."
evidence:
  - label: Masses
    value: "1.20 +/- 0.04 and 1.08 +/- 0.04 solar masses"
  - label: Sum of radii
    value: "2.34 +/- 0.06 solar radii; inclination 81.1 +/- 0.5 deg"
  - label: Period
    value: "TESS 2.445581 d; DR4 2.445536 +/- 0.000022 d (2.0 sigma)"
reproduce:
  command: "python3 findings/followups/tyc-1716-599-1-eclipsing-binary/code/masses-from-dr4-orbit/check.py"
  files:
    - path: findings/followups/tyc-1716-599-1-eclipsing-binary/code/masses-from-dr4-orbit/check.py
      label: "Masses, radii and period comparisons (Python standard library)"
    - path: findings/followups/tyc-1716-599-1-eclipsing-binary/code/masses-from-dr4-orbit/inputs.csv
      label: "DR4 orbit values and the results of the light-curve fit"
    - path: findings/followups/tyc-1716-599-1-eclipsing-binary/code/masses-from-dr4-orbit/times.csv
      label: "36 eclipse times measured from TESS-SPOC"
  data_inputs: "Gaia DR4 nss_two_body_orbit and nss_masses; Gaia DR3 tbosb2; TESS-SPOC sectors 56 and 83"
---
## Findings
Gaia DR4 lists a double-lined orbit: K1 = 97.0 +/- 1.8 and K2 = 108.4 +/- 1.6 km/s, which gives minimum masses of 1.16 and 1.04 solar masses. A fit to the TESS-SPOC eclipses (circular orbit, two spheres) gives an inclination of 81.1 +/- 0.5 deg, close to the entry's 81.6, so the masses are 1.20 +/- 0.04 and 1.08 +/- 0.04. These errors rest on Gaia's quoted velocity errors. The orbit fit has a poor goodness-of-fit (23.8), and the DR3 velocities would give masses about 4% lower, so the true errors may be larger.

The radii add to 2.34 +/- 0.06 solar radii. The eclipses do not fix their ratio well. Taking it as 0.72 to 1.08, guided by the mass ratio of 0.90, gives about 1.23 and 1.11, each uncertain by about 0.1. This is not a joint fit: the velocities enter only through Gaia's orbit.

DR4's nss_masses table gives 1.06 +/- 0.11 and 0.95 +/- 0.10. It takes the first mass from a brightness-based estimate and the second from the velocity ratio. Both are about 0.9 error bars below the orbit's minimum masses, so we use the orbit-based values.

On the periods: DR3's 2.445924 d differs from the TESS value by 0.00034 d, about 14 times its quoted error; DR4 differs by only 2 sigma. Our 36 eclipse times fit one period with a scatter of 20 s. Fitted separately, sector 56 gives 2.445573 +/- 0.000020 d and sector 83 gives 2.445568 +/- 0.000009 d, so we do not find a difference between the sectors. The small remaining scatter may come from spots. Two sectors cannot test for a wide third star.

Limits: spots and gravity distortion are not modelled; errors on the light-curve values are our estimate of the systematics.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
