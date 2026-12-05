#!/bin/bash
# usage: run_trees.sh GENTREEG DAV NMIN NMAX OUTDIR
# gentreeg (nauty 2.8.9, built from tools/nauty2_8_9/gentreeg.c + gtools.o) -> dav search tree cert -> pycheck.py
# 8 residue classes per n, run in parallel (8 cores).
GT=$1; D=$2; NMIN=$3; NMAX=$4; O=$5; P=$(dirname "$0")/pycheck.py; mkdir -p $O
for n in $(seq $NMIN $NMAX); do
  for i in $(seq 0 7); do
    ( $GT -q $n $i/8 | $D search $((n*1000+i)) tree cert 2> $O/t${n}_$i.dav | python3 $P 2> $O/t${n}_$i.py ) &
  done; wait
  echo "n=$n $(cat $O/t${n}_*.dav | awk '{t+=$2;w+=$4;f+=$6;l+=$10;F+=$14;b+=$16} END{print "trees",t,"twins",w,"twinfree",f,"local",l,"FAIL",F,"bad",b}') $(cat $O/t${n}_*.py | awk '{c+=$3;b+=$5} END{print "pycheck",c,"bad",b}') $(date +%T)"
done
