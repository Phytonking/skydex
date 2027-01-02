#!/bin/bash
# after fetch.sh; about 6 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY faint.py > faint.txt;$PY fast.py > fast.txt;$PY three.py > three.txt;$PY errors3.py a > errors3a.txt;$PY errors3.py b 100 > errors3b.txt;$PY ctrl3.py > ctrl3.txt;$PY prof3.py > prof3.txt;$PY rave.py > rave.txt
