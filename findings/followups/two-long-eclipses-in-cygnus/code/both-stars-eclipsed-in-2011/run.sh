#!/bin/bash
# after fetch.sh; about 3 minutes with 8 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in ps1 nov cats neo fitb fita chart;do $PY $x.py > $x.txt;done;sort -k1,1 -k2,2n cats.txt -o cats.txt
for k in a b;do $PY posb.py $k > posb_$k.txt;done
