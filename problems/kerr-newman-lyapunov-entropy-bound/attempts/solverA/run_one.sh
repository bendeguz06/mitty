#!/bin/bash
# usage: run_one.sh <name> <id> <fp> "<query>" <premises|->   (run from repo root)
set -e
A=problems/kerr-newman-lyapunov-entropy-bound/attempts/solverA
export PATH=$HOME/.elan/bin:$PATH
.venv/bin/python -m mitty research context "$2" "$3" --query "$4" --limit 16 > $A/$1.context.json
.venv/bin/python $A/mkcand.py $A/$1.context.json $A/$1.steps.json "$5" $A/$1.candidate.json
if .venv/bin/python -m mitty research verify "$2" $A/$1.candidate.json > $A/$1.verify.json 2> $A/$1.verify.err; then
  echo "$1 VERIFIED"; .venv/bin/python -c "import json;d=json.load(open('$A/$1.verify.json'));print(d.get('axioms'), d.get('used_premises'))"
else echo "$1 FAILED"; tail -20 $A/$1.verify.err; fi
