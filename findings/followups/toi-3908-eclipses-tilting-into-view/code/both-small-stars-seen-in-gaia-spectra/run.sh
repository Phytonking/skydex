#!/bin/bash
# after fetch.sh; about 15 minutes with 6 to 8 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY faint.py > faint.txt;$PY pair.py > pair.txt;$PY errs.py a > errsa.txt;$PY errs.py b 60 > errsb.txt;$PY ctrl.py > ctrl.txt;$PY scan.py > scan.txt
