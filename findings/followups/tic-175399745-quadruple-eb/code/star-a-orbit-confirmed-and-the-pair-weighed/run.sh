#!/bin/bash
# after fetch.sh; about 3 minutes with 9 processes. CUT = smallest distance (arcsec) of B+C from A along the scan
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
for c in 1.0 1.8 2.4; do (echo "== CUT $c"; CUT=$c $PY starA.py; CUT=$c $PY jointA.py) > orbA_cut${c/./}.txt; done
$PY bc.py > bc.txt; $PY bctest.py > bctest.txt; $PY visits.py > visits.txt
