#!/bin/bash
# Kepler pixels and light curves of KIC 7124026 (MAST), Gaia DR4 stars within 50 arcsec (ESA)
PY=${PY:-python3}; mkdir -p d; B=https://archive.stsci.edu/missions/kepler
curl -s $B/target_pixel_files/0071/007124026/ | grep -o 'kplr[^"<>]*targ.fits.gz' | sort -u | xargs -P 4 -I{} sh -c "[ -s d/{} ] || curl -s -m 100 -o d/{} $B/target_pixel_files/0071/007124026/{}"
curl -s $B/lightcurves/0071/007124026/ | grep -o 'kplr[^"<>]*llc.fits' | sort -u | xargs -P 4 -I{} sh -c "[ -s d/{} ] || curl -s -m 100 -o d/{} $B/lightcurves/0071/007124026/{}"
$PY tap.py d/near.csv "SELECT source_id,ra,dec,phot_g_mean_mag,bp_rp,phot_rp_mean_mag,parallax,parallax_error,pmra,pmdec,ruwe,radial_velocity,radial_velocity_error,rv_nb_transits,teff,logg,mh,vbroad,ipd_frac_multi_peak,ipd_gof_harmonic_amplitude,tentative_parallax_bias FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',293.67361,42.666458,0.0139))"
for c in 14.2 08.2 12.2 18.2; do curl -s -m 100 -o d/prf$c.fits https://archive.stsci.edu/missions/kepler/fpc/prf/kplr${c}_2011265_prf.fits; done   # official star images, one at a time
curl -sL -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 2077766540564259968" -d RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/EPOCH_PARAMETERS_RVS_SINGLE.csv
