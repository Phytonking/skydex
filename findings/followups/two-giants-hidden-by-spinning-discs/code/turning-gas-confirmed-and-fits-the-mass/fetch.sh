#!/bin/bash
# Gaia DR4 single-visit spectra, speeds and light of both stars (ESA); the entry's tables (its ASAS-SN and ASAS-3 light, its gas speeds)
mkdir -p d entry; U=https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/two-giants-hidden-by-spinning-discs; for f in light_curves.csv gas_speeds.csv; do curl -s $U/$f -o entry/$f; done
g(){ curl -sG -m 110 https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $2" -o $3; }
for p in "A 5350828522636862976" "B 5593826360487373696"; do set -- $p; g EPOCH_SPECTRUM_RVS $2 d/$1_sp.zip; mkdir -p d/sp_$1; python3 -m zipfile -e d/$1_sp.zip d/sp_$1; g EPOCH_PARAMETERS_RVS_SINGLE $2 d/$1_rv.csv; g EPOCH_PHOTOMETRY $2 d/$1_ph.csv; done
