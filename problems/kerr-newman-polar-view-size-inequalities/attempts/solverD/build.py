"""Build parent candidate from skeleton + fresh context. Run from repo root."""
import json
P = "problems/kerr-newman-polar-view-size-inequalities/"
FP = {"x": "b423d8381416f0a39e1d152df6c08baea6f1a440494707e71d2fe4d0ee13325c",
      "y": "55636b0d8abd4afef1ba457072b00ccf0d0cf09e577bf606229682325b6e9e27",
      "z": "fbced8636e506e223fd7e3e99110848a7008057d136b2b1f837ced5c52dca5ad",
      "ph-ge-2m": "ffc95d22aa685f61831ce971e125389c4047b95a02f057f5f418dd981bd2dd71",
      "ph-le-3m": "f43d8b29db79cdee6f40c65710d6bad814d57b2477fcc6e832b9ae6b162d49fb"}
ctx = json.load(open(P + "attempts/solverD/parent.context.json"))
offered = {p["id"] for p in ctx["premises"]}
assert set(FP.values()) <= offered
steps = json.load(open(P + "lean/scratch/skeleton_steps.json"))["parent"]
for k in sorted(FP, key=len, reverse=True):
    steps = [s.replace("LEMMA:" + k + " ", "Mitty_%s.result " % FP[k]) for s in steps]
assert not any("LEMMA" in s for s in steps)
cand = {"fingerprint": ctx["fingerprint"], "offer": ctx["offer"], "premises": list(FP.values()), "steps": steps}
json.dump(cand, open(P + "attempts/solverD/parent.candidate.json", "w"), indent=1)
print("\n".join(steps))
