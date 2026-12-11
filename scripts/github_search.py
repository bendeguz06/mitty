#!/usr/bin/env python3
"""Mandatory GitHub sweep for the literature check (lit-checker step 3b).

Many recent results appear first on GitHub: AI-agent proof repositories, Lean formalization
PRs, computation repos. This runs a fixed battery of `gh search` queries and writes a markdown
log the lit-checker pastes into QUERIES RUN / SOURCES CHECKED.

Usage:
  github_search.py --terms "q-deformed commutator" [--terms "..."] [--arxiv 2208.10005]
                   [--names "Erdos problem 123"] [--out problems/<slug>/github_search.md]

Queries contain only mathematical terms and identifiers. If `gh` is missing or a search fails,
the log says "GitHub NOT SEARCHED" for that query; the lit-checker must report the gap.
"""
import argparse, datetime, json, re, subprocess, sys, time

# Repositories where AI-assisted or formal solutions of listed problems tend to land first.
# Extend this list when a lit-check finds a new one (and say so in the commit message).
KNOWN_REPOS = [
    "google-deepmind/formal-conjectures",  # Lean statements of open conjectures, with solved flags
    "teorth/erdosproblems",                # erdosproblems.com data, status changes, linked solutions
    "lefttosolve2/open-math-agents",       # agent-submitted Lean proofs of arXiv conjectures
    "leanprover-community/mathlib4",       # formalizations that sometimes settle small open questions
    "the-omega-institute/trureturing",     # agent refutations/proofs of arXiv conjectures (found 2026-12-11)
    "Volkopat/math",                       # per-arXiv-id agent results (found 2026-12-11)
]
LIMIT = 10
FIELDS = {
    "repos": "fullName,url,updatedAt,description",
    "code": "repository,path,url",
    "issues": "repository,title,url,updatedAt,state,isPullRequest",
    "prs": "repository,title,url,updatedAt,state",
}


def battery(terms, arxiv=None, names=()):
    """(label, gh argv) for every query. Global repos/code/issues+PRs, then the known repos."""
    queries = [q for q in [*terms, *(f'"{a}"' for a in ([arxiv] if arxiv else [])), *names] if q.strip()]
    known = [a for r in KNOWN_REPOS for a in ("--repo", r)]
    out = []
    for q in queries:
        out += [
            (f"repos: {q}", ["gh", "search", "repos", q]),
            (f"code: {q}", ["gh", "search", "code", q]),
            (f"issues+PRs: {q}", ["gh", "search", "issues", q, "--include-prs"]),
            (f"code in known repos: {q}", ["gh", "search", "code", q, *known]),
            (f"PRs in known repos: {q}", ["gh", "search", "prs", q, *known]),
        ]
    return [(label, argv + ["--limit", str(LIMIT), "--json", FIELDS[argv[2]]]) for label, argv in out]


def run(argv, retry=True):
    """(hits, error). One retry after a minute on a rate limit (code search allows ~10/min)."""
    try:
        p = subprocess.run(argv, capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.TimeoutExpired) as e:
        return None, str(e)
    if p.returncode != 0:
        if retry and re.search(r"rate limit|secondary rate", p.stderr, re.I):
            time.sleep(61)
            return run(argv, retry=False)
        return None, (p.stderr or p.stdout).strip()[:300] or f"exit {p.returncode}"
    try:
        return json.loads(p.stdout or "[]"), None
    except json.JSONDecodeError as e:
        return None, f"unparseable gh output: {e}"


def line(kind, h):
    repo = h.get("fullName") or (h.get("repository") or {}).get("nameWithOwner", "")
    what = h.get("title") or h.get("path") or (h.get("description") or "")[:100]
    extra = " ".join(x for x in (h.get("state", ""), "PR" if h.get("isPullRequest") or kind == "prs" else "",
                                 (h.get("updatedAt") or "")[:10]) if x)
    return f"  - {repo} — {what} {f'({extra})' if extra else ''} {h.get('url', '')}".rstrip()


def sweep(terms, arxiv=None, names=(), runner=run):
    today = datetime.date.today().isoformat()
    out = [f"## GitHub sweep ({today}, engine: gh search, limit {LIMIT} per query)", ""]
    missed = 0
    for label, argv in battery(terms, arxiv, names):
        hits, err = runner(argv)
        if err is not None:
            missed += 1
            out.append(f"- {label}: **GitHub NOT SEARCHED** ({err})")
            continue
        out.append(f"- {label}: {len(hits)} hit(s)")
        out += [line(argv[2], h) for h in hits]
    out += ["", f"Known repos searched: {', '.join(KNOWN_REPOS)}"]
    if missed:
        out.append(f"**{missed} query(ies) NOT SEARCHED: report this gap in the lit-check.**")
    return "\n".join(out) + "\n", missed


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--terms", action="append", default=[], help="key phrase; repeatable")
    ap.add_argument("--arxiv", help="arXiv id of the source paper (searched as an exact string)")
    ap.add_argument("--names", action="append", default=[], help="problem name or list id; repeatable")
    ap.add_argument("--out", help="also write the log to this file")
    a = ap.parse_args(argv)
    if not (a.terms or a.arxiv or a.names):
        ap.error("give at least one of --terms, --arxiv, --names")
    log, missed = sweep(a.terms, a.arxiv, a.names)
    if a.out:
        open(a.out, "w").write(log)
    print(log, end="")
    return 2 if missed else 0


if __name__ == "__main__":
    sys.exit(main())
