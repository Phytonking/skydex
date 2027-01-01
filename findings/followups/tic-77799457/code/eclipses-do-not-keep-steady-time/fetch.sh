#!/bin/bash
# TESS cutouts of the star and of 24 nearby eclipsing stars, Gaia DR4 light, the ASAS-SN table of the entry, and the dwarf table of Pecaut & Mamajek
I=5884015108670210944; mkdir -p d entry/77799457; bash get.sh c 237.507635 -56.566157 13
curl -sG -m 110 https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=EPOCH_PHOTOMETRY --data-urlencode "ID=Gaia DR4 $I" -o d/EPOCH_PHOTOMETRY_$I.csv
for f in ground events; do curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-77799457/$f.csv -o entry/77799457/$f.csv; done
python3 -I tap.py d/eb.csv "SELECT e.source_id,e.frequency,e.reference_time,e.global_ranking,g.ra,g.dec,g.phot_g_mean_mag FROM gaiadr3.vari_eclipsing_binary AS e JOIN gaiadr3.gaia_source AS g ON g.source_id=e.source_id WHERE g.phot_g_mean_mag<13.3 AND e.global_ranking>0.6 AND e.frequency BETWEEN 0.15 AND 2.2 AND 1=CONTAINS(POINT('ICRS',g.ra,g.dec),CIRCLE('ICRS',237.507635,-56.566157,3))"
bash getc.sh; curl -s https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt -o d/eem.txt
