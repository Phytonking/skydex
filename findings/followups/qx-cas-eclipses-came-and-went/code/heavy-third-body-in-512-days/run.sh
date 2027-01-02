#!/bin/bash
# after fetch.sh; about 10 minutes with 9 processes
export OPENBLAS_NUM_THREADS=1;PY=${PY:-python3}
for x in outer nbo mass tess pix short ltt qx swing lines;do $PY $x.py > $x.txt;done
