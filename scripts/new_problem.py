#!/usr/bin/env python3
"""Scaffold problems/<slug>/ for a user-supplied problem and register it as CANDIDATE.

Usage:
  new_problem.py <slug> --title T --source S (--statement "..." | --statement-file F)
                 [--N n] [--T t] [--source-key K] [--parent SLUG] [--root DIR]

--parent records that this problem was derived from another one, e.g. the intended reading
a probe flagged (ORCHESTRATOR section 3b). The parent must exist in the ledger.

Creates problems/<slug>/{statement.md,attempts/,compute/}, appends a CANDIDATE
record to ledger.jsonl and regenerates STATUS.md. Exit 2 with no changes if the
slug is not kebab-case or problems/<slug> already exists.
"""
import argparse, datetime, os, re, sys


def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(2)

TEMPLATE = """# {slug}

**Slug:** `{slug}`  
**Source:** {source}  
**Source type:** {source_type}  
**Recorded:** {date}

## Original statement (verbatim from source)

{statement}

## Interpretation
(orchestrator: record any reading of ambiguous quantifiers or definitions here, explicitly)

<!-- Everything above this line is the problem. Everything below is context: known results,
     scores, residuals. `scripts/statement_view.py --original` prints only the part above. -->

## Known results
(none recorded yet; the lit-checker fills this in with citations: partial results, last known
status and its date, refutations, claims found on GitHub/Zenodo)

## Notability evidence
(to be filled by lit-checker)

## Tractability notes
(orchestrator fills in after lit-check)

## Scores (orchestrator, initial)
N = {N}, T = {T}
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--title", required=True)
    ap.add_argument("--source", required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--statement")
    g.add_argument("--statement-file")
    ap.add_argument("--N", type=int, default=2, help="notability 1-5")
    ap.add_argument("--T", type=float, default=0.1, help="tractability 0-1")
    ap.add_argument("--source-key", help="stable source id, e.g. erdos:64 or arxiv:1404.3951#conjecture-1")
    ap.add_argument("--parent", help="slug this problem was derived from (e.g. an intended reading)")
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    a = ap.parse_args()

    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.slug):
        die("slug must be kebab-case: lowercase letters, digits, single hyphens")
    root = os.path.abspath(a.root)
    pdir = os.path.join(root, "problems", a.slug)
    if os.path.exists(pdir):
        die(f"problems/{a.slug} already exists; choose another slug or edit it by hand")

    statement = a.statement if a.statement is not None else open(a.statement_file).read().strip()

    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ledger
    ledger.ROOT = root
    ledger.LEDGER = os.path.join(root, "ledger.jsonl")
    ledger.STATUS = os.path.join(root, "STATUS.md")

    if a.source_key and not ledger.KEY_RE.match(a.source_key):
        die("--source-key must look like erdos:64 or arxiv:1404.3951#conjecture-1")
    if a.parent and a.parent not in ledger.load():
        die(f"--parent {a.parent} is not in the ledger")
    os.makedirs(os.path.join(pdir, "attempts"))
    os.makedirs(os.path.join(pdir, "compute"))
    with open(os.path.join(pdir, "statement.md"), "w") as f:
        f.write(TEMPLATE.format(slug=a.slug, source=a.source, statement=statement, N=a.N, T=a.T,
                                date=datetime.date.today().isoformat(),
                                source_type=f"derived from `{a.parent}` (intended reading flagged by its probe)"
                                if a.parent else "user-supplied via /attack"))
    ledger.upsert({"slug": a.slug, "title": a.title, "source_short": a.source[:60], "source": a.source,
                   "status": "CANDIDATE", "N": a.N, "T": a.T, **({"source_key": a.source_key} if a.source_key else {}),
                   **({"parent": a.parent} if a.parent else {}),
                   "note": f"intake via new_problem.py ({'derived from ' + a.parent if a.parent else '/attack'}); lit-check pending"})
    ledger.status()
    print(f"created problems/{a.slug}/statement.md and ledger CANDIDATE record")


if __name__ == "__main__":
    main()
