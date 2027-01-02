---
id: roman-bulge-j175038-301638-microlensing
name: "Roman J175038.35-301638.4: microlensing candidate toward the Galactic bulge"
short_description: "A star toward the Milky Way's bulge brightened equally in every color, perhaps lensed by an unseen mass"
claim: "Roman J175038.35-301638.4, a star toward the Galactic bulge with no earlier report in the searches listed below, brightened by 0.87 mag between 2026-09-30 and 2026-10-19 in F213. Its last measured level is about 2.7 times its 2010–2018 VIRAC2 brightness. Between 2026-10-07 and 2026-10-20 it brightened equally in F062, F184 and F213 (slope 0.002 ± 0.061 mag/dex from 0.62 to 2.13 micron). Conditional on the adopted error model, a point lens fits with an Einstein time > 10 d (2σ, no upper limit). It is a microlensing candidate: the peak was not observed, and a symmetric bump of constant color fits equally well."
claim_type: new discovery
kind: microlensing-event
uat: ["Gravitational microlensing", "Galactic bulge", "Transient sources"]
moving: false

discoverer: "bingbangboom-lab (@bingbangboom-lab)"
github: [bingbangboom-lab]
discovered_date: "2027-01-02"

viewer: data-plot

images:
  cutout: "findings/assets/roman-bulge-j175038-301638-microlensing/roman-bulge-j175038-301638-microlensing.webp"
  cutout_label: "Roman WFI F213, 2026-10-19, one exposure"
  crosshair: true
  fov_arcsec: 6.0

coords:
  ra_deg: 267.659780
  dec_deg: -30.277320
  epoch_mjd: 61332.93

identifiers:
  - "Roman J175038.35-301638.4"
  - "VIRAC2 13657061001926"

summary_rows:
  - label: "Brightening, 2026-10-07 to 10-20"
    value: "0.58 mag in F062, F184 and F213"
    dim: "0.583 ± 0.028, 0.580 ± 0.018 and 0.585 ± 0.017"
  - label: "Einstein time"
    value: "> 10 d (2σ)"
    dim: "12 d if no other light is blended in; no upper limit otherwise (conditional on error model)"
  - label: "Peak time"
    value: "MJD 61329.7 to 61331.3 (2σ)"
    dim: "about 2026-10-17, inferred for a point lens, in a data gap"
  - label: "Lens against other shapes"
    value: "symmetric bump: Δχ² = 1.9"
    dim: "exponential rise: Δχ² = 38 (34.1 collapsed Oct 12; 3.1 direct bands only)"

viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-bulge-j175038-301638-microlensing/chart_data.csv", "x": "mjd", "y": ["fitted", "reference"], "line": ["lens_short", "lens_long", "exponential"], "err": "error"}
    mode: "scatter"
    x_label: "Date (MJD)"
    y_label: "Brightness (2010–2018 level = 1; ±0.23 shared scale uncertainty)"
    series:
      - label: "Fitted observations (direct & by color)"
        style: points
        points:
          [[61312.86, 1.187, 0.039], [61313.11, 1.25, 0.037], [61313.16, 1.196, 0.027], [61325.04, 2.077, 0.066], [61325.16, 2.101, 0.064], [61325.26, 2.117, 0.053], [61332.93, 2.662, 0.043], [61333, 2.657, 0.07],
           [61333.01, 2.651, 0.044]]
      - label: "Reference state (10-07/08, defines scale)"
        style: points
        points:
          [[61320.95, 1.553]]
      - label: "Lens, Einstein time 12 d"
        style: line
        points:
          [[61305, 1.052], [61306.5, 1.062], [61308, 1.074], [61309.5, 1.089], [61310.5, 1.101], [61311.5, 1.115], [61312.5, 1.132], [61313.5, 1.151],
           [61314.5, 1.174], [61315.5, 1.2], [61316.5, 1.232], [61317.5, 1.27], [61318, 1.291], [61318.5, 1.315], [61319, 1.34], [61319.5, 1.368],
           [61320, 1.399], [61320.5, 1.433], [61321, 1.471], [61321.5, 1.512], [61322, 1.557], [61322.5, 1.607], [61323, 1.662], [61323.5, 1.722],
           [61324, 1.789], [61324.5, 1.862], [61325, 1.941], [61325.5, 2.028], [61326, 2.121], [61326.5, 2.22], [61327, 2.323], [61328, 2.533],
           [61328.2, 2.573], [61328.4, 2.611], [61328.6, 2.648], [61328.9, 2.7], [61329.1, 2.73], [61329.3, 2.758], [61329.5, 2.781], [61329.7, 2.801],
           [61329.9, 2.817], [61330.1, 2.827], [61330.2, 2.831], [61330.4, 2.834], [61330.6, 2.833], [61330.8, 2.826], [61331, 2.815], [61331.2, 2.8],
           [61331.4, 2.78], [61331.6, 2.755], [61331.8, 2.728], [61332, 2.697], [61332.2, 2.663], [61332.5, 2.608], [61333, 2.508], [61334, 2.298],
           [61334.5, 2.196], [61335, 2.098], [61335.5, 2.007], [61336, 1.922], [61336.5, 1.844], [61337, 1.773], [61337.5, 1.708], [61338, 1.649],
           [61338.5, 1.595], [61339, 1.546], [61339.5, 1.502], [61340, 1.462], [61340.5, 1.425], [61341, 1.392], [61341.5, 1.361], [61342, 1.334],
           [61342.5, 1.309], [61343, 1.286], [61344, 1.246], [61345, 1.212], [61346, 1.183], [61347, 1.159], [61348, 1.139], [61349, 1.121],
           [61350.5, 1.1], [61351.5, 1.088], [61353, 1.073], [61354.5, 1.061], [61356, 1.052], [61358, 1.041], [61360, 1.034]]
      - label: "Lens, Einstein time 100 d"
        style: line
        points:
          [[61305, 1.245], [61307, 1.272], [61308.5, 1.296], [61310, 1.322], [61311.5, 1.353], [61313, 1.39], [61314, 1.418], [61315, 1.45],
           [61316, 1.486], [61317, 1.527], [61318, 1.575], [61319, 1.631], [61319.5, 1.663], [61320, 1.698], [61320.5, 1.736], [61321, 1.778],
           [61321.5, 1.824], [61322, 1.875], [61322.5, 1.933], [61323, 1.997], [61323.5, 2.07], [61324, 2.152], [61324.5, 2.246], [61325, 2.354],
           [61325.5, 2.479], [61326, 2.623], [61326.5, 2.792], [61327, 2.987], [61327.5, 3.212], [61328, 3.464], [61328.6, 3.786], [61328.8, 3.89],
           [61329, 3.989], [61329.2, 4.079], [61329.3, 4.119], [61329.4, 4.155], [61329.5, 4.187], [61329.6, 4.215], [61329.7, 4.237], [61329.8, 4.255],
           [61329.9, 4.266], [61330, 4.272], [61330.1, 4.272], [61330.2, 4.266], [61330.3, 4.254], [61330.4, 4.237], [61330.5, 4.215], [61330.6, 4.187],
           [61330.7, 4.155], [61330.8, 4.119], [61330.9, 4.078], [61331.1, 3.989], [61331.3, 3.89], [61331.5, 3.785], [61332.1, 3.464], [61332.4, 3.309],
           [61332.5, 3.26], [61333, 3.029], [61333.5, 2.828], [61334, 2.655], [61334.5, 2.506], [61335, 2.377], [61335.5, 2.266], [61336, 2.17],
           [61336.5, 2.085], [61337, 2.011], [61337.5, 1.945], [61338, 1.886], [61338.5, 1.834], [61339, 1.786], [61339.5, 1.744], [61340, 1.705],
           [61340.5, 1.669], [61341.5, 1.607], [61342.5, 1.555], [61343.5, 1.51], [61344.5, 1.471], [61346, 1.421], [61347.5, 1.379], [61349, 1.345],
           [61350.5, 1.315], [61352, 1.289], [61353.5, 1.266], [61355.5, 1.241], [61357.5, 1.218], [61360, 1.195]]
      - label: "Exponential rise"
        style: line
        points:
          [[61305, 1.364], [61306, 1.391], [61307.5, 1.435], [61308.5, 1.467], [61310, 1.52], [61311.5, 1.579], [61312.5, 1.623], [61313.5, 1.669],
           [61314.5, 1.719], [61315.5, 1.772], [61316.5, 1.829], [61317.5, 1.891], [61318.5, 1.957], [61319.5, 2.028], [61320.5, 2.105], [61321.5, 2.187],
           [61322.5, 2.275], [61323.5, 2.37], [61324.5, 2.472], [61325.5, 2.581], [61326, 2.639], [61326.5, 2.698], [61327.5, 2.825], [61328.4, 2.946],
           [61329.2, 3.061], [61329.9, 3.167], [61330.7, 3.295], [61331.5, 3.43], [61332.2, 3.555], [61333, 3.706], [61333.5, 3.805], [61334, 3.907],
           [61334.5, 4.013], [61335, 4.123]]
reproduce:
  command: "python3 -I findings/code/roman-bulge-j175038-301638-microlensing/analyze.py --verify"
  files:
    - path: findings/code/roman-bulge-j175038-301638-microlensing/chart_data.csv
      label: The numbers in the chart
    - path: findings/code/roman-bulge-j175038-301638-microlensing/analyze.py
      label: "All measurements and fits; with --verify, checks them, the chart, embedded plot arrays and this page"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/measurements.json
      label: "All results, including the lens profiles, collapsed-epoch checks and the other apertures"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/roman_l2_photometry.csv
      label: "Photometry and quality flags of 27 Level-2 frames"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/roman_l3_photometry.csv
      label: "Photometry of 12 Level-3 coadds in eight filters"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/comparison_stars.csv
      label: "Comparison stars, chosen in each filter"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/locus_stars.csv
      label: "Neighboring stars in all eight filters, used to place the single-date bands (row 0 is the target)"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/centroids.csv
      label: "Positions of the same stars in each coadd"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/virac2_lc.csv
      label: "All 259 VIRAC2 measurements of the star, 2010 to 2018"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/virac2_controls.csv
      label: "60 VIRAC2 stars of similar brightness, before and after 2017"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/virac2_roman_xcal.csv
      label: "VIRAC2 stars within 90 arcsec with their Roman magnitudes (row 1 is the target)"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/virac2_bright_cmd.csv
      label: "VIRAC2 colors used to locate the red clump"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/f146_night.csv
      label: "Ten F146 visits within 5 hours on 2026-09-29/30"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/cutouts_grid.csv
      label: "Image pixels behind the pictures"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/make_figures.py
      label: "Draws the pictures"
    - path: findings/code/roman-bulge-j175038-301638-microlensing/prior_art_audit.json
      label: "Searches for earlier reports, with queries, failures and coverage"
  repo: null
  data_inputs: "The attached tables were measured from public Roman WFI commissioning data of Program 1054 at MAST/STScI (calibrated Level-2 images, Level-3 coadds, Level-4 catalogues) and from VIRAC2 at the ESO archive. The scripts start from these tables, not from the archives."

credit:
  observed_by: "NASA/STScI Nancy Grace Roman Space Telescope commissioning team (Program 1054); ESO VVV and VVVX surveys (VIRAC2)"
  measured_by: "bingbangboom-lab (@bingbangboom-lab)"
  found_by: "bingbangboom-lab (@bingbangboom-lab)"

data:
  survey: "Nancy Grace Roman Space Telescope WFI"
  release: "MAST/STScI public commissioning archive"
  usage_rules: "Public, non-embargoed NASA/STScI archive data; public ESO VVVX VIRAC2 catalogue."

known_check:
  date: "2027-01-02"
  sources:
    - "Skydex, including the tables attached to earlier Roman bulge searches"
    - "OGLE-IV EWS 2024 to 2026 and KMTNet 2023 to 2026 (15 arcsec)"
    - "SIMBAD (Harvard mirror, 30 arcsec) and AAVSO VSX (36 arcsec)"
    - "Gaia DR4 (5 arcsec), VVV_CAT_V2 (10 arcsec) and VVV_VAR_V2"
    - "arXiv, OpenAlex and Zenodo"
  result: "No earlier report of this brightening. Nearby entries are other stars: the nearest Gaia DR4 source is 3.0 arcsec away, the nearest SIMBAD, VSX and VVV variables 7 to 9 arcsec. The star is a VIRAC2 source and is probably also in the public catalogue of the same Roman images (arXiv:2612.19240), which we did not search. The Transient Name Server could not be checked, because its search also failed to find a known supernova. The MOA page was not available."

reported_to: "not yet"
---

## Plain-language summary
A faint star toward the crowded center of the Milky Way grew brighter over three weeks in late 2026, by the same factor in visible and infrared light. That is what happens when the gravity of something unseen passes in front and magnifies a star, but the telescope missed the moment of greatest brightness, so this is a candidate.

## Introduction
Gravitational microlensing brightens a star without changing its color. [Earlier searches](https://skydex.org/roman-j175114-290014-bulge-brightening-candidates) of the same Roman images found similar stars; this one is not on their lists.

## Methods
We measured 27 Level-2 images and 12 coadds against up to 30 comparison stars chosen in each filter (2.5-pixel aperture; 2 and 4 pixels as checks). F213, F184 and F062 have two or three dates, so their changes are direct. The other five filters have one date each. We placed them using the colors of about 230 to 285 neighboring stars, which assumes that the color did not change, and propagated the full 5×5 empirical residual covariance across all five single-date bands (215 common stars, cross-date correlations up to 0.57).

VIRAC2 gives the level in 2010–2018. For the light-curve fits we use only the direct F213-to-Ks tie (stars within 90 arcsec, star-to-star scatter 0.16 mag) so locus-derived offsets are not reused inside χ²; the five-band mean across Z, Y, J, H and Ks agrees to 0.0003 mag (0.48 mag). That 0.16 mag scatter (±0.23 in baseline flux-ratio units, shared by all plotted observations) limits how well the old level is known. In the interactive plot, all nine fitted observations carry their individual relative uncertainties, the 2026-10-07/08 reference state is marked once as the shared scale anchor, and all three model curves show their actual fitted flux ratios relative to 2010–2018 without post-fit renormalization.

## Results

| Date (2026) | Filters | Change since 10-07/08 (mag, positive is brighter) |
|---|---|---|
| 09-29/30 | F213, direct | −0.28 ± 0.02 |
| 09-29/30 | F087, F146, by color | −0.24 ± 0.03, −0.29 ± 0.04 |
| 10-12 | F106, F129, F158, by color | 0.32 ± 0.04, 0.33 ± 0.04, 0.34 ± 0.03 |
| 10-19/20 | F062, F184, F213, direct | 0.583 ± 0.028, 0.580 ± 0.018, 0.585 ± 0.017 |

On 10-07/08 the star was already 0.48 ± 0.16 mag above its 2010–2018 level (flux ratio 1.55 ± 0.23, shared across all epochs).

![Roman F213 images of 2026-09-30, 10-08 and 10-19 at the same brightness scale, and the last minus the first. Each panel is 3 arcsec wide.](findings/assets/roman-bulge-j175038-301638-microlensing/roman-bulge-j175038-301638-microlensing-dates.webp)

**Color.** Evaluated at monochromatic effective wavelengths (0.620, 1.842, 2.125 micron), clearing dust under the Cardelli, Clayton & Mathis (R_V = 3.1) law would change F062 about seven times more than F213 and is excluded (Δχ² = 1384). Heating at fixed radius is excluded across cool-to-intermediate stellar temperatures (initial T₀ ≤ 12,000 K, Δχ² = 97), though an unphysically hot Rayleigh-Jeans photosphere (T₀ up to 50,000 K, T₁ up to 100,000 K) reduces this to Δχ² = 5.6. If the radius may change too, a 5,000 K star could have drifted by no more than −100 to +104 K (2σ).

**Shape.** All χ² values and 2σ intervals below are conditional on the adopted star-to-star scatter and full 5×5 locus covariance model. The rise was fastest around 10-07 to 10-12 and had slowed by 10-19. A point lens fits well (χ² = 2.6 for 10 values without blending, 2.3 with it) and puts the peak at MJD 61329.7 to 61331.3 (2σ), before the last images (MJD 61333.01). Blending leaves the Einstein time open upward (> 10 d at 2σ; 12 d if unblended). An exponential rise is disfavored (Δχ² = 38; its fitted curve sits visibly above the 10-07/08 level in the plot). A symmetric Gaussian bump is not excluded (χ² = 4.2, Δχ² = 1.9).

**Image.** The star stays within 8.5 mas of one position across all 12 coadds (largest departure 8.4 mas) and is as sharp as its neighbors. Between 10-07/08 and 10-19/20 its center moves about 7 mas to the south-west in F184 and F213, roughly twice the scatter of its neighbors on each axis. Blended light or the new place on the detector could cause that.

**Star.** In VIRAC2 it lies 3.2 mag below the red clump, with the clump's color excess E(J−Ks) = 0.67. At 8 kpc it would be a subgiant; the distance is assumed.

## Discussion
The slowing rests on 10-12, when no directly compared filter was used. An exponential through the other dates predicts a rise of 0.18 mag by then; star colors give 0.33 ± 0.03 and VIRAC2, a separate but less precise route, 0.34 ± 0.08. Collapsing the three 10-12 bands into one combined epoch gives Δχ² = 34.1 against an exponential and 12.4 against a peak after MJD 61333.01; adding an illustrative 0.03 mag shared systematic to 10-12 reduces those to 16.9 and 6.6. With the directly measured bands alone, an exponential is only 3.1 worse in χ² and a later peak is allowed. With all bands under the baseline error model, a peak after the last image costs Δχ² = 14.6.

The old level is not perfectly flat. Across the 217 clean Ks measurements (periods 5 to 1500 d), the highest Lomb-Scargle peak is at 9.4 d with an empirical false-alarm probability of 2%; shuffled-data injections across 5.5 to 1000 d recover 97% (194 of 200 trials) of sinusoids with semi-amplitude 0.10 mag above the 1% false-alarm threshold. However, the star was 0.18 mag fainter in 2017–2018 than before 2016; of similar stars, 1 of 60 faded as much.

Eight of the 27 Level-2 frames have a flagged pixel in the aperture, none of them in F062 or F184 (excluding all eight changes the F213 rise by 0.0005 mag). The star was outside every detector on 2026-09-15/16. There is no spectrum. Roman or deep ground-based images in 2027 would measure the undisturbed brightness, which limits the blend and the Einstein time; a repeat would argue against lensing.
