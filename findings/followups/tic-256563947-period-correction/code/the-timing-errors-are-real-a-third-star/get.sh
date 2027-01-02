#!/bin/bash
# get.sh name ra dec sectors... : TESS pixel cutouts (archive redirects, so -L)
n=$1;r=$2;e=$3;shift 3
for s in "$@";do ( mkdir -p d/t/$n/$s; for k in 1 2 3;do curl -sL -m 90 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$r&dec=$e&x=11&y=11&sector=$s" -o d/t/$n/$s/c.zip && ${PY:-../venv/bin/python} -m zipfile -e d/t/$n/$s/c.zip d/t/$n/$s 2>/dev/null && break; done; rm -f d/t/$n/$s/c.zip ) & done; wait
