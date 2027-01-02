---
parent: hd-34260-eclipsing-binary
id: tidal-signal-eccentric-orbit
title: "A brightness change around each eclipse, as expected from tides in an eccentric orbit"
kind: follow-up
author: "Tim Swanson (@collectrix)"
date: 2027-01-02
summary: "Brightness changes of about 0.7% around each eclipse fit a heartbeat-type tidal model with eccentricity about 0.43, though a plain curve fits as well. A Gaia DR4 astrometric orbit gives the same period, 12.608 +/- 0.006 d. A third star is not excluded."
evidence:
  - label: Tidal fit to TESS-SPOC
    value: "e = 0.43; scatter 918 to 427 ppm (circular tide: 908)"
  - label: Gaia DR4 astrometric orbit
    value: "P = 12.6079 +/- 0.0064 d, e = 0.24 +/- 0.22, inclination 83 +/- 9 deg"
reproduce:
  command: "python3 findings/followups/hd-34260-eclipsing-binary/code/tidal-signal-eccentric-orbit/check.py"
  files:
    - path: findings/followups/hd-34260-eclipsing-binary/code/tidal-signal-eccentric-orbit/check.py
      label: "Period, predicted times, companion mass and tidal fit (Python standard library)"
    - path: findings/followups/hd-34260-eclipsing-binary/code/tidal-signal-eccentric-orbit/inputs.csv
      label: "DR4 and entry values"
    - path: findings/followups/hd-34260-eclipsing-binary/code/tidal-signal-eccentric-orbit/lc_bins.csv
      label: "TESS-SPOC light curve in half-hour bins, eclipses removed"
  data_inputs: "Gaia DR4 nss_two_body_orbit and nss_masses; TESS-SPOC sectors 43, 44, 45, 71 and 1751"
---
## Findings
Outside the eclipse, the TESS light curve rises and falls near each eclipse and is much flatter elsewhere. This is the shape a tide makes when closest approach is near the eclipse. A simple model (Kumar and others 1995) gives an eccentricity of about 0.43 (0.42 to 0.45 for all sectors, 0.38 to 0.45 for single sectors) and an argument of periastron of 50 to 70 deg.

For your first question: at these values the stars move about 1.5 times faster during eclipse than in a circular orbit of the same size, and the other conjunction passes about 2.3 times farther off centre, so a secondary eclipse can be missed. We did not fit the eclipse itself, so we cannot say how much a grazing geometry adds.

For your second: Gaia DR4 has an astrometric orbit, with no velocity amplitude, at 0.4 sigma from your period. DR4 lists no spectroscopic orbit, so velocities are still wanted. The orbit also puts one conjunction 0.3 +/- 1.1 d from your eclipse time, a weak test.

If the companion adds no light, its orbit implies about 1.0 solar masses (0.9 for a lighter primary) and a primary velocity amplitude K1 near 46 km/s. A luminous companion would raise K1.

The star is also on the list of unvetted eclipsing-binary candidates of Kostov and others (2025, VizieR J/ApJS/279/50, table2).

Limits: these values depend on the model, which includes only the static tide, with inclination fixed at 85 deg. A plain rise-and-fall curve locked to the orbit fits about as well. The firmer result is that a change of about 0.7% is confined to a few days around the eclipse. Structure of a few hundred ppm remains. We noticed the signal while looking at the data, not by a rule set in advance.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
