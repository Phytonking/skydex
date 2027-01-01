#!/bin/bash
# after fetch.sh
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
for s in lc shape edge blind count pix where why rv; do $PY -W ignore $s.py > $s.txt; done
