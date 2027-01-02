#!/bin/bash
# after fetch.sh; about 8 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY faint.py > faint.txt;$PY fast.py > fast.txt;$PY fit.py > fit.txt;$PY errors.py > errors.txt;$PY sims.py > sims.txt;$PY prof.py > prof.txt
