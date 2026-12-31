#!/bin/bash
# TESS cutouts (11x11 pixels, all sectors), Gaia DR4 visits of the star and four neighbours, table of normal stars (E. Mamajek)
mkdir -p d; bash get.sh t 126.726775 -31.916713 11
for S in 5643118806793783552 5643118811099909120 5643118811099911296 5643118806793793152 5643118806793760512; do curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode RETRIEVAL_TYPE=EPOCH_PHOTOMETRY --data-urlencode "ID=Gaia DR4 $S" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o d/EP_$S.csv; done
curl -s http://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt -o d/eem.txt
