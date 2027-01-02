#!/bin/bash
# after fetch.sh; about 10 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in times puls waves inecl clean ltt kep fine pos ctrl step escan odds nb rnd mass lines;do $PY $x.py > $x.txt;done
