---
parent: vlti-gravity-gaia-dr4-calibrator-audit
id: supplementary-dr4-solutions
title: "57 more calibrator sources with a DR4 orbit or acceleration, in the supplementary tables"
kind: follow-up
author: "Tim Swanson (@collectrix)"
date: '2027-01-02'
summary: "Gaia DR4's supplementary tables give an orbit or acceleration of at least 5 sigma for 57 calibrator sources that the entry does not flag, 49 of them brighter than G = 5.7. The light ratios are unknown."
reproduce:
  command: "cd findings/followups/vlti-gravity-gaia-dr4-calibrator-audit/code/supplementary-dr4-solutions && python3 check.py"
  files:
    - path: findings/followups/vlti-gravity-gaia-dr4-calibrator-audit/code/supplementary-dr4-solutions/check.py
      label: "Counts and ranked list, standard library only"
    - path: findings/followups/vlti-gravity-gaia-dr4-calibrator-audit/code/supplementary-dr4-solutions/solution_rows.csv
      label: "Gaia DR4 solution rows for the entry's sources"
    - path: findings/followups/vlti-gravity-gaia-dr4-calibrator-audit/code/supplementary-dr4-solutions/census.csv
      label: "The entry's sources and which it flags"
    - path: findings/followups/vlti-gravity-gaia-dr4-calibrator-audit/code/supplementary-dr4-solutions/followup_rows.csv
      label: "Names and catalogue matches"
  data_inputs: "Gaia DR4 non-single-star tables; the entry's census and flag lists"
evidence:
  - label: Added sources
    value: "57 with an orbit or acceleration of at least 5 sigma"
  - label: By table (supplementary)
    value: "orbits 21, multiple orbits 6 (3 also in the 21), accelerations 33"
---

## Findings
- The entry reads the main DR4 non-single-star tables. DR4 also has supplementary tables, which hold "additional or improved solutions" after a data-filtering problem "affecting in particular bright stars" ([Gaia catalogue validation, section 10](https://arxiv.org/abs/2612.02792)). They are not counted in `non_single_star`.
- Of the entry's 1,443 unflagged sources (70 Vir left out), 57 have such a solution at 5 sigma or more. With no cut on orbit significance, as in the entry, the number is 68. 49 of the 57 are brighter than G = 5.7.
- 19 of the 21 two-body sources have an `Orbital` or `AstroSpectroSB1` solution; 2 have only alternative or poorly constrained ones.
- `rvs_two_body_orbit` adds no source (the 7 that agree with a final astrometric orbit are among the 21). `nss_non_linear_spectro` gives velocity trends for 11 more, not counted here.

Selected large cases:

| Star | G | photocentre axis (mas) | period (d) | linked science files |
|---|---:|---:|---:|---:|
| HD 10537 | 5.0 | 50 | 3399 | 0 |
| HD 116713 | 4.9 | 20 | 2347 | 0 |
| HD 24706 | 5.6 | 18 | 3119 | 0 |
| HD 81799 | 4.4 | 17 | 1692 | 0 |
| HD 109960 | 5.5 | 11 | 1805 | 6 |
| HD 138918 | 4.1 | 7.3 | 463 | 7 |
| HD 147084 | 4.1 | 5.0 | 1865 | 64 |

- HD 10537 (pi Scl): the Hipparcos-Gaia proper-motion anomaly ([Kervelle et al. 2022](https://arxiv.org/abs/2109.10912)) supports a companion, but the size is uncertain (50 or 41 mas, depending on the Gaia pipeline) and would need about 2 solar masses if the companion is dark.
- Accelerations on much-used calibrators: HD 170296 (2.1 mas/yr^2, the largest; 60 files) and HD 106983 (1.1 mas/yr^2; 116 files). File counts are the entry's.
- Of the 57, 13 have a WDS entry, 1 is in SB9, 3 are BadCal by the entry's column, none matched a host in the NASA Exoplanet Archive. 47 carry the entry's RUWE/IPD mark, which its table leaves out.

## Limits
- A published solution is not proof of a visible companion, and the light ratio is mostly unknown. This says nothing about whether any calibration is affected.
- A few solutions look doubtful (periods near 1 day or 1 year); the false-positive rate is unknown.
- The epoch data were not refitted.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
