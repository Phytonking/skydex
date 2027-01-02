#!/bin/bash
# the finding's fit program and draws; TESS cutouts; Gaia DR4 visits; SuperWASP and ASAS-SN light of the star and its neighbours
export PY=${PY:-python3};mkdir -p d entry;B=https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-152825734-triple
for f in tic152825734_fit_triple.py tic152825734_posterior_draws.csv;do curl -s $B/$f -o entry/$f;done
curl -s "https://mast.stsci.edu/tesscut/api/v0.1/sector?ra=344.626523&dec=-40.71252" -o d/tic.sec;bash getall.sh
curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 6543142367741479552" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=EPOCH_PHOTOMETRY -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/tic.EPOCH_PHOTOMETRY
curl -s -G https://exoplanetarchive.ipac.caltech.edu/TAP/sync --data-urlencode "query=select sourceid,ra,dec,wasp_mag,npts,tile,hjdstart,hjdstop,tm_medabsdev from superwasptimeseries where ra between 343.9 and 345.35 and dec between -41.25 and -40.15 and wasp_mag between 12.5 and 16" -d format=csv > d/wstars.csv;$PY wget.py
$PY asget.py
