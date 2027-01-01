#!/bin/bash
# TESS light curves (MAST), Gaia DR4 positions of HD 39979 and the Gaia row of its neighbour (ESA)
PY=${PY:-python3}; mkdir -p d/lc
$PY getlc.py
curl -sL -m 100 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 4756594371000244992" --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d FORMAT=csv -d RETRIEVAL_TYPE=EPOCH_ASTROMETRY -o d/EPOCH_ASTROMETRY
$PY tap.py d/nb.csv "SELECT source_id,ra,dec,phot_g_mean_mag FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',87.879276,-63.531234,0.003)) ORDER BY phot_g_mean_mag"
