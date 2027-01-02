# NGC 6822: 4 new variable-star candidates (VST)

Derived tables and figures for the Skydex entry `ngc6822-vst-new-variables-scheve`. Source data: public ESO VST/OmegaCAM frames, programs 110.25A9.001, 112.266U.001, 113.26YU.001, 114.27U1.001.

Files
- `catalog.csv` - the 4 'new discovery (candidate)' stars (the 5 variables that are not claimed are described in the entry text only): id, position (deg, ICRS), magnitude(s), colour, class label (candidate), amplitude, period or alias set, grade, confirmation, Gaia DR4/DR3 gate columns, SIMBAD/NED 3 arcsec matches, verdict, claim scope.
- `lightcurves.csv` - per-epoch photometry (id, band, epoch_set, mjd, mag, err).
- `gaia_gate.csv` - Gaia DR4 `vari_classifier_result` + `vari_summary` and DR3 `vari_*` results for every star. Where there is no Gaia source the row says "no Gaia source within 1.5 arcsec".
- `figures/<id>.png`, `overview.png`, `lc_stats.csv` - produced by `analyze.py` from the two tables above.
- `revision_tests.csv` - the pre-registered i-band coherence test (chi2 vs constant, intrinsic scatter, von Neumann ratio with a permutation null) for e3-13876 (fails) and e7-7222 (sanity check, passes), r and i.
- `apply_i_erratum.py`, `pre_erratum/` - erratum 2027-01-02 (see below): `pre_erratum/` holds `catalog.csv` and `lightcurves.csv` exactly as first published; `apply_i_erratum.py` reads them and writes the corrected `catalog.csv` and `lightcurves.csv`.
- `receipts.json` - sha256 and size of every file, the repo commit of `check_finding.py` used, and the dates of the known-object checks.

Run: `python -I -X utf8 apply_i_erratum.py` (rebuilds `catalog.csv` and `lightcurves.csv` from `pre_erratum/`), then `python -I -X utf8 analyze.py OUTDIR` (numpy and matplotlib only; reads `catalog.csv` and `lightcurves.csv` next to the script).

Not included: the photometry itself. Forced PSF photometry, the search, the null/injection tests and the confirmation tests were run on local copies of public archive images with a longer pipeline; `analyze.py` re-plots and summarises the published tables only. Class labels and periods are candidates; see the entry text for aliasing and purity caveats.

Erratum (2027-01-02). The i magnitudes and r-i colours first published with this entry were 0.60 mag too bright and 0.60 mag too red: the Gaia G-to-i conversion used to set the i zero point had the wrong sign on its constant term (+0.29676; Gaia DR2, Evans et al. 2018, and Gaia EDR3/DR3, Riello et al. 2021, have a negative constant). Constant Gaia stars in the six detectors give an offset of -0.60 +/- 0.03 mag with no colour trend, so i(true) = i + 0.60 and (r-i)(true) = (r-i) - 0.60. The r band, detections, periods, amplitudes and the four class labels do not change. The photometry pipeline that holds the wrong sign is not in this repository and was not re-run; the correction is a fixed +0.60 mag on the i points, applied by `apply_i_erratum.py` to the tables in `pre_erratum/`, after which `analyze.py` regenerated `lc_stats.csv`, `figures/` and `overview.png`. `revision_tests.csv` and `gaia_gate.csv` contain no i magnitudes and are unchanged (the i tests use relative magnitudes). Details and the list of affected catalogue labels are in the entry text.
