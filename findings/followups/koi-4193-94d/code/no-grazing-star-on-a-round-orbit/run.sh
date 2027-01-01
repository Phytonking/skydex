#!/bin/bash
# after fetch.sh
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
for s in dips search shape2 timing2 geom; do $PY -W ignore $s.py > $s.txt; done
