#!/bin/bash
# the entry's model and times, TESS cutouts, Gaia DR4 table and 54 spectra (ESA), dwarf table of Pecaut & Mamajek
I=6177592959535821184; U=https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/gaia-dr3-6177592959535821184-close-triple; mkdir -p entry d/sp
for f in eclipse_times.csv three_star_fit.json; do curl -s $U/$f -o entry/$f; done; bash get.sh t 209.168361 -27.255436 11
g(){ curl -sG -m 110 https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $I" -o $2; }
g EPOCH_PARAMETERS_RVS_SINGLE d/rvs.csv; g EPOCH_SPECTRUM_RVS d/sp.zip; python3 -m zipfile -e d/sp.zip d/sp
curl -s https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt -o d/eem.txt
