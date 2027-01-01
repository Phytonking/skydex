---
parent: ax-j1754-177-hz-pulsar
id: own-code-finds-the-same-pulsar
title: "AX J1754.2-2754: independent code finds the same 177 Hz pulsar and 36-minute orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Our own code finds the same spin and orbit in the public file: Z2 is 319, against 45 at most at 16 other frequencies. Each half of the data finds the orbit by itself. It is still a single observation."
reproduce:
  command: cd findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/chart.csv
      label: The numbers in the chart
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/run.sh
      label: "Runs every test"
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/ev.py
      label: "Photon times at the centre of the solar system"
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/coh.py
      label: "Blind search for spin and orbit"
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/coh_axj.txt
      label: "Its output"
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/coh_igr.txt
      label: "Its output for the other pulsar"
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/tests.py
      label: "Fine fit, energy, columns, clock, steadiness"
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/tests_axj.txt
      label: "Its output"
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/halves.py
      label: "Blind search in each half"
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/halves.txt
      label: "Its output"
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/stack.py
      label: "Search without an orbit, companion mass"
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/stack.txt
      label: "Its output"
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/p_axj.csv
      label: "Plot: measured delay"
    - path: findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/m_axj.csv
      label: "Plot: orbit"
  data_inputs: "XMM-Newton observation 0651450101, EPIC-pn fast timing mode (HEASARC), JPL Horizons"
evidence:
  - label: "Spin"
    value: "176.8702258 +- 0.0000007 Hz"
  - label: "Orbit"
    value: "2147.9 +- 1.3 s, 3.92 +- 0.07 light-ms"
  - label: "Blind search"
    value: "Z2 278 (319 after a fine fit); 45 at most at 16 other frequencies"
  - label: "First half predicts second half"
    value: "Z2 160, noise 2"
  - label: "Second half predicts first half"
    value: "Z2 146, noise 2"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/ax-j1754-177-hz-pulsar/code/own-code-finds-the-same-pulsar/chart.csv", "x": "x", "y": ["s1"], "line": ["s2"]}
    mode: "scatter"
    x_label: "Place in the 36-minute orbit (0 = node)"
    y_label: "Delay of the pulse (milliseconds)"
    series:
      - label: "Measured"
        style: points
        points:
          [[0.0312, 0.532], [0.0938, 2.334], [0.1562, 3.159], [0.2188, 4.223], [0.2812, 3.655], [0.3438, 3.48], [0.4062, 2.142], [0.4688, 0.779],
           [0.5312, -0.557], [0.5938, -2.484], [0.6562, -3.317], [0.7188, -3.909], [0.7812, -3.533], [0.8438, -3.088], [0.9062, -2.126], [0.9688, -0.966]]
      - label: "Circular orbit"
        style: line
        points:
          [[0, 0], [0.062, 1.499], [0.083, 1.959], [0.104, 2.385], [0.125, 2.77], [0.146, 3.108], [0.167, 3.393], [0.188, 3.62],
           [0.208, 3.784], [0.229, 3.884], [0.25, 3.918], [0.271, 3.884], [0.292, 3.784], [0.312, 3.62], [0.333, 3.393], [0.354, 3.108],
           [0.375, 2.77], [0.396, 2.385], [0.417, 1.959], [0.438, 1.499], [0.562, -1.499], [0.583, -1.959], [0.604, -2.385], [0.625, -2.77],
           [0.646, -3.108], [0.667, -3.393], [0.688, -3.62], [0.708, -3.784], [0.729, -3.884], [0.75, -3.918], [0.771, -3.884], [0.792, -3.784],
           [0.812, -3.62], [0.833, -3.393], [0.854, -3.108], [0.875, -2.77], [0.896, -2.385], [0.917, -1.959], [0.938, -1.499], [1, 0]]
---

## Findings

**The pulsar is real in these data. We wrote our own code for every step, from the photon times to the orbit search, and we get the same spin and the same 36-minute orbit. The signal is seven times stronger than anything the same search finds at 16 other frequencies.**

| | Our result | The entry |
|---|---|---|
| Spin | 176.8702258 ± 0.0000007 Hz | 176.8702259 ± 0.0000008 |
| Orbit | 2147.9 ± 1.3 s | 2147.5 ± 1.3 |
| Orbit size | 3.92 ± 0.07 light-ms | 3.92 ± 0.07 |
| Passage through the node (MJD, TDB) | 55637.50942 ± 0.00015 | 55637.50947 ± 0.00015 |
| Pulse, 0.5–5 keV | 10.4% of all photons | 10.9% |
| Companion, for a neutron star of 1.4 Suns | at least 0.0059 Suns (6.2 Jupiters) | at least 0.0059 Suns |

### How we searched

The entry first adds the power of short pieces and then connects the phases. We connect the whole 42,245 seconds from the start. Our search tries 757 orbit sizes and phases, 1,076 orbital periods from 15 minutes to 3 hours, and all frequencies within 4 mHz. We fixed the energy range (0.5–5 keV) and the detector columns before the first run.

| Search, all with the same settings | Strongest Z2 |
|---|---|
| At 176.870 Hz | **277.5**, and 319.3 after a fine fit |
| At the spin of another new pulsar, 200.844 Hz | 37.3 |
| At 15 random frequencies from 60 to 1,200 Hz | 44.7 at most, 40.1 typical |

### Each half finds the orbit by itself

| Searched without help | Period found | Z2 there | Z2 in the other half, nothing fitted (noise: 2) |
|---|---|---|---|
| First half | 2145 s | 153 | 160 |
| Second half | 2150 s | 170 | 146 |

## Controls

- **Right place.** The pulse is in the detector columns where the star falls. More than 11 columns away, 27,975 photons give Z2 = 3.5, which is noise.
- **Wrong orbits.** With the same spin and 300 made-up orbits, Z2 reaches 27.7 at most.
- **Motion of the Earth.** The pulse fades to 36 if the motion of the Earth and the telescope is left in. A fault in the camera would not need this correction.
- **Camera rhythm.** The camera is read out 167.7 times a second. The pulsar is not at a multiple of it, and the same search of a second star observed in the same mode finds nothing at this frequency (Z2 = 39.5, as in noise).
- **Energy.** The pulse is there from 1 to 5 keV (7% to 12%). Above 5 keV we see none. This agrees with the entry.
- **Single-pixel and two-pixel events** both show it (Z2 of 266 and 55).
- **Without an orbit**, this place is still the strongest of all from 60 to 1,200 Hz in our version, but only just: 5.4 sigma, next to 5.0.

## Tests that did not settle anything

- **A second observation.** XMM-Newton has another short observation from the same day (0651450201, 5 ks). Its fast camera was in an imaging mode, with pictures far too slow for this spin. So it cannot test the pulsar.
- RXTE pointed about a third of a degree away from this star in 2006, while looking at another star. We estimate that the pulse would be too weak to see there. We did not analyse those data.
- **Second rhythm.** At twice the spin we find Z2 = 10.1 (the entry has 11.6). This happens by chance in less than 1 of 100 cases, so the pulse may not be a perfect sine wave. It needs more data.
- **Steadiness.** The phase in 16 pieces of time gives a chi-square of 20.4 for 11. That is slightly high (chance of about 4%). The entry has 16.2.

## Limits

- This is the same public file as in the entry. Our test rules out a mistake in the analysis. It cannot rule out something odd in this one observation.
- We also took the telescope's path from JPL Horizons, as the entry did. The path of the Earth and the clock corrections come from another source (astropy).
- We did not check the claim that no pulsar of this kind has a shorter orbit. We also did not repeat the INTEGRAL test of the 2017 burst.
- Our first version of the test with two halves had a mistake in the time origin and failed for the second half. We found and fixed it before the results above.

## Next steps

- The star has been quiet since 2017. When it becomes bright again, one fast observation of a few hours with NICER or XMM-Newton should show the pulse.
- The infrared star at this place was used to estimate an orbit of some hours. It should now be checked for a 35.8-minute rhythm.
