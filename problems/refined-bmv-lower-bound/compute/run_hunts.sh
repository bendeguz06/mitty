#!/bin/bash
# runs all hunts sequentially; logs to out/hunt_log.txt
PY=../../../.venv/bin/python
for cfg in "L 3 3 4 c" "L 3 3 4 r" "E 3 3 4 c" "E 3 3 4 r" "L 3 3 3 c" "L 5 3 3 c" "L 5 3 3 r" "L 4 4 3 c" "L 4 4 3 r" "E 5 3 3 c" "E 4 4 3 c" "E 5 3 3 r" "E 4 4 3 r" "E 3 3 3 c" "L 3 3 5 c" "L 3 3 5 r" "L 3 3 6 c" "L 3 3 6 r" "E 3 3 5 c" "E 3 3 6 c" "Er 3 3 4 c" "Er 3 3 3 c" "Er 5 3 3 c" "Er 4 4 3 c"; do
  timeout 1500 $PY -W ignore hunt.py $cfg 120 7 >> out/hunt_log.txt 2>&1
done
echo DONE >> out/hunt_log.txt
