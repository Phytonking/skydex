#!/bin/bash
# ZTF light (IRSA), Gaia DR4 single passes (ESA) of the seven stars; DESI single-exposure speeds
mkdir -p d/z d/g
S="1150 177.538018 52.316251 792194455618063616
1734 263.598195 13.799516 4542489388005637376
1041 160.351320 50.081596 836557653853720448
1618 244.525931 56.079172 1429757882278522368
1248 192.128197 54.134325 1570375253284625664
0308 47.235588 -0.914113 3265510574847066752
1021 155.311522 7.884927 3875492717966409600"
echo "$S" | xargs -P 3 -L 1 bash -c 'for k in 1 2 3;do curl -s -m 100 "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$1+$2+0.0006&BANDNAME=g,r,i&FORMAT=CSV&BAD_CATFLAGS_MASK=32768" -o d/z/$0.csv; [ $(wc -l < d/z/$0.csv) -gt 20 ] && break;done'
echo "$S" | xargs -P 4 -L 1 bash -c 'curl -s -m 100 -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $3" --data-urlencode "RELEASE=Gaia DR4" -d RETRIEVAL_TYPE=EPOCH_PHOTOMETRY -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/g/$0.csv'
bash rvtab.sh
# the 95 comparison stars, and green and near-infrared light of the ten with a clear wave
bash fetchc.sh
mkdir -p d/cgz; xargs -P 4 -L 1 bash -c 'curl -s -m 90 "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$1+$2+0.0006&BANDNAME=g,i&FORMAT=CSV&BAD_CATFLAGS_MASK=32768" -o d/cgz/$0.csv' < ten.txt
