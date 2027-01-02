#!/bin/bash
# after fetch.sh; about 6 minutes with 8 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in lc joint mc blind pair posi chk;do $PY $x.py > $x.txt;done
