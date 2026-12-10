import json, sys
from tools import *
LEAN = "../../lean/"
for name, atoms in [("w-id", ["m","a","q","r"]), ("z-id", ["m","a","q","r"]), ("horizon-id", ["m","a","q","d"])]:
    st = json.load(open(LEAN + name + ".target.json"))["statement"]
    l, r = split_eq(st)
    steps = ["intro " + " ".join(atoms)] + identity_steps(parse(l), parse(r), atoms)
    json.dump(steps, open(name + ".steps.json", "w"), indent=1)
    print(name, len(steps), max(map(len, steps)))
