#!/bin/bash
# after fetch.sh; about 7 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY psf.py > psf.txt;$PY lc.py > lc.txt;$PY mid.py > mid.txt;$PY times.py > times.txt;$PY astro.py > astro.txt;$PY joint.py > joint.txt;$PY harsh.py > harsh.txt
$PY big.py > big.txt;$PY rob.py > rob.txt;$PY tpl.py > tpl.txt;$PY spec.py > spec.txt;$PY wide.py > wide.txt;$PY parity.py > parity.txt;$PY lines.py > lines.txt
