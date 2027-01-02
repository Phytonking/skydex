#!/bin/bash
# ZTF light curves (IRSA), TESS cutouts (MAST), Gaia DR4 single passes and listed orbit (ESA) of TIC 26692196
export PY=${PY:-python3};ID=1891963094236655104;mkdir -p d/tic d/z
bash get.sh tic 331.975040 26.423690 56 83
curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+331.975040+26.423690+0.0006&BANDNAME=g,r,i&FORMAT=CSV&BAD_CATFLAGS_MASK=32768" -o d/z/z.csv
curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $ID" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=EPOCH_ASTROMETRY -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/tic/EPOCH_ASTROMETRY_X.csv
$PY tap.py orbit.csv "SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id=$ID"
