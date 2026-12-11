#!/usr/bin/env python3
"""Print a view of problems/<slug>/statement.md.

  statement_view.py <slug|path> --original   # the problem only: header, statement, definitions,
                                             # interpretation; no known results, scores or residuals

Use --original for blind probes and for statement-fidelity reviewers, so that known results,
refutations or a narrowed residual cannot leak into a check that must see the problem as posed.
Works on new statement.md files (split by an HTML comment) and on older ones (cut at the first
context heading such as "Known ...", "Partial results", "Last known status", "Scores").
"""
import argparse, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = "<!-- Everything above this line is the problem."
CONTEXT = re.compile(r"^##\s+(known|partial|last known|notability|tractability|scores?|residual|status|update|refutation)",
                     re.I | re.M)


def original(text):
    if MARK in text:
        return text[:text.index(MARK)].rstrip() + "\n"
    m = CONTEXT.search(text)
    return (text[:m.start()] if m else text).rstrip() + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("problem", help="slug or path to a statement.md")
    ap.add_argument("--original", action="store_true", required=True)
    a = ap.parse_args(argv)
    path = a.problem if os.path.isfile(a.problem) else os.path.join(ROOT, "problems", a.problem, "statement.md")
    print(original(open(path).read()), end="")


if __name__ == "__main__":
    sys.exit(main())
