#!/bin/bash
# after fetch.sh; about 8 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in pick lcs clean2 wav both joint strict others strict4 odds ctrl fake phys mass rvs phot lines nbo;do $PY $x.py > $x.txt 2>/dev/null;done
