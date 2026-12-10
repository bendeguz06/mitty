#!/bin/bash
PY=../../../.venv/bin/python
for cfg in "L 3 3 4 c" "L 3 3 4 r" "E 3 3 4 c" "L 5 3 3 c" "L 4 4 3 c" "E 5 3 3 c" "E 4 4 3 c" "L 3 3 3 c" "L 3 3 5 c" "L 3 3 6 c"; do
  MODES=g timeout 1500 $PY -W ignore hunt.py $cfg 25 11 >> out/hunt_g_log.txt 2>&1
done
echo DONE >> out/hunt_g_log.txt
