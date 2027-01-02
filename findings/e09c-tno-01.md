---
id: e09c-tno-01
name: "E09C-TNO-01 · Seven-night trans-Neptunian candidate"
short_description: "A faint moving dot in images taken to study dark galaxies"
claim: "A slow-moving candidate in VST/OmegaCAM images follows a common track over 8.02 days. The seven dates support a distance near 55 au in short-arc fits, with no secure identification or second apparition."
claim_type: candidate
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
moving: true
discoverer: "Linxi (@wenyaolinxi)"
discovered_date: "2027-01-02"
viewer: solar-orbit
coords:
  ra_deg: 201.273508825
  dec_deg: -17.216738861
  epoch_mjd: 60793.0290832489
identifiers:
  - E09C-TNO-01
images:
  cutout: findings/assets/e09c-tno-01/seven-dates.webp
  cutout_label: "VST/OmegaCAM · 74 test frames · g + r · 2025 Apr 26 – May 4"
  crosshair: false
  fov_arcsec: 12.1
  cutouts:
    - src: findings/assets/e09c-tno-01/seven-dates.webp
      label: "VST · Apr 26 – May 4 · g + r · 74 frames"
    - src: findings/assets/e09c-tno-01/g.webp
      label: "VST · Apr 26–28 · g · 48 frames"
    - src: findings/assets/e09c-tno-01/r.webp
      label: "VST · May 1–4 · r · 26 frames"
    - src: findings/assets/e09c-tno-01/apr28.webp
      label: "VST · Apr 28 alone · g · 10 frames"
summary_rows:
  - {label: "Arc", value: "8.02 days", dim: "7 UTC dates"}
  - {label: "Test images", value: "74 usable", dim: "88 checked"}
  - {label: "Brightness", value: "r ≈ 24.57", dim: "g ≈ 25.16"}
  - {label: "3D view", value: "One possible orbit", dim: "radial speed fixed to zero"}
viewer_data:
  el: {a: 48.539004103, e: 0.12499470395, i: 16.44468973, node: 359.63036122, peri: 27.64742668, M0: 180.0, n: 0.0029145249783, epoch: 2460798.05718352}
  obs_jd: [2460791.750086482, 2460792.634256506, 2460793.529083249, 2460796.570513471, 2460797.676325995, 2460798.798496326, 2460799.716837011]
reproduce:
  command: "python3 findings/code/e09c-tno-01/verify.py"
  files:
    - {path: findings/code/e09c-tno-01/notes.txt, label: "Archive query, methods, assumptions and credits"}
    - {path: findings/code/e09c-tno-01/positions.csv, label: "Seven diagnostic positions and nearest SkyBoT returns"}
    - {path: findings/code/e09c-tno-01/exposures.csv, label: "120 archive IDs, dates, pixel maps, selections and weights"}
    - {path: findings/code/e09c-tno-01/background.csv, label: "Offset control scores for April 28 and all seven dates"}
    - {path: findings/code/e09c-tno-01/examples.csv, label: "Two illustrative short-arc fits"}
    - {path: findings/code/e09c-tno-01/verify.py, label: "Recompute ranks, photometry and orbital residuals"}
    - {path: findings/code/e09c-tno-01/stacks.py, label: "Rebuild the four direct stacks from the public ESO exposures"}
  data_inputs: "ESO Science Archive, dbo.raw, 114.27TZ.001, field J132328-172821, 2025-04-26 to 2025-05-04 UTC"
credit:
  observed_by: "INAF VST/OmegaCAM at ESO Paranal, 114.27TZ.001 (INAF / Buttitta, Revealing the Invisible Side of Dark Galaxies)"
  measured_by: "Linxi (@wenyaolinxi) with AI-assisted image analysis, Gaia DR3 registration and Pan-STARRS1 DR2 field calibration"
  found_by: "Linxi (@wenyaolinxi), assisted by Neon (氖猫, Gemini) for the search and Astra (Codex) for the fixed-track test, orbit checks and write-up"
data:
  survey: "INAF VST/OmegaCAM, Paranal (X11)"
  release: "Public raw science exposures, ESO Science Archive Facility, 114.27TZ.001. All 120 released by 2026-05-04."
  usage_rules: "Based on data collected with the INAF VST telescope at the ESO Paranal Observatory. Based on observations collected at the European Southern Observatory under ESO programme 114.27TZ.001. Original data © ESO, CC BY 4.0. Images are derived stacks. https://www.eso.org/cms/eso-data-access-policy.html"
known_check:
  date: "2027-01-02"
  sources: ["IMCCE SkyBoT (X11, seven epochs)", "JPL SBDB nominal asteroid orbits", "SkyDeX ledger and GitHub PRs"]
  result: "Nearest nominal return in seven 10-arcmin SkyBoT cones was 128.63 arcsec away. No match to the 10,003 usable nominal SBDB asteroid orbits with a > 20 au and e < 1. Incomplete for uncertain and unpublished orbits and unlinked detections. No claim of novelty."
reported_to: "not yet"
---

## Plain-language summary

A tiny spot moves across a field photographed to study dark galaxies. A path fitted without the April 28 images predicts where the spot appears that night, but eight days of motion leave its long-term orbit uncertain.

## Introduction

We found E09C-TNO-01 in public [VST/OmegaCAM images](https://archive.eso.org/) of field J132328-172821 taken on seven nights from 2025 April 26 to May 4. The working name is local, and the position above is the April 28 stack centre.

## Methods

We fitted a path to 31 exposures and held it fixed when testing 88 other exposures. Twelve predictions fell outside the usable detector area and two lacked adequate pixel or reference coverage. The viewer shows direct stacks at the predicted positions, north up and east left. Its panels overlap.

For the numerical test we subtracted same-filter reference maps from other dates, clipped standardized fluxes at ±6, then averaged within dates and equally across dates. We repeated this at fixed offsets 4–22 arcseconds from the path. The initial search over multiple tracks and shared reference images make these local checks unsuitable for assigning a discovery probability.

## Results

Of 74 usable test measurements, 73 gave positive difference flux. On April 28 all ten were positive and 42 of 16,384 offsets scored at least as high as the prediction. Across seven dates none of 12,644 offsets with sufficient coverage did so. Individual positive values can be weak.

The combined 105 usable exposures give approximate magnitudes g = 25.16 and r = 24.57. Leaving out one date at a time gives jackknife errors of 0.06 and 0.08 mag respectively, excluding calibration and variability. We fitted seven stack centres with a solar two-body model, DE440 observer geometry and light time.

| Fixed heliocentric radial rate | Distance from Sun | Perihelion | Angular RMS |
|---|---:|---:|---:|
| 0 au/yr (3D example) | 54.61 au | 42.47 au | 0.1175″ |
| +0.50 au/yr | 55.05 au | 27.73 au | 0.1154″ |

## Discussion

The two solutions fit nearly equally well. The displayed orbit fixes the radial speed at zero, forcing an apsis. Neither a detached orbit nor a new identity is established. [SkyBoT](https://ssp.imcce.fr/webservices/skybot/) and [JPL SBDB](https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html) yielded no convincing nominal match. Large ephemeris uncertainties and unlinked observations remain possible. We found no secure link in earlier seasons. Recovery on multiple nights in a second apparition would test the identification and constrain the radial motion.
