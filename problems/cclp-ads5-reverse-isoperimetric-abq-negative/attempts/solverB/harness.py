"""Scratch harness (NOT evidence): render steps with mitty.kernel.proof_body, check against the
literal core-poly target statement with local `lake env lean`."""
import json, os, subprocess, sys, time
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..","..","..",".."))
sys.path.insert(0,ROOT)
from mitty import kernel
def check(steps, stmt=None, tag="core"):
    if stmt is None:
        stmt=json.load(open(os.path.join(HERE,"..","..","lean","core-poly.target.json")))["statement"]
    src=["import Mathlib.Analysis.SpecialFunctions.Pow.Real","set_option autoImplicit false","",
         f"theorem main : {stmt} := "+kernel.proof_body(steps),"#print axioms main"]
    os.makedirs(os.path.join(HERE,"scratch"),exist_ok=True)
    path=os.path.join(HERE,"scratch",f"Scratch_{tag}.lean")
    open(path,"w").write("\n".join(src)+"\n")
    t0=time.time()
    env=dict(os.environ); env["PATH"]=os.path.expanduser("~/.elan/bin")+":"+env["PATH"]
    r=subprocess.run(["lake","env","lean",path],cwd=os.path.join(ROOT,"mitty","environment"),capture_output=True,text=True,env=env)
    out=r.stdout+r.stderr
    print(f"[{time.time()-t0:.1f}s] rc={r.returncode}"); print(out[-6000:])
    return r.returncode==0 and "error" not in out
if __name__=="__main__":
    check(json.load(open(sys.argv[1])), tag=os.path.basename(sys.argv[1]).split('.')[0])
