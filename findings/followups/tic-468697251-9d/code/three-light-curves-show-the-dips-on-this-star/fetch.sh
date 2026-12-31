#!/bin/bash
# TESS cutouts (13x13 pixels, all 11 sectors), QLP and TESS-SPOC light curves (MAST), Gaia DR4 neighbours
mkdir -p d; bash get.sh p 19.515099 76.694459 13; T=0000000468697251; g(){ curl -sL -m 90 "https://mast.stsci.edu/api/v0.1/Download/file?uri=$1" -o d/$2; }; export -f g
{ for s in 0018 0019 0025 0052 0058 0059 0073 0078 0079 0085 0086; do for v in 01 02; do echo mast:HLSP/qlp/s$s/0000/0004/6869/7251/hlsp_qlp_tess_ffi_s$s-${T}_tess_v${v}_llc.fits q${v}_$s.fits; done; echo mast:HLSP/tess-spoc/s$s/target/0000/0004/6869/7251/hlsp_tess-spoc_tess_phot_$T-s${s}_tess_v1_lc.fits s_$s.fits; done; } | xargs -P 6 -L 1 bash -c 'g $0 $1'
find d -maxdepth 1 -name "*.fits" -size -20k -delete   # versions that do not exist
python3 -I tap.py d/g4.csv "SELECT source_id, ra, dec, phot_g_mean_mag, phot_rp_mean_mag, parallax FROM gaiadr4.gaia_source WHERE phot_g_mean_mag<18.5 AND 1=CONTAINS(POINT(ra,dec),CIRCLE(19.515099,76.694459,0.035))"
