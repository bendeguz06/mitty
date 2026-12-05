"""Scratch: render skeleton_steps.json with kernel.proof_body against the full-tactic stand-in lemmas of Parent.lean.
Usage (repo root): .venv/bin/python <this> <lean dir> <out.lean>; then lake env lean <out.lean> in mitty/environment. Not evidence."""
import json,sys
sys.path.insert(0,".")
from mitty import kernel
L=sys.argv[1]
steps=json.load(open(L+"/scratch/skeleton_steps.json"))
src=open(L+"/scratch/Parent.lean").read()
pre=src.split("theorem parent")[0]
stmt_h="∀ m a q : ℝ, m ≤ m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)"
import re
par=re.search(r"theorem parent : (.*?) := by",src,re.S).group(1)
out=pre.replace("theorem horizon_ge_mass","theorem horizon_ge_mass_old")
out+=f"\ntheorem horizon_ge_mass : {stmt_h} := {kernel.proof_body(steps['horizon_ge_mass'])}\n"
out=out.replace("theorem entropy_mass","theorem horizon_ge_mass_x : True := trivial\ntheorem entropy_mass")
out+=f"\ntheorem parent_restricted : {par} := {kernel.proof_body(steps['parent'])}\n#print axioms parent_restricted\n"
open(sys.argv[2],"w").write(out)
