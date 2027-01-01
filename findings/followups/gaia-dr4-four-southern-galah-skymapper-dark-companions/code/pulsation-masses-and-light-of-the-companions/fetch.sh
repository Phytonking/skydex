#!/bin/bash
# TESS light curves (MAST), Gaia DR4 passes, speeds and catalogue rows (ESA), dwarf table. controls.csv lists the 16 control giants.
export PY=${PY:-python3}; mkdir -p d/lc ea
A="4677064873898524800 5478052665165275776 5286476512216959232 6362128458495488512 5468674518174169984"; B="6328149636482597888 4373465352415301632 5870569352746779008"
g(){ curl -sL -m 100 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $1" -d RETRIEVAL_TYPE=$2 -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -o $3; }
for I in $A $B; do g $I EPOCH_ASTROMETRY ea/$I.csv & g $I EPOCH_PARAMETERS_RVS_SINGLE rv_$I.csv & done; wait
$PY tap.py g4all.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($(echo $A $B | tr ' ' ','))"; cp g4all.csv g4.csv; cp g4all.csv d/src.csv
W=$(tail -n +2 controls.csv | cut -d, -f3,4 | sed "s/.*/1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',&,0.0012))/" | paste -sd'|' | sed 's/|/ OR /g')
$PY tap.py d/gctl.csv "SELECT source_id,ra,dec,parallax,parallax_error,phot_g_mean_mag,bp_rp,teff,logg,mh,ruwe FROM gaiadr4.gaia_source WHERE phot_g_mean_mag<11.5 AND ($W)"
(tail -n +2 controls.csv | cut -d, -f1; printf '38843858\n150247346\n167525114\n401623248\n193159062\n') > d/tics.txt
$PY tic.py; $PY qlp.py $(cat d/tics.txt); bash zsample.sh
curl -s -o d/dw.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
