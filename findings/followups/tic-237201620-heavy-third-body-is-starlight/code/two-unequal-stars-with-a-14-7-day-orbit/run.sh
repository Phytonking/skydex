#!/bin/bash
# after fetch.sh; about 6 minutes with 9 processes. ecc.py writes the start values for quad.py and fit.py; fit.py those for joint.py
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY per.py > per.txt; $PY ecc.py > ecc.txt; $PY fit.py > fit.txt; $PY pair.py > pair.txt; $PY joint.py > joint.txt; $PY blind.py > blind.txt
$PY test.py > test.txt; $PY visits.py > visits.txt; $PY plant.py > plant.txt; $PY lc.py; $PY ecl.py > ecl.txt
