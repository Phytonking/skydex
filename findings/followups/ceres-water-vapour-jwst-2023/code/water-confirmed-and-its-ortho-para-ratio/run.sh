#!/bin/bash
# after fetch.sh
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY rings.py 001 005 006 > rings.txt
for s in lines spin vel final miri; do $PY -W ignore $s.py > $s.txt; done
