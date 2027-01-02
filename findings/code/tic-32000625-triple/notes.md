# TIC 32000625 • Discovery #23 • technical notes

Saurabh Prakash, Independent Researcher • GitHub @lightninGod100 • 2027-01-02 • v1.0

## Read this first

- **Provisional hierarchical triple, probably a 3+1 quadruple (`converged: false`).**
- **Convergence.** 31 of 36 stored quantities (29 of 34 non-constant, excluding fixed `node` and `e_in`; 15 of 19 sampled) pass cross-ensemble R-hat < 1.05. The five that fail are `M_B` 1.071 (the maximum), `a_out_AU` 1.070, `M_A` 1.067, `photo_amp` 1.066 and `M_C` 1.060: the masses and the sizes tied to them. Split-walker R-hat exceeds 1.05 for 0 of 36 in ensemble 0 (maximum 1.015, `M_A`) and for 0 of 36 in ensemble 1 (maximum 1.014, `photo_amp`). Both are classic Gelman-Rubin R-hat values without rank normalization, after dropping the first third of each run. Cross-ensemble: average the 48 walkers at each saved step, cut each of the two series in half and compare the 4 pieces. Split-walker: cut each of the 48 walkers of one ensemble in half and compare the 96 pieces. These are `cross_ensemble_rhat` and `split_walker_rhat` in diagnostics.json. Each ensemble passes its own test. The run as a whole does not.
- **Fourth star.** Gaia lists another star 0.33″ away with 28% of the target's flux (Gaia DR4 4642053159495176448), and Gaia DR4 `nss_multiplicity` explicitly links both sources in both directions. Its parallax and motion suggest it is bound, which would make this a 3+1 quadruple. The fit covers only the inner three stars. The companion enters as third light: `f4_G`, its share of the measured Gaia position, is free between 0 (fully resolved) and 0.22 (fully blended). Its pull, its light delay and its light in the velocity spectra are not modeled. The fitted light share of the third star (87% [83%, 91%] of the triple's G-band light) sits right at the soft limit near 86% set by the eclipse depths, so treat the light shares and masses with caution.
- **Mutual inclination.** The tilt between the two orbits is **not measured**. The fit returns its own starting assumption: 68% of draws lie between 35 and 145 deg, against 32 to 148 deg before any data. A median near 90 deg is therefore no evidence for a polar orbit.
- **Dynamics.** The third star's light-travel-time effect is clear. Its direct pull on the pair (about 9 s peak to peak in the best draw) is not detected.
- **Withheld velocities.** The 29 Gaia DR4 velocities were kept out of the fit. With its size fixed in advance and only a constant offset free, the best draw gives χ² = 45.0 for 29 visits, against 594.6 for a constant velocity and 2,530.7 for the opposite sign. Left free, the size comes out at 0.90 ± 0.04 of the prediction. The test was not blind: these velocities were looked at when the star was chosen.
- **Prior work.** The eclipsing binary was already known. The roughly 750-day timing signal was also public first: the GitHub project derek/transit-trials (search dated 2026-11-24) lists this star with sine periods of 758 and 767 days for the two eclipse types. Gaia DR4 publishes no orbit for it.
- **Outages.** SIMBAD's main CDS site was down, but its Harvard CfA mirror answered. VizieR was down at CDS and CfA, but its IDIA mirror answered. There we searched selected tables by name, not all of VizieR. The ASAS-SN website failed, so its variable-star list was read through VizieR. NASA ADS was not searched.
- **Zenodo-only files.** Optional MCMC resampling with `fit_triple.py` requires `starts.npy` and `proposal.npz`, and the saved full chain is `chain.npz`. All three are only in the Zenodo archive (excluded from Skydex).
- Use `rebound==4.4.10` and `emcee==3.1.6`. REBOUND 5 removed the integrator interface used here.

## Observations

**TESS.** We timed 2,158 eclipses, cut five outliers beyond 5σ and used 2,153, in 34 sectors (1–3, 6, 7, 9, 10, 13, 27–30, 33, 36, 37, 39, 61–67, 69, 87–90, 93–98), 25 with SPOC 120 s data and 9 with QLP. The 2,153 were averaged into 136 normal points, one per spacecraft orbit, sector and eclipse type. QLP clocks were checked against pixel data and agree within 5 s. Sector 12 is missing because the star fell off the lit part of the detector. BTJD is BJD (TDB) minus 2457000.

**Gaia astrometry.** 48 of 90 DR4 transits of source 4642053159495176576, those with at least three CCDs accepted by AGIS. Times have the barycentric correction and the TCB to TDB conversion.

**Gaia velocities.** All 29 valid DR4 RVS visits. fit_triple.py never reads them.

## The 0.33″ companion

Gaia DR4 4642053159495176448 lies 0.334″ away at position angle 105 deg, with G = 13.04 against 11.66. Its parallax is 3.412 ± 0.030 mas. Our fit, which never used that value, puts the triple at 3.417 ± 0.044 mas. Gaia's own single-star solution for the triple gives 2.815 ± 0.127 mas, thrown off by the orbit. The projected separation is about 98 AU. Gaia's `nss_multiplicity` table links the two sources. Chance alignment is unlikely, but no orbit has been seen, so we say "probable".

How the fit treats it:

- `f4_G` is its share of the measured Gaia position, with a flat prior from 0 to 0.2196. The photocenter orbit shrinks by 1 − `f4_G`. Result: 0.061 [0.017, 0.131].
- `AL_blend_mas` adds position error that grows as (200 mas / along-scan separation)⁴. Result: 0.72 [0.62, 0.83] mas. In all 48 transits the companion is at least 146 mas away along the scan.
- The eclipses follow this star's outer orbit, so the eclipsing pair belongs to the target and not to the companion.
- Not modeled: its gravity and light delay (decades or longer, mostly hidden in the proper motion and mean period), and its light in the spectra.

## Model

Three point masses in REBOUND WHFast at 6 steps per inner orbit with an 11th-order corrector. IAS15 agrees to 5 ms on all eclipses. Mid-eclipse is the minimum projected separation plus the light delay of the pair. The inner orbit starts circular. Justesen & Albrecht (2021) measured e cos ω = 0.0003 for it.

Position, proper motion, parallax, eclipse epoch, mean period and mean secondary offset are integrated out. Each sector may shift its eclipses together (`sector_min`) or in opposite directions (`split_min`), with half-normal priors of 0.5 min. These terms absorb starspots and clock errors.

Not modeled: tides, relativity, starspots and the light curve. Masses lean on broad priors: `M_A` 0.6 ± 0.3, `M_B`/`M_A` 0.85 ± 0.2 and `M_C` 0.9 ± 0.4.

**A mild tension.** The third star gives 87% [83%, 91%] of the triple's G light. The eclipse depths need the pair to give enough light to cap this near 86%, applied as a soft limit. The result sits right at that limit, so the light shares and the masses deserve caution.

**Mirror orbit.** Turning the outer orbit by 180 deg on the sky, with the light following the pair instead, gives the same timing. Ensemble 1 started with 29% of its first saved walkers there, and all had left by step 115. The best ln P seen there was 148.4, against 173.0. That orbit needs a third star that gives almost no light, which conflicts with the light prior. It predicts the same third-star velocities, so the velocity test does not separate the two orbits by itself.

## Solution

Two ensembles of 48 walkers ran 12,000 steps each, started on opposite sky nodes. Intervals are the 16th to 84th percentiles of 153,600 pooled, correlated rows. MAP is the best single draw of each ensemble.

|Quantity|MAP 0|MAP 1|Median 0|Median 1|Pooled median [16%, 84%]|Cross R-hat|Split R-hat (0, 1)|
|---|---:|---:|---:|---:|---:|---:|---:|
|P_out (d)|746.64|746.09|746.31|746.36|746.33 [744.68, 748.02]|1.028|1.012, 1.011|
|e_out|0.5077|0.5195|0.5122|0.5124|0.5123 [0.4847, 0.5398]|1.002|1.010, 1.008|
|i_out (deg)|89.58|89.14|88.50|88.48|88.49 [86.17, 90.82]|1.017|1.010, 1.009|
|M_A (solar)|0.756|0.862|0.929|0.918|0.924 [0.773, 1.103]|1.067|1.015, 1.013|
|M_B (solar)|0.649|0.641|0.752|0.743|0.748 [0.603, 0.920]|1.071|1.013, 1.013|
|M_C (solar)|0.980|1.069|1.106|1.102|1.104 [0.987, 1.235]|1.060|1.013, 1.013|
|a_out (AU)|2.152|2.206|2.266|2.260|2.263 [2.156, 2.378]|1.070|1.013, 1.013|
|Mutual inclination (deg), prior only|145.3|102.3|87.9|90.2|89.0 [34.9, 144.6]|1.013|1.004, 1.007|
|P_in (d)|0.7017665|0.7017671|0.7017668|0.7017668|0.7017668 [0.7017664, 0.7017671]|1.002|1.005, 1.005|
|Parallax (mas)|3.434|3.462|3.418|3.417|3.417 [3.373, 3.460]|1.001|1.005, 1.005|

ln P of the two MAP draws is 172.98 and 172.71.

**The mutual inclination repeats its prior.** 95% of draws lie between 13 and 167 deg (12 to 168 deg for the prior). 13% lie within 10 deg of polar (12% for the prior). The MAP values, 145 and 102 deg, are single draws from that flat range.

## The eclipse clock

`ln L` is the likelihood of times and sky after integrating the nuisance terms. `ln P` adds the log priors. Constants are omitted alike. RMS and formal χ² use formal errors only, after a weighted fit of epoch, period and secondary offset. The last column uses each row's own fitted noise terms.

|Model|ln L timing|ln L sky|ln L total|ln prior|ln P|Timing RMS (s)|Formal χ²|χ² with noise terms|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|Triple, MAP of ensemble 0|136.10|38.10|174.20|−1.22|172.98|17.7|2,563|130.7|
|Triple, MAP of ensemble 1|135.59|38.80|174.39|−1.69|172.71|17.9|2,591|138.4|
|Light travel time only, same orbit as MAP 0|135.43|38.10|173.53|−1.22|172.30|17.8|2,659|132.0|
|Linear clock, same sky orbit|−27.08|38.10|11.02|−13.30|−2.27|188.1|332,601|157.3|

- **Linear clock.** One period (P = 0.7017655 d) leaves 188 s RMS. The triple leaves 18 s. Δ ln P = 175.3, although the linear clock may shift whole sectors by 2.4 min.
- **Formal errors are too small for this spotted star.** The triple's formal χ² is 2,563 for 136 points. The fitted sector terms absorb the rest.
- **Light travel time is enough.** Fixed orbits without the third star's direct pull fit as well. Averaged over 600 draws (about 262 effective), the log evidence ratio of that simpler model against the full one is −0.05: no preference. This is why the tilt between the orbits stays open.

**The outer period in each data set alone.** Each scan had its own free amplitude, direction, eccentricity and phase:

|Data|Best period (d)|χ² there|Worst χ², 300–3,000 d|
|---|---:|---:|---:|
|136 eclipse times|756|124|15,067|
|48 Gaia positions|749|40|7,335|
|29 Gaia velocities (withheld)|749|33|516|

The grid step is about 1%. Noise terms of the first two come from MAP 0.

## The 29 withheld velocities

The third star gives most of the light, so Gaia's spectra should follow it. MAP 0 predicts a 36 km/s swing at these visits, and the observed range is 37 km/s. One constant offset is free in every row, because the system's own velocity is unknown. ln L is Gaussian with Gaia's errors, constants included.

|Prediction|χ²|Degrees of freedom|ln L|RMS (km/s)|Scale|
|---|---:|---:|---:|---:|---:|
|Constant velocity|594.6|28|−341.4|8.71|fixed|
|**Third star, MAP 0**|45.0|28|−66.5|2.07|fixed|
|Opposite sign|2,530.7|28|−1,309.4|17.71|fixed|
|Eclipsing pair instead|1,798.8|28|−943.5|14.97|fixed|
|Third star, free scale|37.5|27|−62.8|1.99|0.90 ± 0.04|
|Opposite sign, free scale|37.5|27|−62.8|1.99|−0.90 ± 0.04|
|Eclipsing pair, free scale|37.5|27|−62.8|1.99|−1.29 ± 0.05|
|Third star, MAP 1|45.9|28|−67.0|2.06|fixed|
|Third star, MAP 1, free scale|38.5|27|−63.3|2.02|0.90 ± 0.04|

- **With no free amplitude** the triple wins by Δ ln L = 275 over a constant and 1,243 over the opposite sign.
- **With a free scale** all three shapes fit equally, because the scale may turn negative. The sign is then the test: the third star needs 0.90, the other two need −0.90 and −1.29.
- **Over 128 draws** the fixed-size χ² is 56 [41, 88] and the free scale 0.85 [0.77, 0.94]. So the predicted swing tends to be too large by 10–15%. Steady light from the 0.33″ companion would shrink the observed swing in this way, and slightly high masses would too. We did not separate the two.
- **Not blind.** A quick look at all Gaia data, velocities included, helped pick this star. The fit itself never used them.

**Two archival velocities.** The draws, tied to Gaia's zero point, predict 10.1 [8.6, 11.8] km/s for RAVE on 2011-11-02, before Gaia was launched. RAVE measured 11.2 ± 1.8. For APOGEE on 2018-10-20 they predict 26.2 [25.7, 26.9], and APOGEE measured 24.35 ± 0.04. That is about 2 km/s lower, far beyond its formal error. Different zero points and the blended companion may explain it, and we did not test that.

## Forecasts for 2027–2029

forecast.csv lists all 1,562 primary eclipses and compares only the triple with the linear clock. `map_btjd` is one draw, the MAP of ensemble 0. `draws16` to `draws84` is the 68% spread of 128 draws, 64 per ensemble.

The MAP offset runs from −2.2 to +11.2 minutes. The 68% spread is at most 2.3 min wide. It leaves out spots and clock shifts (0.2 to 0.4 min per sector), sampling error and the fourth star, whose slow pull could add a drift.

## Prior work, checked 2027-01-02

- **Binary.** AAVSO VSX lists WISE J034357.1-712844, type EA, 0.7017535 d. The ASAS-SN variable catalog (VizieR II/366) lists it as EA. The TESS EB catalog (Prša et al. 2022, [ApJS 258, 16](https://doi.org/10.3847/1538-4365/ac324a)) gives 0.7017512 d. It is also in Justesen & Albrecht (2021, [ApJ 912, 123](https://doi.org/10.3847/1538-4357/abefcd)), Shi et al. (2022, [ApJS 259, 50](https://doi.org/10.3847/1538-4365/ac59b9)) and Fetherolf et al. (2023, [ApJS 268, 4](https://doi.org/10.3847/1538-4365/acdee5)). The eclipsing binary is not our discovery.
- **Outer signal.** The public repository [derek/transit-trials](https://github.com/derek/transit-trials/blob/HEAD/searches/TTS-0002/etv_ranked.csv) timed 280 southern eclipsing binaries in a search dated 2026-11-24. Its table has been at its present path since 2026-11-28. It ranks this star 10th, with best sine periods of 758.3 d (primary, 5.1 min) and 766.6 d (secondary, 5.3 min) in 25 sectors. We found no discussion of the star there. We found this table after our own fit. The timing signal is therefore not ours to claim as new.
- **Gaia.** DR3 and DR4 publish no orbit: none of the DR4 two-body, multiple-orbit, acceleration, spectroscopic-trend, resolved-pair or mass tables has a row for either source, and DR4's eclipsing-binary table has none. DR4's `nss_multiplicity` table links the target and the 0.33″ star. DR4 also publishes the large velocity scatter.
- **What we add.** One joint fit of eclipse times and Gaia positions, the velocity test, and the treatment of the 0.33″ star. We found no earlier joint fit and claim no priority.
- **SIMBAD** (CfA mirror) lists TYC 9155-22-1 as a plain star with 8 references: the TESS EB, Justesen and Shi papers, three RAVE releases, APOGEE DR17 and APOGEE Net (Sprague et al. 2022). We did not read all of them in full.
- **VizieR** (IDIA mirror): the Washington Double Star catalog has nothing within 60″. The triple-star list of Czavalinga et al. (2023), the multiply eclipsing list of Zasche et al. (2022) and the Gaia DR3 binary tables have no match.
- **VarAstro** has no entry for the star: its name search is empty, and none of its 206 stars in Hydrus lies at this position.
- **ExoFOP.** No TOI, no CTOI, no files, no listed companion, and none of the 33,579 observing notes names the star.
- **Skydex** revision e06a28e: none of 4,651 finding pages names the star, and none of the 3,663 with coordinates lies within 10′. Data files there were not all searched. **Zenodo**, **DataCite**, **arXiv**, **OpenAlex** and **Europe PMC** return nothing relevant for the TIC number, the Gaia IDs or the Tycho and 2MASS names.
- **Outages.** SIMBAD's main CDS site was down, but its Harvard CfA mirror answered. VizieR was down at CDS and CfA, but its IDIA mirror answered. There we searched selected tables by name, not all of VizieR. The ASAS-SN website failed, so its variable-star list was read through VizieR. NASA ADS was not searched. NASA ADS was not searched.

## Files and figures

clock.webp uses events.csv, curve.csv and forecast.csv. velocities.webp uses velocities.csv, velocity_curve.csv, literature_rv.csv and results.json. limits.webp uses period_scan.csv and posterior.json. The interactive chart uses chart.csv.

## Reproduction

Python 3.12 with `rebound==4.4.10`, `emcee==3.1.6`, numpy==2.0.2, scipy, pandas, astropy==6.1.7, Pillow, matplotlib and PyYAML. Run `python verify_32000625.py`. It works offline and takes one to two minutes. fit_triple.py is the code that ran, except that two environment-variable names and the spacing around one operator were changed.
