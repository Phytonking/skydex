#!/bin/bash
# after fetch.sh; about 6 minutes with 9 processes, nearly all of it plant.py
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY sign.py > sign.txt;$PY lc.py > lc.txt;$PY joint.py > joint.txt;$PY bins.py > bins.txt;$PY shape.py > shape.txt
$PY budget.py > budget.txt;$PY -W ignore other.py > other.txt;$PY plate.py > plate.txt;$PY plant.py > plant.txt
