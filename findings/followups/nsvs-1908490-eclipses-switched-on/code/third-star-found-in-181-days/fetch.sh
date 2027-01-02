#!/bin/bash
# TESS cutouts (MAST); Gaia DR4 brightness, positions and spectra of NSVS 1908490; list of control binaries (ESA)
PY=${PY:-python3};mkdir -p d/tc d/nsvs/rvs;ID=459181417551676672;RA=34.439296;DE=58.994531
for s in 18 58 85;do (curl -sL -m 200 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$RA&dec=$DE&x=11&y=11&sector=$s" -o d/tc/$s.zip;$PY -m zipfile -e d/tc/$s.zip d/tc/$s) & done
gd(){ curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $ID" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/nsvs/$2; }
gd EPOCH_PHOTOMETRY phot.csv & gd EPOCH_ASTROMETRY EPOCH_ASTROMETRY_X.csv & gd EPOCH_PARAMETERS_RVS_SINGLE single.csv & (gd EPOCH_SPECTRUM_RVS rvs.zip;$PY -m zipfile -e d/nsvs/rvs.zip d/nsvs/rvs) &
$PY tap.py ctrl.csv "SELECT TOP 12 e.source_id,g.ra,g.dec,g.phot_g_mean_mag,e.frequency,DISTANCE(POINT(g.ra,g.dec),POINT($RA,$DE)) AS dist,n.t_periastron,n.period FROM gaiadr4.vari_eclipsing_binary AS e JOIN gaiadr4.gaia_source AS g ON g.source_id=e.source_id JOIN gaiadr4.nss_two_body_orbit AS n ON n.source_id=e.source_id WHERE 1=CONTAINS(POINT(g.ra,g.dec),CIRCLE($RA,$DE,3)) AND g.phot_g_mean_mag<12.8 AND n.solution_type='EclipsingBinary' AND n.period BETWEEN 0.5 AND 3 ORDER BY dist"
wait
