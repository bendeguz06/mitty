#!/bin/bash
# Wait until the dependency ids are verified, then run run.py (retrying on Lean search timeouts).
# Usage (repo root): waitrun.sh <name> <target-id> "<query>" <dep-id>...
name=$1; tid=$2; q=$3; shift 3
R=problems/kerr-newman-hod-orbital-period-bound/attempts/solverA2/run.py
export PATH=$HOME/.elan/bin:$PATH
for dep in "$@"; do
  until .venv/bin/python -m mitty research show $dep | grep -q '"status": "verified"'; do sleep 30; done
done
for k in $(seq 1 40); do
  out=$(.venv/bin/python $R $name $tid "$q" 2>&1 | tail -1); echo "$k $out"
  [[ "$out" == *JSONDecode* ]] || break
  sleep 20
done
