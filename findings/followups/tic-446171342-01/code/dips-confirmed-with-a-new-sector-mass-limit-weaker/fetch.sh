#!/bin/bash
# TESS cutouts (MAST), Gaia DR4 stars and single-visit speeds (ESA), ZTF light (IRSA)
mkdir -p d entry; bash get.sh a 206.1843 77.479528 15
python3 tap.py d/field_a.csv "SELECT source_id,ra,dec,parallax,parallax_error,phot_g_mean_mag,phot_rp_mean_mag,bp_rp,ruwe,radial_velocity FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',206.1843,77.479528,0.045)) AND phot_g_mean_mag<19.5"
curl -sG -m 60 https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE --data-urlencode "ID=Gaia DR4 1713525173229871872" -o d/rv_a.csv
for b in g r i; do curl -sG -m 100 https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves --data-urlencode "POS=CIRCLE 206.1843 77.479528 0.0006" -d BANDNAME=$b -d FORMAT=csv -o d/ztf_$b.csv; done
curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-446171342-01/transits.csv -o entry/transits.csv
python3 tap.py d/near.csv "SELECT source_id,ra,dec,parallax,pmra,pmdec,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,ruwe FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',206.1843,77.479528,0.05))"
curl -sG -m 100 https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS --data-urlencode "ID=Gaia DR4 1713525173229871872" -o d/spec.zip; mkdir -p d/sp; python3 -m zipfile -e d/spec.zip d/sp
