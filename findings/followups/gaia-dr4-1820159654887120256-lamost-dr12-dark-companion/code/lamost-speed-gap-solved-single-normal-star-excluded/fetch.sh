#!/bin/bash
# Gaia DR4 data of the star and of the field (ESA), LAMOST DR12 spectra of the plate and of the entry's 12 giants, table of normal stars
I=1820159654887120256; mkdir -p d/lam ea entry; PY=${PY:-python3}
for T in EPOCH_ASTROMETRY EPOCH_PARAMETERS_RVS_SINGLE; do curl -sL -m 100 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $I" -d RETRIEVAL_TYPE=$T -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$T.csv; done
cp d/EPOCH_ASTROMETRY.csv ea/$I.csv; cp d/EPOCH_PARAMETERS_RVS_SINGLE.csv rv_$I.csv
$PY tap.py d/gaia_source.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=$I"
$PY tap.py d/field.csv "SELECT source_id,ra,dec,phot_g_mean_mag,bp_rp,radial_velocity,radial_velocity_error,rv_nb_transits,teff,logg,mh,parallax FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',300.3,16.51,1.0)) AND phot_g_mean_mag<16 AND radial_velocity IS NOT NULL"
curl -s -o d/dw.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
curl -sL -o entry/lamost_dr12_12twins_metrics.csv https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/lamost_dr12_12twins_metrics.csv
# B and V of the star (APASS DR9): B 14.101, V 12.548
curl -s "https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=II/336/apass9&-c=300.225205%2016.439673&-c.rs=4&-out=Vmag,e_Vmag,Bmag,e_Bmag" > d/apass.tsv
bash lam.sh
