#!/bin/bash
# after fetch.sh; about 15 minutes with 8 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY tpl.py > tpl.txt 2>/dev/null;$PY orbit.py > orbit.txt;$PY own.py > own.txt;$PY plant.py > plant.txt;$PY extra.py > extra.txt
$PY comp.py > comp.txt;$PY both.py > both.txt;$PY joint.py fit > joint.txt;$PY joint.py boot 0 32 > boot.txt;$PY lines.py > lines.txt
