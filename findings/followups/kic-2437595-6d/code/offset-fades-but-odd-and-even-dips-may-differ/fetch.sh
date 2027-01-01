#!/bin/bash
# Six long Hubble ACS exposures of 13 July 2005 (programme 10471, public mirror of MAST), Gaia stars, and the light curve of the Skydex entry
mkdir -p d/s3
for e in ln lp m0 m2 m6 m8; do curl -s -o d/s3/$e.fits https://stpubdata.s3.amazonaws.com/hst/public/j9ag/j9ag01${e}q/j9ag01${e}q_flc.fits & done; wait
for i in 1 2 3 4; do curl -sL -o d/light_curve_$i.csv https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/kic-2437595-6d/light_curve_$i.csv; done
${PY:-python3} tap.py d/gaia.csv "SELECT source_id,ra,dec,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,pmra,pmdec,parallax FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',290.2366,37.7684,0.07)) AND phot_g_mean_mag<21"
${PY:-python3} tap.py d/like.csv "SELECT source_id,phot_g_mean_mag,ruwe,ipd_frac_multi_peak,ipd_gof_harmonic_amplitude,astrometric_excess_noise FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',290.2366,37.7684,0.25)) AND phot_g_mean_mag BETWEEN 17.6 AND 18.0"
mkdir -p d/k; ${PY:-python3} cut.py      # Kepler strips, 3.4 GB passes through, 23 x 23 pixels are kept
for c in 24.1 10.1 02.1 16.1; do until file d/prf$c.fits | grep -q FITS; do curl -s -m 60 -o d/prf$c.fits https://archive.stsci.edu/missions/kepler/fpc/prf/kplr${c}_2011265_prf.fits; sleep 12; done; done
