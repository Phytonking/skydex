#!/bin/bash
# after fetch.sh; about 25 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
$PY tpl.py > tpl.txt 2>/dev/null;$PY cool.py > cool.txt;$PY outer.py > outer.txt;$PY test.py > test.txt;$PY more.py > more.txt;$PY mass.py > mass.txt
$PY ecl.py > ecl.txt;$PY delay.py > delay.txt;$PY lines.py > lines.txt;$PY sign.py Orbital > sign.txt;$PY sign.py AstroSpectroSB1 > sign2.txt
