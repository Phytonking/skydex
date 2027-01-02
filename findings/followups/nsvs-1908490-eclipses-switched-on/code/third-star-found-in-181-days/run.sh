#!/bin/bash
# after fetch.sh; about 20 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY times.py > times.txt;$PY ctrl.py > ctrl.txt;$PY gaia.py > gaia.txt;$PY joint.py > joint.txt;$PY pos.py > pos.txt;$PY posctl.py > posctl.txt;$PY three.py > three.txt
$PY cross.py > cross.txt;$PY errors.py > errors.txt;$PY btpl.py > btpl.txt 2>/dev/null;$PY speed.py > speed.txt;$PY triple.py > triple.txt;$PY lines.py > lines.txt
