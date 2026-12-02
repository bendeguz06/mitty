"""Reviewed target revisions and a transactional local theorem library."""
import json
import re
import sqlite3
import subprocess
import tempfile
from pathlib import Path

from . import kernel

SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
TARGET_FIELDS = {"id", "problem", "revision", "original", "literature", "statement", "imports", "assumptions"}


def initialize(db):
    db.row_factory = sqlite3.Row
    db.executescript("""
      CREATE TABLE IF NOT EXISTS targets (
        id TEXT, revision INTEGER, fingerprint TEXT UNIQUE, record TEXT, review TEXT, env TEXT,
        PRIMARY KEY(id,revision));
      CREATE TABLE IF NOT EXISTS blocked (id TEXT PRIMARY KEY, record TEXT, reason TEXT);
      CREATE TABLE IF NOT EXISTS offers (receipt TEXT PRIMARY KEY, fingerprint TEXT, offered TEXT);
      CREATE TABLE IF NOT EXISTS declarations (
        fingerprint TEXT PRIMARY KEY REFERENCES targets(fingerprint),
        module TEXT UNIQUE, name TEXT UNIQUE, source TEXT, evidence TEXT, premises TEXT);
    """)


def proposition(record):
    return " → ".join("(" + value + ")" for value in [*record["assumptions"], record["statement"]])


def header(imports):
    modules = [re.sub(r"^Physlib(?=\.|$)", "PhysLean", m) for m in imports]
    return "".join(f"import {module}\n" for module in modules) + "set_option autoImplicit false\n"


def proposed(record):
    if not isinstance(record, dict) or set(record) != TARGET_FIELDS:
        raise ValueError("Invalid target record fields")
    if not all(isinstance(record[k], str) and re.fullmatch(SLUG, record[k]) for k in ("id", "problem")):
        raise ValueError("Invalid problem or target ID")
    if type(record["revision"]) is not int or record["revision"] < 1:
        raise ValueError("Expected a positive integer revision")
    for key in ("literature", "imports", "assumptions"):
        if not isinstance(record[key], list) or not all(isinstance(s, str) and s.strip() for s in record[key]):
            raise ValueError("Invalid " + key)
    if not record["literature"] or not record["imports"]:
        raise ValueError("Literature provenance and imports are required")
    if not all(m == "Init" or re.fullmatch(r"(?:Mathlib|PhysLean|Physlib)(?:\.[A-Za-z0-9_]+)*", m) for m in record["imports"]):
        raise ValueError("Expected Init or a pinned Mathlib or PhysLean module")
    if not all(isinstance(record[k], str) and record[k].strip() for k in ("original", "statement")):
        raise ValueError("The original and formal statements are required")
    if any(len(s.splitlines()) != 1 or '--' in s or '/-' in s or '#' in s or ';' in s
           for s in [record["statement"], *record["assumptions"]]):
        raise ValueError("Expected single-line reviewed Lean expressions")
    return kernel.digest({"record": record, "environment": kernel.environment(record["imports"])})


def target_module(fp, record):
    module = "Target_" + fp
    return module, header(record["imports"]) + f"def {module}.goal : Prop := {proposition(record)}\n"


def build_target(directory, fp, record):
    module, source = target_module(fp, record)
    kernel.lean(directory, module, source, paths_for(record["imports"]), True)
    return module


def paths_for(imports):
    if kernel.physics_imports(imports):
        return kernel.package_paths(physics=True)
    return kernel.package_paths() if any(i.startswith("Mathlib") for i in imports) else []


def freeze(db, record, review):
    try:
        return _freeze(db, record, review)
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        # A proposed next revision with unresolved fidelity blocks further dispatch.
        if isinstance(record, dict) and isinstance(record.get("id"), str) and type(record.get("revision")) is int:
            db.execute("BEGIN IMMEDIATE")
            with db:
                latest = db.execute("SELECT max(revision) FROM targets WHERE id=?", (record["id"],)).fetchone()[0]
                if record["revision"] == (latest or 0) + 1:
                    db.execute("INSERT OR REPLACE INTO blocked VALUES (?,?,?)",
                               (record["id"], json.dumps(record), str(error)))
        raise


def _freeze(db, record, review):
    fp = proposed(record)
    if not isinstance(review, dict) or review.get("fingerprint") != fp or review.get("decision") != "approved":
        raise ValueError("Missing fidelity approval for this exact target")
    for key in ("reviewer", "domains", "quantifiers", "assumptions", "conclusion"):
        if not isinstance(review.get(key), str) or not review[key].strip():
            raise ValueError("Missing fidelity review field: " + key)
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        module = build_target(directory, fp, record)
        kernel.audit(directory, module, module + ".goal", paths_for(record["imports"]), theorem=False)
    db.execute("BEGIN IMMEDIATE")
    with db:
        prev = db.execute("SELECT * FROM targets WHERE id=? ORDER BY revision DESC LIMIT 1", (record["id"],)).fetchone()
        if prev and prev["fingerprint"] == fp:
            return fp
        if record["revision"] != (prev["revision"] + 1 if prev else 1):
            raise ValueError("Correction requires the next reviewed revision")
        if prev and json.loads(prev["record"])["problem"] != record["problem"]:
            raise ValueError("A target cannot change originating problem")
        if record["problem"] != record["id"]:
            parent = current(db, record["problem"])[1]
            if parent["id"] != parent["problem"]:
                raise ValueError("Intermediate targets require a parent problem")
        db.execute("DELETE FROM blocked WHERE id=?", (record["id"],))
        db.execute("INSERT INTO targets VALUES (?,?,?,?,?,?)",
                   (record["id"], record["revision"], fp, json.dumps(record), json.dumps(review),
                    json.dumps(kernel.environment(record["imports"]))))
    return fp


def current(db, target, fingerprint=None):
    pending = db.execute("SELECT reason FROM blocked WHERE id=?", (target,)).fetchone()
    if pending:
        raise ValueError("Formalization blocked: " + pending[0])
    row = db.execute("SELECT * FROM targets WHERE id=? ORDER BY revision DESC LIMIT 1", (target,)).fetchone()
    if not row:
        raise ValueError("No elaborated, fidelity-approved frozen target for " + target)
    record = json.loads(row["record"])
    fp = proposed(record)
    if fp != row["fingerprint"] or (fingerprint is not None and fp != fingerprint):
        raise ValueError("Frozen target or environment changed")
    return fp, record


def declaration(db, fp):
    row = db.execute("SELECT * FROM declarations WHERE fingerprint=?", (fp,)).fetchone()
    if not row:
        raise ValueError("Missing verified premise " + str(fp))
    return dict(row)


def materialize(db, directory, premises, built):
    for fp in premises:
        if fp in built:
            continue
        d = declaration(db, fp)
        ancestors = json.loads(d["premises"])
        materialize(db, directory, ancestors, built)
        built.add(fp)
        # All dependency modules share the recorded environment, checked at load.
        r = json.loads(db.execute("SELECT record FROM targets WHERE fingerprint=?", (fp,)).fetchone()[0])
        if proposed(r) != fp:
            raise ValueError("Premise environment changed")
        build_target(directory, fp, r)
        kernel.lean(directory, d["module"], d["source"], paths_for_import_closure(db, built), True)


def paths_for_import_closure(db, premises, imports=()):
    modules = list(imports)
    for fp in premises:
        row = db.execute("SELECT record FROM targets WHERE fingerprint=?", (fp,)).fetchone()
        modules.extend(json.loads(row[0])["imports"])
    return paths_for(modules)


def verify(db, target, candidate):
    if not isinstance(candidate, dict) or set(candidate) != {"fingerprint", "steps", "premises", "offer"}:
        raise ValueError("Submit only the frozen fingerprint, context offer, proof steps and premise IDs")
    if not isinstance(candidate["fingerprint"], str):
        raise ValueError("A frozen fingerprint is required")
    fp, record = current(db, target, candidate["fingerprint"])
    offer = db.execute("SELECT offered FROM offers WHERE receipt=? AND fingerprint=?",
                       (candidate["offer"], fp)).fetchone()
    if not offer:
        raise ValueError("Expected a context offer for the frozen target")
    offered = json.loads(offer[0])
    premises = candidate["premises"]
    if not isinstance(premises, list) or len(premises) > 16 or not all(isinstance(x, str) for x in premises):
        raise ValueError("Expected at most 16 verified premise IDs")
    if not set(premises) <= {p["id"] for p in offered if p["source"] == "Mitty"}:
        raise ValueError("Missing verified premise in the solver context")
    if fp in premises:
        raise ValueError("Circular premise")
    module = "Mitty_" + fp
    name = module + ".result"
    deps = [declaration(db, key) for key in dict.fromkeys(premises)]
    frozen_module, _ = target_module(fp, record)
    source = header([frozen_module, *(d["module"] for d in deps)])
    source += f"theorem {name} : {frozen_module}.goal := {kernel.proof_body(candidate['steps'])}\n"
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        build_target(directory, fp, record)
        built = set()
        materialize(db, directory, premises, built)
        paths = paths_for_import_closure(db, built, record["imports"])
        kernel.lean(directory, module, source, paths, True)
        report = kernel.audit(directory, module, name, paths)
    evidence = {**report, "fingerprint": fp, "name": name, "module": module, "source": "Mitty",
                "problem": record["problem"], "target": target, "revision": record["revision"],
                "environment": kernel.environment(record["imports"]), "status": "verified locally",
                "statement_hash": kernel.digest(" ".join(proposition(record).split())),
                "offer": candidate["offer"], "offered": [p["name"] for p in offered],
                "used_offers": [p["name"] for p in offered if p["name"] in report["dependencies"]],
                "used_premises": [d["fingerprint"] for d in deps
                                  if d["name"] in report["dependencies"]]}
    db.execute("BEGIN IMMEDIATE")
    with db:
        current(db, target, fp)
        old = db.execute("SELECT evidence, source FROM declarations WHERE fingerprint=?", (fp,)).fetchone()
        if old:
            if old["source"] != source:
                raise ValueError("A different verified proof already exists for this revision")
            return json.loads(old["evidence"])
        db.execute("INSERT INTO declarations VALUES (?,?,?,?,?,?)",
                   (fp, module, name, source, json.dumps(evidence), json.dumps(premises)))
    return evidence
