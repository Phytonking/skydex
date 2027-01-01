#!/bin/bash
# DESI DR1 star table (Data Lab), DESI spectra (SPARCL), Gaia DR4 (ESA)
PY=${PY:-python3}; mkdir -p d/sp d/ea entry; B=https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/lithium-rich-halo-stars
for f in stars.csv sodium.csv; do curl -s -o entry/$f $B/$f; done
IDS=$(tail -n +2 entry/stars.csv | cut -d, -f1 | paste -sd,)
C="targetid,source_id,target_ra,target_dec,survey,program,healpix,vrad,vrad_err,teff,logg,feh,alphafe,vsini,sn_b,sn_r,rvs_warn,rr_spectype,zcat_primary,glat"
$PY dl.py d/li.csv "SELECT $C FROM desi_dr1.mws WHERE source_id IN ($IDS)"
$PY dl.py d/pool.csv "SELECT $C FROM desi_dr1.mws WHERE teff BETWEEN 5000 AND 6900 AND feh<-0.9 AND feh>-3.5 AND sn_b>25 AND rvs_warn=0 AND zcat_primary='t'"
$PY tap.py d/g1.csv "SELECT source_id,phot_g_mean_mag FROM gaiadr3.gaia_source WHERE source_id IN ($IDS)"
$PY tap.py d/g2.csv "SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ($IDS)"
$PY tap.py d/g3.csv "SELECT source_id,phot_g_mean_mag,radial_velocity,radial_velocity_error,rv_nb_transits,ruwe FROM gaiadr4.gaia_source WHERE source_id IN ($IDS)"
$PY pick.py; $PY spec.py pick.csv; $PY base.py; $PY acc.py; $PY epoch.py
