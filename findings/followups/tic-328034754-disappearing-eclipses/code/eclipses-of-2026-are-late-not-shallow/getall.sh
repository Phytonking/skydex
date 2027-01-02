#!/bin/bash
# TESS 9x9 pixel cutouts of every sector of the four stars, eight at a time
PY=${PY:-python3}
one(){ n=$1;s=$2;r=$3;e=$4;mkdir -p d/t/$n/$s;ls d/t/$n/$s/*.fits >/dev/null 2>&1 && return;for k in 1 2 3 4;do curl -sL -m 120 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$r&dec=$e&x=9&y=9&sector=$s" -o d/t/$n/$s/c.zip && $PY -m zipfile -e d/t/$n/$s/c.zip d/t/$n/$s 2>/dev/null && break;done;rm -f d/t/$n/$s/c.zip; }
export -f one;export PY
while read n i r e;do for s in $(grep -o '"sector":"[0-9]*"' d/$n.sec | grep -o '[1-9][0-9]*');do echo $n $s $r $e;done;done < stars.txt | xargs -P 8 -L 1 bash -c 'one $0 $1 $2 $3'
echo DONE $(ls d/t/*/*/*.fits | wc -l)
