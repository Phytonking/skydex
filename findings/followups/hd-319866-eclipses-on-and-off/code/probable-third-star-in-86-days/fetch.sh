#!/bin/bash
# TESS cutouts (MAST); Gaia DR4 brightness and positions of HD 319866 and of 60 stars nearby; list of control binaries (ESA)
PY=${PY:-python3};mkdir -p d/tc d/nsvs;ID=5975971350526917376;RA=262.523623;DE=-33.915902
for s in 12 39 66 91 92 93;do (curl -sL -m 200 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$RA&dec=$DE&x=11&y=11&sector=$s" -o d/tc/$s.zip;$PY -m zipfile -e d/tc/$s.zip d/tc/$s) & done
gd(){ curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $ID" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/nsvs/$2; }
gd EPOCH_ASTROMETRY EPOCH_ASTROMETRY_X.csv &
$PY tap.py ctrl.csv "SELECT TOP 60 v.source_id,g.ra,g.dec,1/v.frequency AS period,g.phot_g_mean_mag AS g,DISTANCE(g.ra,g.dec,262.5236,-33.9159) AS sep FROM gaiadr4.vari_eclipsing_binary AS v JOIN gaiadr4.gaia_source AS g ON g.source_id=v.source_id WHERE 1=CONTAINS(POINT(g.ra,g.dec),CIRCLE(262.5236,-33.9159,2.5)) AND g.phot_g_mean_mag<12.8 AND v.frequency>0.3 ORDER BY g.phot_g_mean_mag"
$PY tap.py actl.csv "SELECT TOP 61 source_id,ra,dec,phot_g_mean_mag,bp_rp,ruwe,DISTANCE(POINT(ra,dec),POINT($RA,$DE)) AS dist FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE($RA,$DE,1.0)) AND phot_g_mean_mag BETWEEN 11.1 AND 12.2 AND ruwe<1.15 ORDER BY dist"
$PY nbget.py
wait
