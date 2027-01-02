#!/bin/bash
# star a = Gaia DR4 2062734532990325632, star b = Gaia DR4 2163071085066383104
mkdir -p d/cat;PY=${PY:-python3}
irsa(){ curl -s -m 200 -G "https://irsa.ipac.caltech.edu/TAP/sync" --data-urlencode "QUERY=$2" -d FORMAT=CSV -o $1;}
M=https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv
for v in "a 2062734532990325632 309.213802 36.455306" "b 2163071085066383104 313.796619 44.837336";do set -- $v
for t in EPOCH_PHOTOMETRY EPOCH_ASTROMETRY;do curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $2" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=$t -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/$1.$t;done
for b in g r i;do curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$3+$4+0.0006&BANDNAME=$b&FORMAT=csv" -o d/$1.ztf_$b;done
irsa d/$1.ptf "SELECT obsmjd, mag_autocorr, magerr_auto, fid, goodflag, oid FROM ptf_lightcurves WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',$3,$4,0.0005))=1"
irsa d/$1.neo "SELECT mjd, w1mpro, w1sigmpro, w2mpro, w2sigmpro, qual_frame, cc_flags FROM neowiser_p1bs_psd WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',$3,$4,0.0007))=1"
done
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%202163071085066383104/lc?format=csv" -o d/b.asas
curl -s "$M?ra=309.213802&dec=36.455306&radius=0.0004&columns=%5BobsTime,filterID,psfFlux,psfFluxErr,apFlux,kronFlux,psfQf,psfQfPerfect%5D" -o d/a.ps1f
curl -s "$M?ra=309.213802&dec=36.455306&radius=0.02&filterID=4&columns=%5BobjID,obsTime,filterID,psfFlux,apFlux,psfQfPerfect%5D&pagesize=50000" -o d/a.near
# list of ZTF pictures after the last data release; cats.py then fetches the star lists it needs
curl -s -G "https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci" --data-urlencode "POS=313.7966,44.8373" --data-urlencode "WHERE=obsjd>2460969.5" --data-urlencode "ct=csv" --data-urlencode "COLUMNS=field,ccdid,qid,filtercode,obsjd,filefracday,imgtypecode,maglimit,seeing,infobits" -o d/b.img
