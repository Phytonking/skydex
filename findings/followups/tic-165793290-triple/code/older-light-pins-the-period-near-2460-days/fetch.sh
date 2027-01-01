#!/bin/bash
# TESS cutouts (MAST), ZTF light (IRSA), Gaia DR4 light (ESA), tables of the entry (Skydex)
mkdir -p d entry; bash get.sh a 232.692064 58.949227 13
for b in g r i; do curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+232.692064+58.949227+0.0006&BANDNAME=$b&FORMAT=csv" -o d/ztf_$b.csv; done
curl -sG -m 90 https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=EPOCH_PHOTOMETRY --data-urlencode "ID=Gaia DR4 1603058197763982976" -o d/gphot.csv
for f in events.csv forecast.csv velocities.csv draws0.csv; do curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-165793290-triple/$f -o entry/$f; done
