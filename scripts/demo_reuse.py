#!/usr/bin/env python3
"""Run two deterministic solver sessions over a shared, durable local store."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "examples/reuse"


def cli(store, *args):
    return subprocess.check_output([sys.executable, "-m", "mitty", "research", "--store",
                                    str(store), *map(str, args)], cwd=ROOT, text=True).strip()


def session(directory, problem):
    store = directory / "research.sqlite3"

    def freeze(target):
        return cli(store, "freeze", FIXTURES / (target + ".target.json"), FIXTURES / (target + ".review.json"))

    def prove(target, context, steps, ids):
        path = directory / (target + ".candidate.json")
        path.write_text(json.dumps(dict(fingerprint=context["fingerprint"], offer=context["offer"],
                                        steps=steps, premises=ids), indent=2))
        return json.loads(cli(store, "verify", target, path))

    if problem == "A":
        freeze("square-readings")
        fp = freeze("cancel-corrections")
        context = json.loads(cli(store, "context", "cancel-corrections", fp))
        prove("cancel-corrections", context, ["intro a b u v h",
              "exact Nat.add_right_cancel (Nat.add_right_cancel h)"], [])
        return
    fp = freeze("empty-payload")
    context = json.loads(cli(store, "context", "empty-payload", fp))
    # The second worker only knows its own fixture and the ranked context.
    # Try the packet-specific final inference with each offered local theorem.
    for hit in context["premises"]:
        if hit["source"] != "Mitty":
            continue
        step = f"exact Eq.trans (Eq.symm ({hit['name']} a.length b.length 4 7 h)) ha"
        try:
            evidence = prove("empty-payload", context, ["intro a b h ha", step], [hit["id"]])
        except subprocess.CalledProcessError:
            continue
        if hit["name"] in evidence["direct"]:
            cli(store, "export", fp, directory / "lean")
            return
    raise ValueError("No retrieved premise produced a kernel-checked packet proof")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    p.add_argument("--session", choices=["A", "B"])
    args = p.parse_args()
    directory = args.directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    if args.session:
        return session(directory, args.session)
    for label in ("A", "B"):
        subprocess.run([sys.executable, __file__, str(directory), "--session", label], check=True)
    store = directory / "research.sqlite3"
    a, lemma, b = [json.loads(cli(store, "show", target)) for target in
                   ("square-readings", "cancel-corrections", "empty-payload")]
    if a["status"] != "unsolved" or lemma["evidence"]["name"] not in b["evidence"]["direct"]:
        raise ValueError("Cross-session acceptance criteria failed")
    report = {"parent": a, "intermediate": lemma, "independent_problem": b}
    (directory / "evidence.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(f"A {a['status']}. B {b['status']}. Direct proof dependency: {lemma['evidence']['name']}")
    print(directory / "evidence.json")


if __name__ == "__main__":
    main()
