#!/bin/bash
# the finding's tables; ASAS-SN, ZTF, ASAS-3, Harvard plates, Gaia; eight comparison stars
export PY=${PY:-python3};mkdir -p d entry;B=https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-93316328-triple
for f in curve.csv events.csv forecast.csv archive_test.csv draws0.csv anchored.json;do curl -s $B/$f -o entry/$f;done
A="https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20"
curl -s "${A}4321412719641946496/lc?format=csv" -o d/asas.csv
curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+293.467889+15.940829+0.0006&BANDNAME=g&FORMAT=csv" -o d/ztf_g.csv
curl -sL "http://www.astrouw.edu.pl/cgi-asas/asas_cgi_get_data?193352+1556.5,asas3" -o d/asas3.txt
curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 4321412719641946496" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=EPOCH_PHOTOMETRY -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/tic.EPOCH_PHOTOMETRY
curl -s -X POST https://api.starglass.cfa.harvard.edu/public/dasch/dr7/lightcurve -H 'Content-Type: application/json' -d '{"refcat":"apass","gsc_bin_index":107699631,"ref_number":419335231155627}' | $PY -c "import json,sys;open('d/dasch.csv','w').write('\n'.join(json.load(sys.stdin)))"
$PY tap.py d/ctl.csv "SELECT v.source_id, v.frequency, v.global_ranking, g.ra, g.dec, g.phot_g_mean_mag AS gm, v.derived_primary_ecl_depth AS d1, v.derived_secondary_ecl_depth AS d2 FROM gaiadr3.vari_eclipsing_binary AS v JOIN gaiadr3.gaia_source AS g ON g.source_id=v.source_id WHERE 1=CONTAINS(POINT('ICRS',g.ra,g.dec),CIRCLE('ICRS',293.468,15.941,5)) AND g.phot_g_mean_mag<12.9 AND g.phot_g_mean_mag>11.0 AND v.derived_primary_ecl_depth>0.35 AND v.frequency>0.8"
for id in 4321412719641946496 1819463530913523712 1824146793286377344 1825659725627082880 2017792613694786048 4315237965438044544 4317337963913633280 4317515809918631680 4320649589874808576;do curl -s "${A}$id/lc?format=csv" -o d/ctl_$id.csv;done
