#!/bin/bash
# after fetch.sh
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY heads.py
$PY orb.py > orb.txt
$PY lamv.py > lamv.txt; $PY fibre.py > fibre.txt
$PY light.py > light.txt; $PY mass.py 14.101 12.548 > mass.txt; $PY extra.py 14.101 12.548 > extra.txt
