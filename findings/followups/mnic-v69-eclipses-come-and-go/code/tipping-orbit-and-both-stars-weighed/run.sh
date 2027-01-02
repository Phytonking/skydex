#!/bin/bash
# after fetch.sh; about 10 minutes with 8 processes, most of it in sims.py and share.py
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY psf.py > psf.txt;$PY lc.py > lc.txt;$PY tilt.py > tilt.txt;$PY seasons.py > seasons.txt;$PY lines.py > lines.txt;$PY sims.py 20 light tilt > sims.txt
$PY twin.py > twin.txt;$PY robust.py > robust.txt;$PY outer.py > outer.txt;$PY jit.py > jit.txt;$PY wob.py > wob.txt;$PY share.py 40 10 > share.txt;$PY theory.py > theory.txt
