#!/bin/bash
# Mutation tests for ext_check.py. Run from the problem dir. Each mutant must FAIL (non-zero exit / no PASS).
P=${PY:-../../.venv/bin/python}; C=verification_compute/ext_check.py; W=${TMPDIR:-/tmp}/ext_mut.$$; mkdir -p $W
K9=compute/run2/certs/k9.txt
run(){ name=$1; shift; out=$($P -W ignore "$@" 2>&1 | tail -1); if echo "$out" | grep -q '^PASS'; then echo "MUTANT SURVIVED: $name"; else echo "killed: $name -> $out"; fi; }
# 1 one colour changed (line 100, char 50 -> different digit)
awk 'NR==100{split($2,a,""); c=a[51]; r=(c=="0")?"1":"0"; $2=substr($2,1,50) r substr($2,52)}1' $K9 > $W/m1; run "one colour changed" $C 9 8 $W/m1
# 2 one line deleted
sed '777d' $K9 > $W/m2; run "line deleted" $C 9 8 $W/m2
# 3 two S labels swapped
awk 'NR==5{s5=$1;c5=$2} NR==6{print $1" "c5; print s5" "$2; next} NR!=5' $K9 > $W/m3; run "S labels swapped" $C 9 8 $W/m3
# 4 empty file
: > $W/m4; run "empty file" $C 9 8 $W/m4
# 5 truncated string
awk 'NR==10{$2=substr($2,1,length($2)-1)}1' $K9 > $W/m5; run "truncated" $C 9 8 $W/m5
# 6 wrong k
run "k mismatch (k9 file as k10)" $C 10 8 $K9
# 7 colour out of range (19 = 'j' for k=9, colours 0..18)
awk 'NR==3{$2="j" substr($2,2)}1' $K9 > $W/m7; run "colour out of range" $C 9 8 $W/m7
# 8 duplicated line
(cat $K9; head -1 $K9) > $W/m8; run "duplicate line" $C 9 8 $W/m8
# 9 garbage line
(cat $K9; echo "garbage") > $W/m9; run "garbage line" $C 9 8 $W/m9
# 10 code mutant: transport without layer swap must fail
sed 's/n\*(l ^ sw)/n*l/' $C > $W/c10.py; cp $W/c10.py verification_compute/_ext_mut_tmp.py; run "transport w/o layer swap" verification_compute/_ext_mut_tmp.py 9 8 $K9; rm -f verification_compute/_ext_mut_tmp.py
# 11 one colour changed in k=11 file (line 20000)
awk 'NR==20000{split($2,a,""); c=a[300]; r=(c=="0")?"1":"0"; $2=substr($2,1,299) r substr($2,301)}1' compute/run3/certs_k11.txt > $W/m11; run "k11 one colour changed" $C 11 8 $W/m11
# 12 k=10: drop last line of the rest file
head -n -1 compute/run3/certs_k10_rest.txt > $W/m12; run "k10 line dropped" $C 10 8 compute/run2/certs/k10.txt $W/m12
rm -rf $W
