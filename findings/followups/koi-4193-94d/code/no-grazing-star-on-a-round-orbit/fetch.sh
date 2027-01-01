#!/bin/bash
# Kepler light curves of KIC 9092496 (public mirror of MAST), Gaia DR4
mkdir -p d; PY=${PY:-python3}; M=https://stpubdata.s3.amazonaws.com
ls1(){ curl -s "$M/?list-type=2&prefix=kepler/public/$1/0090/009092496/" | grep -o '<Key>[^<]*' | sed 's/<Key>//' | grep -E "$2"; }
(ls1 lightcurves '_llc.fits$') | xargs -P 6 -I{} sh -c "[ -s d/\$(basename {}) ] || curl -s -m 100 -o d/\$(basename {}) $M/{}"
$PY tap.py d/near.csv "SELECT * FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',293.201372,45.454379,0.0139))"
curl -sL -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 2126524040099466496" -d RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/speeds.csv
