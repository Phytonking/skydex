#!/bin/bash
# after fetch.sh; under 2 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY orb.py > orb.txt; $PY test.py > test.txt; $PY ctrl.py > ctrl.txt
cut -d, -f1,2 d/eso.csv | grep EN_TRA | cut -d. -f1 | sort | uniq -c > nights.txt
