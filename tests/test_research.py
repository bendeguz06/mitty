"""Exercise the real CLI, Lean compiler, imported proofs and persistent gate."""
import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest

from mitty import kernel, premises, research

ROOT = Path(__file__).resolve().parents[1]


def record(statement="True", **changes):
    return dict({"id": "toy", "problem": "toy", "revision": 1, "original": "Truth holds.",
                 "statement": statement, "imports": ["Init"], "assumptions": [],
                 "literature": ["Synthetic regression fixture."]}, **changes)


def review(target):
    return {"fingerprint": research.proposed(target), "reviewer": "test fixture", "decision": "approved",
            "domains": "Propositions", "quantifiers": "As written", "assumptions": "As written",
            "conclusion": target["statement"]}


@pytest.fixture
def db(tmp_path):
    conn = sqlite3.connect(tmp_path / "store.sqlite3")
    research.initialize(conn)
    yield conn
    conn.close()


def prepare(db, target):
    fp = research.freeze(db, target, review(target))
    c = premises.context(db, target["id"], fp)
    return {"fingerprint": fp, "offer": c["offer"], "premises": [], "steps": ["exact True.intro"]}


def test_fidelity_elaboration_and_revision(db):
    t = record()
    with pytest.raises(ValueError, match="No elaborated"):
        premises.context(db, "toy", "guessed")
    for updated in [record("False"), record(assumptions=["False"])]:
        with pytest.raises(ValueError, match="fidelity"):
            research.freeze(db, updated, review(t))
    for statement in ("Nat", "UnknownReference", "sorry"):
        bad = record(statement)
        with pytest.raises(ValueError):
            research.freeze(db, bad, review(bad))
    with pytest.raises(ValueError, match="fidelity"):
        research.freeze(db, t, {**review(t), "decision": "unresolved"})
    c = prepare(db, t)
    assert research.verify(db, "toy", c)["status"] == "verified locally"
    assert research.verify(db, "toy", c)["status"] == "verified locally"
    with pytest.raises(ValueError, match="different verified proof"):
        research.verify(db, "toy", {**c, "steps": ["constructor"]})
    with pytest.raises(ValueError, match="revision"):
        research.freeze(db, record("False"), review(record("False")))
    changed = record("False", revision=2)
    fp = research.freeze(db, changed, review(changed))
    with pytest.raises(ValueError, match="changed"):
        research.verify(db, "toy", c)
    assert db.execute("SELECT 1 FROM declarations WHERE fingerprint=?", (fp,)).fetchone() is None


def test_rejected_candidates_do_not_publish(db):
    c = prepare(db, record())
    for steps, message in [(["exact False.elim"], "mismatch"), (["apply False.elim"], "unsolved goals"),
                           (["exact Missing.declaration"], "Unknown"), (["sorry"], "sorryAx"),
                           (["admit"], "sorryAx"), (["exact True.intro\naxiom bad : False"], "Invalid")]:
        with pytest.raises(ValueError, match=message):
            research.verify(db, "toy", {**c, "steps": steps})
    with pytest.raises(ValueError, match="Missing verified premise"):
        research.verify(db, "toy", {**c, "premises": ["unknown"]})
    with pytest.raises(ValueError, match="context offer"):
        research.verify(db, "toy", {**c, "offer": "unissued"})
    with pytest.raises(ValueError):
        research.verify(db, "toy", {**c, "statement": "False"})
    assert db.execute("SELECT COUNT(*) FROM declarations").fetchone()[0] == 0


def test_transitive_imported_axioms(db, tmp_path, monkeypatch):
    # Stand in for a pinned import with a real independently compiled module.
    folder = tmp_path / "Mathlib"
    folder.mkdir()
    (folder / "Fixture.lean").write_text("axiom foreignFact : True\n"
        "theorem bridge : True := foreignFact\ntheorem wrapped : True := bridge\n"
        "theorem incomplete : True := by sorry\ntheorem wrappedHole : True := incomplete\n")
    subprocess.run(["lean", "+" + kernel.TOOLCHAIN, "-o", "Mathlib/Fixture.olean", "Mathlib/Fixture.lean"],
                   cwd=tmp_path, check=True)
    monkeypatch.setattr(kernel, "package_paths", lambda: [tmp_path])
    t = record(imports=["Mathlib.Fixture"])
    c = prepare(db, t)
    for name, reason in [("wrapped", "foreignFact"), ("wrappedHole", "sorryAx")]:
        with pytest.raises(ValueError, match=reason):
            research.verify(db, "toy", {**c, "steps": ["exact " + name]})
    assert db.execute("SELECT COUNT(*) FROM declarations").fetchone()[0] == 0


def test_independent_sessions(tmp_path):
    subprocess.run([sys.executable, ROOT / "scripts/demo_reuse.py", tmp_path], check=True)
    report = json.loads((tmp_path / "evidence.json").read_text())
    a = report["intermediate"]["evidence"]
    b = report["independent_problem"]["evidence"]
    assert report["parent"]["status"] == "unsolved"
    assert a["name"] in b["direct"] and a["name"] in b["used_offers"]
    assert a["fingerprint"] in b["used_premises"] and set(b["axioms"]) <= kernel.ALLOW_AXIOMS
    assert "Nat.add_right_cancel" in b["dependencies"]
    # Replay exported modules without the store or a solver.
    for decl in [a, b]:
        for module in ["Target_" + decl["fingerprint"], decl["module"]]:
            subprocess.run(["lean", "+" + kernel.TOOLCHAIN, "-o", module + ".olean", module + ".lean"],
                           cwd=tmp_path / "lean", env={**os.environ, "LEAN_PATH": "."}, check=True)


@pytest.mark.skipif(not Path(os.environ.get("MITTY_PACKAGES", kernel.PROJECT / ".lake/packages")).is_dir(),
                    reason="pinned Mathlib packages required")
def test_mathlib_search_and_use(db):
    t = record("∀ n m : Nat, n < m → n.succ ≤ m", imports=["Mathlib.Data.Nat.Basic"])
    fp = research.freeze(db, t, review(t))
    ctx = premises.context(db, "toy", fp, query="lt nat succ le", limit=1)
    assert 0 < len(ctx["premises"]) <= 2
    assert all(p["source"] == "Mathlib" and p["revision"] for p in ctx["premises"])
    result = research.verify(db, "toy", dict(fingerprint=fp, offer=ctx["offer"], premises=[],
                                            steps=["intro n m h", "exact " + ctx["premises"][0]["name"] + " h"]))
    assert ctx["premises"][0]["name"] in result["direct"] and result["used_offers"]


def test_ledger_requires_current_whole_problem(tmp_path, monkeypatch):
    sys.path.insert(0, str(ROOT / "scripts"))
    import ledger
    monkeypatch.setattr(ledger, "ROOT", str(tmp_path))
    monkeypatch.setattr(ledger, "LEDGER", str(tmp_path / "ledger.jsonl"))
    (tmp_path / ".mitty").mkdir()
    db = sqlite3.connect(tmp_path / ".mitty/research.sqlite3")
    try:
        research.initialize(db)
        c = prepare(db, record())
        row = dict(slug="toy", status="SOLVED_FORMAL", frozen_fingerprint=c["fingerprint"])
        with pytest.raises(ValueError):
            ledger.upsert(row.copy())
        lemma = prepare(db, record(id="helper"))
        research.verify(db, "helper", lemma)
        with pytest.raises(ValueError):
            ledger.upsert(dict(row, frozen_fingerprint=lemma["fingerprint"]))
        with pytest.raises(ValueError):
            ledger.upsert(dict(row, status="SOLVED_INFORMAL"))
        research.verify(db, "toy", c)
        ledger.upsert(row)
        assert ledger.load()["toy"]["status"] == "SOLVED_FORMAL"
        correction = record("False", revision=2)
        with pytest.raises(ValueError):
            research.freeze(db, correction, review(record()))
        assert ledger.load()["toy"]["status"] == "UNVERIFIED"
        with pytest.raises(ValueError, match="blocked"):
            premises.context(db, "toy", c["fingerprint"])
        research.freeze(db, correction, review(correction))
        assert ledger.load()["toy"]["status"] == "UNVERIFIED"
    finally:
        db.close()


def test_physics_retrieval_and_proof(db):
    packages = Path(os.environ.get("MITTY_PACKAGES", kernel.PROJECT / ".lake/packages"))
    if not packages.is_dir():
        pytest.skip("Build the pinned physics environment first")
    fixture = ROOT / "examples/physics"
    target = json.loads((fixture / "spring-force.target.json").read_text())
    approval = json.loads((fixture / "spring-force.review.json").read_text())
    fp = research.freeze(db, target, approval)
    ctx = premises.context(db, target["id"], fp, query="HarmonicOscillator force_eq_linear", limit=1)
    hit, = ctx["premises"]
    assert hit["source"] == "Physlib" and hit["revision"] == kernel.pinned_packages()["PhysLean"]
    candidate = dict(fingerprint=fp, offer=ctx["offer"], premises=[], steps=["exact " + hit["name"]])
    evidence = research.verify(db, target["id"], candidate)
    assert hit["name"] in evidence["direct"]
    assert evidence["environment"] == kernel.environment(target["imports"])
    assert set(evidence["axioms"]) <= kernel.ALLOW_AXIOMS


def test_package_revision_drift(tmp_path, monkeypatch):
    package = tmp_path / "PhysLean"
    package.mkdir()
    subprocess.run(["git", "init", "-q", package], check=True)
    subprocess.run(["git", "-C", package, "-c", "user.name=Fixture", "-c",
                    "user.email=fixture@example.invalid", "commit", "--allow-empty", "-qm", "fixture"], check=True)
    monkeypatch.setenv("MITTY_PACKAGES", str(tmp_path))
    monkeypatch.setattr(kernel, "pinned_packages", lambda: {"PhysLean": "0" * 40})
    with pytest.raises(ValueError, match="Revision mismatch for PhysLean"):
        kernel.package_paths(physics=True)


def test_physics_toolchain_drift(tmp_path, monkeypatch):
    package = tmp_path / "PhysLean"
    package.mkdir()
    (package / ".git").mkdir()
    (package / "lean-toolchain").write_text("leanprover/lean4:v4.36.0")
    monkeypatch.setenv("MITTY_PACKAGES", str(tmp_path))
    monkeypatch.setattr(kernel, "pinned_packages", lambda: {"PhysLean": "revision"})
    monkeypatch.setattr(subprocess, "check_output", lambda *args, **kwargs: "revision")
    with pytest.raises(ValueError, match="PhysLean requires leanprover/lean4:v4.36.0"):
        kernel.package_paths(physics=True)
