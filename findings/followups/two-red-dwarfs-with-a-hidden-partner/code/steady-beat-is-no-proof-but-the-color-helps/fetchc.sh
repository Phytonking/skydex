#!/bin/bash
# light of the 95 comparison stars
mkdir -p d/cz d/cg
tail -n +2 control.csv | tr -d '\r' | tr ',' ' ' | cut -d' ' -f1-3 | xargs -P 4 -L 1 bash -c 'for k in 1 2;do [ -s d/cz/$0.csv ] && [ $(wc -l < d/cz/$0.csv) -gt 20 ] && break;curl -s -m 60 "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$1+$2+0.0006&BANDNAME=r&FORMAT=CSV&BAD_CATFLAGS_MASK=32768" -o d/cz/$0.csv;done' &
tail -n +2 control.csv | tr -d '\r' | tr ',' ' ' | cut -d' ' -f1-3 | xargs -P 6 -L 1 bash -c 'curl -s -m 60 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $0" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=EPOCH_PHOTOMETRY -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/cg/$0.csv' &
wait
