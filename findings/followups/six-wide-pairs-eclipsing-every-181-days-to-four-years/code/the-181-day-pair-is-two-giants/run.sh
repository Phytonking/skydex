#!/bin/bash
# after fetch.sh; about 3 minutes with 8 processes. shape.py goes first: it writes c_shape.csv
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in shape ecl sb2 boot one cal lam mass when chart;do $PY $x.py > $x.txt;done
