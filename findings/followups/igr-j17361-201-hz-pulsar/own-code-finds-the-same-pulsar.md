---
parent: igr-j17361-201-hz-pulsar
id: own-code-finds-the-same-pulsar
title: "IGR J17361-4441: independent code finds the same 201 Hz pulsar and 46-minute orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "Our own code finds the same spin and orbit in the public file: Z2 is 170, against 42 at most at 16 other frequencies. Each half of the data finds the orbit by itself. It is still a single observation."
reproduce:
  command: cd findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/chart.csv
      label: The numbers in the chart
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/run.sh
      label: "Runs every test"
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/ev.py
      label: "Photon times at the centre of the solar system"
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/coh.py
      label: "Blind search for spin and orbit"
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/coh_igr.txt
      label: "Its output"
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/coh_axj.txt
      label: "Its output for the other pulsar"
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/tests.py
      label: "Fine fit, energy, columns, clock, steadiness"
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/tests_igr.txt
      label: "Its output"
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/halves.py
      label: "Blind search in each half"
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/halves.txt
      label: "Its output"
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/stack.py
      label: "Search without an orbit, companion mass"
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/stack.txt
      label: "Its output"
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/p_igr.csv
      label: "Plot: measured delay"
    - path: findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/m_igr.csv
      label: "Plot: orbit"
  data_inputs: "XMM-Newton observation 0679380301, EPIC-pn fast timing mode (HEASARC), JPL Horizons"
evidence:
  - label: "Spin"
    value: "200.8439625 +- 0.0000010 Hz"
  - label: "Orbit"
    value: "2753.5 +- 2.1 s, 4.90 +- 0.08 light-ms"
  - label: "Blind search"
    value: "Z2 154 (170 after a fine fit); 42 at most at 16 other frequencies"
  - label: "First half predicts second half"
    value: "Z2 68, noise 2"
  - label: "Second half predicts first half"
    value: "Z2 21, noise 2"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/igr-j17361-201-hz-pulsar/code/own-code-finds-the-same-pulsar/chart.csv", "x": "x", "y": ["s1"], "line": ["s2"]}
    mode: "scatter"
    x_label: "Place in the 46-minute orbit (0 = node)"
    y_label: "Delay of the pulse (milliseconds)"
    series:
      - label: "Measured"
        style: points
        points:
          [[0.0312, 0.461], [0.0938, 2.594], [0.1562, 4.19], [0.2188, 4.365], [0.2812, 4.561], [0.3438, 4.321], [0.4062, 2.763], [0.4688, 0.798],
           [0.5312, -0.55], [0.5938, -2.721], [0.6562, -4.207], [0.7188, -5.064], [0.7812, -4.811], [0.8438, -4.164], [0.9062, -2.844], [0.9688, -0.892]]
      - label: "Circular orbit"
        style: line
        points:
          [[0, 0], [0.062, 1.874], [0.083, 2.449], [0.104, 2.982], [0.125, 3.463], [0.146, 3.886], [0.167, 4.242], [0.188, 4.525],
           [0.208, 4.731], [0.229, 4.856], [0.25, 4.898], [0.271, 4.856], [0.292, 4.731], [0.312, 4.525], [0.333, 4.242], [0.354, 3.886],
           [0.375, 3.463], [0.396, 2.982], [0.417, 2.449], [0.438, 1.874], [0.562, -1.874], [0.583, -2.449], [0.604, -2.982], [0.625, -3.463],
           [0.646, -3.886], [0.667, -4.242], [0.688, -4.525], [0.708, -4.731], [0.729, -4.856], [0.75, -4.898], [0.771, -4.856], [0.792, -4.731],
           [0.812, -4.525], [0.833, -4.242], [0.854, -3.886], [0.875, -3.463], [0.896, -2.982], [0.917, -2.449], [0.938, -1.874], [1, 0]]
---

## Findings

**The pulsar is real in these data. We wrote our own code for every step, from the photon times to the orbit search, and we get the same spin and the same 46-minute orbit. The signal is four times stronger than anything the same search finds at 16 other frequencies.**

| | Our result | The entry |
|---|---|---|
| Spin | 200.8439625 ± 0.0000010 Hz | 200.8439621 ± 0.0000011 |
| Orbit | 2753.5 ± 2.1 s | 2753.0 ± 2.0 |
| Orbit size | 4.90 ± 0.08 light-ms | 4.92 ± 0.09 |
| Passage through the node (MJD, TDB) | 55827.41686 ± 0.00016 | 55827.41688 ± 0.00014 |
| Pulse, 0.5–2.5 keV | 5.1% of all photons | 5.1% |
| Companion, for a neutron star of 1.4 Suns | at least 6.5 Jupiters | at least 6.6 |

### How we searched

The entry first adds the power of short pieces and then connects the phases. We connect the whole 41,238 seconds from the start. Our search tries 757 orbit sizes and phases, 1,051 orbital periods from 15 minutes to 3 hours, and all frequencies within 4 mHz. We fixed the energy range (0.5–5 keV) and the detector columns before the first run.

| Search, all with the same settings | Strongest Z2 |
|---|---|
| At 200.844 Hz | **153.9**, and 169.9 after a fine fit |
| At the spin of another new pulsar, 176.870 Hz | 39.5 |
| At 15 random frequencies from 60 to 1,200 Hz | 42.1 at most, 40.1 typical |

With the entry's narrower energy range, Z2 rises to 212 (the entry has 205).

### New: each half finds the orbit by itself

The entry reports that its search of the second half of the data lands on a wrong orbit. Ours does not. This makes the case stronger.

| Searched without help | Period found | Z2 there | Z2 in the other half, nothing fitted (noise: 2) |
|---|---|---|---|
| First half | 2756 s | 140 | 68 |
| Second half | 2766 s | 89 | 21 |

## Controls

- **Right place.** The pulse is in the detector columns where the star falls. Seven to 11 columns away, Z2 is 1.3. Farther out it is 6.2, where noise gives 2. That is a little high, but it happens by chance in about 1 of 20 cases.
- **Wrong orbits.** With the same spin and 300 made-up orbits, Z2 reaches 21.5 at most.
- **Motion of the Earth.** The pulse fades to 25 if the motion of the Earth and the telescope is left in. A fault in the camera would not need this correction.
- **Camera rhythm.** The camera is read out 167.7 times a second. We see peaks at 2 and 3 times this rate. The pulsar is not at a multiple of it.
- **Energy.** The pulse is there from 0.3 to 2.5 keV and is strongest at 1.0–1.5 keV (6.9%). Above 2.5 keV we see none. This agrees with the entry.
- **Single-pixel and two-pixel events** both show it (Z2 of 177 and 40).

## Tests that did not settle anything

- **A second observation.** The entry does not mention that RXTE also observed this star, on 17 August 2011. Bozzo et al. (2011) searched those data and found no steady signal. This does not count against the pulsar. RXTE saw only photons above 2 keV, for 1.6 ks, pointed half a degree off, with a bright star nearby. We did not analyse those data again.
- **Without an orbit**, the place does not stand out in our version: 5.2 sigma, next to a noise peak of 5.0 (the entry has 7.7 with a narrower energy range). The orbit is needed to see this pulsar clearly.
- **Steadiness.** The phase in 16 pieces of time gives a chi-square of 21.5 for 11. That is slightly high (chance of about 3%). The entry has 15.1.

## Limits

- This is the same public file as in the entry. Our test rules out a mistake in the analysis. It cannot rule out something odd in this one observation.
- We also took the telescope's path from JPL Horizons, as the entry did. The path of the Earth and the clock corrections come from another source (astropy).
- We did not test again whether another star in the cluster falls on the same detector columns. The entry limits such stars to 2% of the light.
- Our first version of the test with two halves had a mistake in the time origin and failed for the second half. We found and fixed it before the results above.

## Next steps

- A radio search of NGC 6388 at 4.979 ms, with this orbit, is the best test that does not need a new outburst.
- If the star flares up again, NICER or XMM-Newton in fast mode should see the pulse within a few hours.
