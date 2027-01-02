#!/bin/bash
# light from ZTF, ASAS-SN and Gaia; Gaia's single speeds, positions and spectra
mkdir -p d;I=1817778593741639168
for b in g r i;do curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+310.8738+20.9921+0.0006&BANDNAME=$b&FORMAT=csv" -o d/ztf_$b.csv;done
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20$I/lc?format=csv" -o d/asas.csv
get(){ curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $I" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$1 -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o $2; }
get EPOCH_PHOTOMETRY d/EPOCH_PHOTOMETRY;get EPOCH_PARAMETERS_RVS_SINGLE d/EPOCH_PARAMETERS_RVS_SINGLE;get EPOCH_ASTROMETRY d/EPOCH_ASTROMETRY_s.csv;get EPOCH_SPECTRUM_RVS d/sp.zip
