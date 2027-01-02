---
id: toi-503-b-orbit-tilt
name: "TOI-503 b"
short_description: "A brown dwarf that circles its star the way the star spins, with no tilt we can see (+1° ± 4°), from public Keck spectra"
claim: "TOI-503 b (TIC 186812530) is a known brown dwarf of about 54 Jupiters that crosses a hot, fast-spinning star every 3.677 days. In 46 public Keck/KPF spectra of 10 February 2025, its shadow in the star's average line moves from the side that comes towards us to the side that moves away. So the orbit goes the way the star spins. The projected tilt between orbit and stellar equator is +0.8° ± 3.8°. A second AI model that had not seen this result got +1.0° ± 2.4° with its own program. None of 30,000 sets with shuffled times gave such a clear path. Most of the error comes from the unknown speed of the gas at the edge of the star, because the brown dwarf only clips the edge: 1 km/s changes the tilt by about 2.5°. One night only. We found no earlier measurement of this tilt. The observing team (OATMEAL survey) probably works on it. Not reviewed by an astronomer."
claim_type: follow-up
kind: "Spin-orbit tilt of a transiting brown dwarf"
uat:
  - Brown dwarfs
  - Exoplanet dynamics
  - Stellar rotation
  - High resolution spectroscopy
  - Transits
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 124.320364640291
  dec_deg: 12.6013217034272
identifiers:
  - "TOI-503"
  - "TIC 186812530"
  - "Gaia DR3 650254479499119232"
summary_rows:
  - label: tilt of the orbit
    value: "+0.8° ± 3.8°"
    dim: "as seen from Earth"
  - label: blind repeat
    value: "+1.0° ± 2.4°"
    dim: "second AI model, own program"
  - label: direction
    value: "with the star's spin"
  - label: spectra
    value: "46"
    dim: "Keck/KPF, 10 February 2025"
  - label: weight of the brown dwarf
    value: "53.7 ± 1.2 Jupiters"
    dim: "Šubjak et al. 2020"
reproduce:
  command: "cd toi503 && python3 recheck.py"
  files:
    - path: findings/code/toi-503-b-orbit-tilt/toi503-shadow.csv
      label: The numbers in the chart
    - path: findings/code/toi-503-b-orbit-tilt/recheck.py
      label: Short check of direction and tilt
    - path: findings/code/toi-503-b-orbit-tilt/output.txt
      label: Its output
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/5c0ee715874e06731524cd9df8c609c3636466b2"
  data_inputs: "Keck/KPF level-1 spectra from the Keck Observatory Archive, program C327; TESS light curves of seven sectors"
credit:
  observed_by: "Keck Observatory, KPF, program C327 (Steven Giacalone, OATMEAL survey); NASA TESS"
  measured_by: "Mrigank with AI models: GPT-6.3 Astra (first measurement), Gemini 4 Neon (blind repeat), Claude Opus 5.6 (short check and text)"
  found_by: "Brown dwarf: Šubjak et al. 2020. Tilt: Mrigank, with AI assistance"
data:
  survey: "Keck/KPF, TESS"
  release: "Keck Observatory Archive, public after 18 months; TESS at MAST"
  usage_rules: "Public data. Cite KOA, the observing program and TESS."
known_check:
  date: "2027-01-02"
  sources:
    - "arXiv, including the three OATMEAL papers and the catalogs of 2605.28719 and 2611.33506"
    - "TEPCat"
    - "GitHub, Skydex, Sciscape"
  result: "No earlier measurement of this tilt found. TEPCat lists none. The OATMEAL papers we found (arXiv:2407.21235, 2506.18971, 2510.00105) treat other stars."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-503-b-orbit-tilt/toi503-shadow.csv", "x": "hours", "y": ["shadow"], "line": ["no_tilt", "backwards"]}
    mode: "scatter"
    x_label: "Hours from the middle of the crossing"
    y_label: "Speed on the star (km/s)"
    series:
      - label: "Shadow of the brown dwarf"
        style: points
        points:
          [[-0.714, -10], [-0.423, -7], [-0.133, -2.5], [0.156, 1.5], [0.448, 5.2], [0.737, 23]]
      - label: "Orbit with no tilt"
        style: line
        points:
          [[-0.9, -11.54], [0.9, 11.54]]
      - label: "Orbit against the spin"
        style: line
        points:
          [[-0.9, 11.54], [0.9, -11.54]]
---

## Plain-language summary
A brown dwarf is heavier than a planet and lighter than a star. TOI-503 b circles a hot, fast-spinning star every 3.7 days. We used public Keck spectra of one crossing to see whether its orbit is lined up with the star's spin. It is, within a few degrees, and it moves in the same direction.

## Introduction
If brown dwarfs are thrown close to their stars, their orbits should often be tilted. A 2025 paper counted eleven with a measured tilt, and nine are consistent with none (arXiv:2510.00105). TOI-503 b adds one more, around a star of 7,650 K.

## Methods
One side of a spinning star comes towards us and the other moves away. A body that crosses it blocks light of one side first, then of the other. We averaged about 1,600 lines in each spectrum, took away the star's normal line, and followed the small shadow that is left. The time of the crossing comes from seven sectors of TESS data.

## Results

| Measurement | Tilt (degrees) |
|---|---|
| First program | +0.8 ± 3.8 |
| Second program, blind | +1.0 ± 2.4 |
| Short check | +2, error not worked out |
| Blue-green, yellow-green, red light (second program) | +0.8 ± 1.2, +1.8 ± 1.2, −2.5 ± 3.4 |

The chart shows the speed of the shadow in six groups of spectra. The first and last group are at the very edge, where the signal is weak (errors of 7 and 13 km/s; about 1 km/s for the others).

## Discussion
**What could be wrong.** This is one night. The brown dwarf only clips the edge of the star, so the tilt depends on the speed of the gas there, which we cannot measure; that is most of the error. This is the tilt as seen from Earth. The full tilt in space is unknown. No astronomer has reviewed this, and AI models working on the same data are not independent confirmation.
