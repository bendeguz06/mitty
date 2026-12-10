#!/bin/bash
# second (throttled) batch: 6 workers, single-threaded BLAS
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NPROC=6
PY=../../../.venv/bin/python
for cfg in "L 3 3 5 r 40 7" "L 3 3 6 c 30 7" "Er 3 3 4 c 60 7" "Er 5 3 3 c 60 7" "Er 4 4 3 c 60 7" "E 3 3 5 c 40 7"; do
  MODES=f,h timeout 900 $PY -W ignore hunt.py $cfg >> out/hunt_log2.txt 2>&1
done
for cfg in "L 3 3 5 c 15 11" "L 3 3 6 c 10 11" "E 3 3 4 r 25 11"; do
  MODES=g timeout 600 $PY -W ignore hunt.py $cfg >> out/hunt_g_log.txt 2>&1
done
echo DONE >> out/hunt_log2.txt
